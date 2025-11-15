# Keywords: test_modeling_arcee.py

**File**: `tests/models/arcee/test_modeling_arcee.py`
**Keywords extracted**: 54

---

## Keyword Index

### `ArceeConfig`

Occurrences: 2

Context: ...ort torch      from transformers import (         ArceeConfig,         ArceeForCausalLM,         ArceeModel,   ...

[View in documentation](test_modeling_arcee.py_docs.md)

### `ArceeIntegrationTest`

Occurrences: 1

Context: ...n, atol=1e-5))   @require_torch_accelerator class ArceeIntegrationTest(unittest.TestCase):     def tearDown(self):      ...

[View in documentation](test_modeling_arcee.py_docs.md)

### `ArceeModel`

Occurrences: 3

Context: ...   ArceeConfig,         ArceeForCausalLM,         ArceeModel,     )   class ArceeModelTester(CausalLMModelTest...

[View in documentation](test_modeling_arcee.py_docs.md)

### `ArceeModelTest`

Occurrences: 1

Context: ...e_model_class = ArceeModel   @require_torch class ArceeModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_arcee.py_docs.md)

### `ArceeModelTester`

Occurrences: 2

Context: ...ceeForCausalLM,         ArceeModel,     )   class ArceeModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_arcee.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...from pytest import mark  from transformers import AutoTokenizer, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_arcee.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ...tor,     slow, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_arcee.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_arcee.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Arcee model."""  import unittest  from pytest imp...

[View in documentation](test_modeling_arcee.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ... class ArceeModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = ArceeModelTester      ...

[View in documentation](test_modeling_arcee.py_docs.md)

### `act_fn`

Occurrences: 1

Context: ...h.relu(up_output)         actual_activation = mlp.act_fn(up_output)          self.assertTrue(torch.allclos...

[View in documentation](test_modeling_arcee.py_docs.md)

### `actual_activation`

Occurrences: 2

Context: ...ation = up_output * torch.relu(up_output)         actual_activation = mlp.act_fn(up_output)          self.assertTrue(...

[View in documentation](test_modeling_arcee.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...          "arcee-ai/model-id", device_map="auto", attn_implementation="flash_attention_2", dtype="auto"         )      ...

[View in documentation](test_modeling_arcee.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = ArceeModel   @require_torch class ArceeModelTes...

[View in documentation](test_modeling_arcee.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...  require_torch_accelerator,     slow, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_arcee.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...his is because we are hitting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]...

[View in documentation](test_modeling_arcee.py_docs.md)

### `device_map`

Occurrences: 2

Context: ...eForCausalLM.from_pretrained("arcee-ai/model-id", device_map="auto")         input_ids = tokenizer.encode(prom...

[View in documentation](test_modeling_arcee.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ...ncode(prompt, return_tensors="pt").to(model.model.embed_tokens.weight.device)          generated_ids = model.gen...

[View in documentation](test_modeling_arcee.py_docs.md)

### `empty_cache`

Occurrences: 1

Context: ...mport gc          gc.collect()         torch.cuda.empty_cache()      @slow     def test_model_from_pretrained(s...

[View in documentation](test_modeling_arcee.py_docs.md)

### `expected_activation`

Occurrences: 2

Context: ...   # Verify ReLU² activation: x * relu(x)         expected_activation = up_output * torch.relu(up_output)         actua...

[View in documentation](test_modeling_arcee.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...ase")     @slow     @require_flash_attn     @mark.flash_attn_test     def test_model_generation_flash_attn(self):  ...

[View in documentation](test_modeling_arcee.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...ce upon a time"         tokenizer = AutoTokenizer.from_pretrained("arcee-ai/model-id")         model = ArceeForCaus...

[View in documentation](test_modeling_arcee.py_docs.md)

### `generated_ids`

Occurrences: 4

Context: ...(model.model.embed_tokens.weight.device)          generated_ids = model.generate(input_ids, max_new_tokens=20)   ...

[View in documentation](test_modeling_arcee.py_docs.md)

### `hidden_act`

Occurrences: 1

Context: ...are_config_and_inputs_for_common()         config.hidden_act = "relu2"  # Ensure we're using relu2 activation ...

[View in documentation](test_modeling_arcee.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ...imple input         x = torch.randn(1, 10, config.hidden_size)         up_output = mlp.up_proj(x)          # Ve...

[View in documentation](test_modeling_arcee.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...d("arcee-ai/model-id", device_map="auto")         input_ids = tokenizer.encode(prompt, return_tensors="pt").t...

[View in documentation](test_modeling_arcee.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...ort mark  from transformers import AutoTokenizer, is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_arcee.py_docs.md)

### `mark`

Occurrences: 4

Context: ...ee model."""  import unittest  from pytest import mark  from transformers import AutoTokenizer, is_torch...

