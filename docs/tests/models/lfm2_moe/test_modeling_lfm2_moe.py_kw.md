# Keywords: test_modeling_lfm2_moe.py

**File**: `tests/models/lfm2_moe/test_modeling_lfm2_moe.py`
**Keywords extracted**: 91

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 3

Context: ...el."""  import unittest  from transformers import AutoTokenizer, is_torch_available, set_seed from transformers.t...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 the HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `Lfm2MoeConfig`

Occurrences: 2

Context: ...):     import torch      from transformers import Lfm2MoeConfig, Lfm2MoeForCausalLM, Lfm2MoeModel     from transf...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `Lfm2MoeHybridConvCache`

Occurrences: 6

Context: ...sformers.models.lfm2_moe.modeling_lfm2_moe import Lfm2MoeHybridConvCache   class Lfm2MoeModelTester(CausalLMModelTester): ...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `Lfm2MoeIntegrationTest`

Occurrences: 1

Context: ...torch_accelerator @require_read_token @slow class Lfm2MoeIntegrationTest(unittest.TestCase):     @classmethod     def setU...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `Lfm2MoeModelTest`

Occurrences: 1

Context: ....layer_types = layer_types   @require_torch class Lfm2MoeModelTest(CausalLMModelTest, unittest.TestCase):     all_mo...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `Lfm2MoeModelTester`

Occurrences: 2

Context: ...ng_lfm2_moe import Lfm2MoeHybridConvCache   class Lfm2MoeModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch LLaMA model."""  import unittest  from transforme...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...lass Lfm2MoeModelTest(CausalLMModelTest, unittest.TestCase):     all_model_classes = (Lfm2MoeModel, Lfm2MoeF...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ache2, Lfm2MoeHybridConvCache):             raise ValueError("The wrong cache is being used!")          if not...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...    causal_lm_class = Lfm2MoeForCausalLM      def __init__(         self,         parent,         layer_type...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `_check_caches_are_equal`

Occurrences: 1

Context: ..._values.conv_cache[i].shape, conv_shape)      def _check_caches_are_equal(self, cache1: Lfm2MoeHybridConvCache, cache2: Lfm...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `_check_past_key_values_for_generate`

Occurrences: 1

Context: ...usalLM if is_torch_available() else None      def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, co...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...s = tokenizer.encode(prompt, return_tensors="pt", add_special_tokens=True).to(             model.model.embed_tokens.we...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `all_model_classes`

Occurrences: 2

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     all_model_classes = (Lfm2MoeModel, Lfm2MoeForCausalLM) if is_torch_...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `assert_close`

Occurrences: 5

Context: ...x in range(num_layers):             torch.testing.assert_close(cache1.key_cache[idx], cache2.key_cache[idx])    ...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `attention_shape`

Occurrences: 3

Context: ...idden_size // config.num_attention_heads)         attention_shape = (batch_size, num_heads, seq_length, head_dim)  ...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...         model = model_class._from_config(config, attn_implementation="eager").to(torch_device).eval()             conf...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...e():         config_class = Lfm2MoeConfig         base_model_class = Lfm2MoeModel         causal_lm_class = Lfm2MoeF...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ens=15, do_sample=False)         text = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...    def _check_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, config):         se...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `batched_input_ids`

Occurrences: 2

Context: ...t=False)         model = self.get_model()         batched_input_ids = tokenizer(prompts, return_tensors="pt", padding...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `causal_lm_class`

Occurrences: 1

Context: ...g         base_model_class = Lfm2MoeModel         causal_lm_class = Lfm2MoeForCausalLM      def __init__(         s...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...celerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         config_class = Lfm2MoeConfig         base_model_class = Lfm2Mo...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `conv_cache`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.conv_cache[i].shape, conv_shape)      def _check_caches_are_...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `conv_shape`

Occurrences: 2

Context: ...ch_size, num_heads, seq_length, head_dim)         conv_shape = (batch_size, config.hidden_size, config.conv_L_...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...etrained(                 "LiquidAI/LFM2-8B-A1B", device_map="auto", dtype=torch.bfloat16             )       ...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...ds = model.generate(input_ids, max_new_tokens=15, do_sample=False)         text = tokenizer.decode(generated_...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...ut_ids = torch.tensor([input_ids]).to(model.model.embed_tokens.weight.device)         with torch.no_grad():     ...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ... None:             cls.model = Lfm2MoeForCausalLM.from_pretrained(                 "LiquidAI/LFM2-8B-A1B", device_m...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `full_attention`

Occurrences: 5

Context: ...      self,         parent,         layer_types=["full_attention", "conv"],     ):         super().__init__(parent...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...      del cls.model         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `generated_ids`

Occurrences: 4

Context: ...      )         with torch.no_grad():             generated_ids = model.generate(input_ids, max_new_tokens=15, do...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `get_expectation`

Occurrences: 3

Context: ... # fmt: on         EXPECTED_MEAN = EXPECTED_MEANS.get_expectation()         out_mean = out.mean(-1)         torch.t...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `get_model`

Occurrences: 4

Context: ...evice, gc_collect=True)      @classmethod     def get_model(cls):         if cls.model is None:             c...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `head_dim`

Occurrences: 4

Context: ...nvCache)          # (batch, kv heads, seq_length, head_dim)         num_heads = getattr(config, "num_key_val...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `hidden_size`

Occurrences: 2

Context: ...    head_dim = getattr(config, "head_dim", config.hidden_size // config.num_attention_heads)         attention_...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...1a8b_logits(self):         set_seed(1789)         input_ids = [1, 22998, 768, 1947, 797, 22017, 811, 6332, 92...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `inputs_dict`

Occurrences: 9

Context: ...tention and short-conv layers."""         config, inputs_dict = self.model_tester.prepare_config_and_inputs_for...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ...unittest  from transformers import AutoTokenizer, is_torch_available, set_seed from transformers.testing_utils import ...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `key_cache`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.key_cache[i].shape, attention_shape)                 self.a...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `layer_types`

Occurrences: 7

Context: ...f __init__(         self,         parent,         layer_types=["full_attention", "conv"],     ):         super(...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...        generated_ids = model.generate(input_ids, max_new_tokens=15, do_sample=False)         text = tokenizer.dec...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `model_class`

Occurrences: 7

Context: ...lf.model_tester, "seq_length", None)          for model_class in self.all_model_classes:             inputs_dic...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `model_tester`

Occurrences: 2

Context: ...onv layers."""         config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()         co...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...if is_torch_available()         else {}     )     model_tester_class = Lfm2MoeModelTester     # used in `test_torch_co...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `no_grad`

Occurrences: 6

Context: ...     config = model.config             with torch.no_grad():                 outputs = model(**self._prepar...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `num_attention_heads`

Occurrences: 4

Context: ...s = getattr(config, "num_key_value_heads", config.num_attention_heads)         head_dim = getattr(config, "head_dim", c...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `num_heads`

Occurrences: 2

Context: ...# (batch, kv heads, seq_length, head_dim)         num_heads = getattr(config, "num_key_value_heads", config.n...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...nfig.conv_L_cache)          for i in range(config.num_hidden_layers):             if config.layer_types[i] == "full_a...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `num_key_value_heads`

Occurrences: 1

Context: ...h, head_dim)         num_heads = getattr(config, "num_key_value_heads", config.num_attention_heads)         head_dim = ...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `num_layers`

Occurrences: 2

Context: ...do not have the same number of layers.")          num_layers = len(cache1)         for idx in range(num_layers...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `out_len`

Occurrences: 2

Context: ...m_attention_heads, seq_len, seq_len])             out_len = len(outputs)              # Check attention is ...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `out_mean`

Occurrences: 2

Context: ...D_MEAN = EXPECTED_MEANS.get_expectation()         out_mean = out.mean(-1)         torch.testing.assert_close...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `out_slice`

Occurrences: 2

Context: ...SLICE = EXPECTED_SLICES.get_expectation()         out_slice = out[0, 0, :10]         torch.testing.assert_clo...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `output_attentions`

Occurrences: 5

Context: ... self.all_model_classes:             inputs_dict["output_attentions"] = True             inputs_dict["output_hidden_s...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `output_hidden_states`

Occurrences: 2

Context: ...tput_attentions"] = True             inputs_dict["output_hidden_states"] = False             config.return_dict = True  ...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `past_key_values`

Occurrences: 5

Context: ...ck_past_key_values_for_generate(self, batch_size, past_key_values, seq_length, config):         self.assertIsInstan...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...eForCausalLM) if is_torch_available() else ()     pipeline_model_mapping = (         {             "feature-extraction": L...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ..."         config, inputs_dict = self.model_tester.prepare_config_and_inputs_for_common()         config.return_dict = True         # for...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `require_deterministic_for_xpu`

Occurrences: 2

Context: ...utils import (     Expectations,     cleanup,     require_deterministic_for_xpu,     require_read_token,     require_torch,     r...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...  cleanup,     require_deterministic_for_xpu,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...eterministic_for_xpu,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...u,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `return_dict`

Occurrences: 2

Context: ...are_config_and_inputs_for_common()         config.return_dict = True         # force eager attention to support...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...el()         input_ids = tokenizer.encode(prompt, return_tensors="pt", add_special_tokens=True).to(             mo...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `self_attentions`

Occurrences: 3

Context: ..._class(inputs_dict, model_class))                 self_attentions = outputs.attentions              self.assertEqua...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `seq_len`

Occurrences: 5

Context: ...    config._attn_implementation = "eager"         seq_len = getattr(self.model_tester, "seq_length", None) ...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `seq_length`

Occurrences: 4

Context: ...s_for_generate(self, batch_size, past_key_values, seq_length, config):         self.assertIsInstance(past_key_...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...Test(unittest.TestCase):     @classmethod     def setUpClass(cls):         cls.model = None      @classmethod ...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `set_seed`

Occurrences: 4

Context: ...formers import AutoTokenizer, is_torch_available, set_seed from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...        text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT_COMP...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...       cls.model = None      @classmethod     def tearDownClass(cls):         del cls.model         cleanup(torch...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `test_attention_outputs`

Occurrences: 1

Context: ...conv_cache[idx], cache2.conv_cache[idx])      def test_attention_outputs(self):         """Lfm2Moe alternates between atte...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `test_model_1a8b_batched_chat_generation`

Occurrences: 1

Context: ... @slow     @require_deterministic_for_xpu     def test_model_1a8b_batched_chat_generation(self):         prompts = ["Who are you?", "Comple...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `test_model_1a8b_generation`

Occurrences: 1

Context: ...D_SLICE, rtol=1e-4, atol=1e-4)      @slow     def test_model_1a8b_generation(self):         EXPECTED_TEXT_COMPLETION = """In 1...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `test_model_1a8b_logits`

Occurrences: 1

Context: ...    )         return cls.model      @slow     def test_model_1a8b_logits(self):         set_seed(1789)         input_ids =...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `test_torch_compile_for_training`

Occurrences: 1

Context: ..._tester_class = Lfm2MoeModelTester     # used in `test_torch_compile_for_training`     _torch_compile_train_cls = Lfm2MoeForCausalL...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...r, is_torch_available, set_seed from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `torch`

Occurrences: 18

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import Lfm2MoeConfig, Lfm2...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `torch_device`

Occurrences: 6

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...he PyTorch LLaMA model."""  import unittest  from transformers import AutoTokenizer, is_torch_available, set_see...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `transformers.models.lfm2_moe.modeling_lfm2_moe`

Occurrences: 1

Context: ...Config, Lfm2MoeForCausalLM, Lfm2MoeModel     from transformers.models.lfm2_moe.modeling_lfm2_moe import Lfm2MoeHybridConvCache   class Lfm2MoeMode...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... AutoTokenizer, is_torch_available, set_seed from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ing suite for the PyTorch LLaMA model."""  import unittest  from transformers import AutoTokenizer, is_torch...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `use_fast`

Occurrences: 2

Context: ...Tokenizer.from_pretrained("LiquidAI/LFM2-8B-A1B", use_fast=False)         model = self.get_model()         i...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

### `value_cache`

Occurrences: 3

Context: ...                 self.assertEqual(past_key_values.value_cache[i].shape, attention_shape)             else:     ...

[View in documentation](test_modeling_lfm2_moe.py_docs.md)