[View in documentation](test_modeling_arcee.py_docs.md)

### `max_new_tokens`

Occurrences: 2

Context: ...        generated_ids = model.generate(input_ids, max_new_tokens=20)         text = tokenizer.decode(generated_ids...

[View in documentation](test_modeling_arcee.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...itting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_comp...

[View in documentation](test_modeling_arcee.py_docs.md)

### `model_tester`

Occurrences: 1

Context: ...tion instead of SiLU."""         config, _ = self.model_tester.prepare_config_and_inputs_for_common()         co...

[View in documentation](test_modeling_arcee.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = ArceeModelTester      # Need to use `0.8` inste...

[View in documentation](test_modeling_arcee.py_docs.md)

### `prepare_config_and_inputs_for_common`

Occurrences: 1

Context: ...of SiLU."""         config, _ = self.model_tester.prepare_config_and_inputs_for_common()         config.hidden_act = "relu2"  # Ensure w...

[View in documentation](test_modeling_arcee.py_docs.md)

### `pytest`

Occurrences: 1

Context: ...he PyTorch Arcee model."""  import unittest  from pytest import mark  from transformers import AutoTokeniz...

[View in documentation](test_modeling_arcee.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_flash_attn,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_arcee.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...esting_utils import (     require_flash_attn,     require_torch,     require_torch_accelerator,     slow, )  from...

[View in documentation](test_modeling_arcee.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ... (     require_flash_attn,     require_torch,     require_torch_accelerator,     slow, )  from ...causal_lm_tester import Cau...

[View in documentation](test_modeling_arcee.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...to")         input_ids = tokenizer.encode(prompt, return_tensors="pt").to(model.model.embed_tokens.weight.device) ...

[View in documentation](test_modeling_arcee.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...        text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT_COMP...

[View in documentation](test_modeling_arcee.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ... ArceeIntegrationTest(unittest.TestCase):     def tearDown(self):         import gc          gc.collect()   ...

[View in documentation](test_modeling_arcee.py_docs.md)

### `test_arcee_mlp_uses_relu_squared`

Occurrences: 1

Context: ...usalLM if is_torch_available() else None      def test_arcee_mlp_uses_relu_squared(self):         """Test that ArceeMLP uses ReLU² a...

[View in documentation](test_modeling_arcee.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...er      # Need to use `0.8` instead of `0.9` for `test_cpu_offload`     # This is because we are hitting edge cases ...

[View in documentation](test_modeling_arcee.py_docs.md)

### `test_model_from_pretrained`

Occurrences: 1

Context: ...      torch.cuda.empty_cache()      @slow     def test_model_from_pretrained(self):         # This test would be enabled once ...

[View in documentation](test_modeling_arcee.py_docs.md)

### `test_model_generation`

Occurrences: 1

Context: ...will update test post release")     @slow     def test_model_generation(self):         EXPECTED_TEXT_COMPLETION = (      ...

[View in documentation](test_modeling_arcee.py_docs.md)

### `test_model_generation_flash_attn`

Occurrences: 1

Context: ...uire_flash_attn     @mark.flash_attn_test     def test_model_generation_flash_attn(self):         EXPECTED_TEXT_COMPLETION = (      ...

[View in documentation](test_modeling_arcee.py_docs.md)

### `test_torch_compile_for_training`

Occurrences: 1

Context: ..._split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_compile_for_training`     _torch_compile_train_cls = ArceeForCausalLM ...

[View in documentation](test_modeling_arcee.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...toTokenizer, is_torch_available from transformers.testing_utils import (     require_flash_attn,     require_torc...

[View in documentation](test_modeling_arcee.py_docs.md)

### `torch`

Occurrences: 5

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         ArceeConf...

[View in documentation](test_modeling_arcee.py_docs.md)

### `transformers`

Occurrences: 3

Context: ..."  import unittest  from pytest import mark  from transformers import AutoTokenizer, is_torch_available from tra...

[View in documentation](test_modeling_arcee.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ers import AutoTokenizer, is_torch_available from transformers.testing_utils import (     require_flash_attn,     require_torc...

[View in documentation](test_modeling_arcee.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ing suite for the PyTorch Arcee model."""  import unittest  from pytest import mark  from transformers impor...

[View in documentation](test_modeling_arcee.py_docs.md)

### `up_output`

Occurrences: 4

Context: ... = torch.randn(1, 10, config.hidden_size)         up_output = mlp.up_proj(x)          # Verify ReLU² activati...

[View in documentation](test_modeling_arcee.py_docs.md)

### `up_proj`

Occurrences: 1

Context: ..., 10, config.hidden_size)         up_output = mlp.up_proj(x)          # Verify ReLU² activation: x * relu(x...

[View in documentation](test_modeling_arcee.py_docs.md)

