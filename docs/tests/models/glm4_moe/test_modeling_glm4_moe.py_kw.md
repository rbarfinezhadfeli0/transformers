# Keywords: test_modeling_glm4_moe.py

**File**: `tests/models/glm4_moe/test_modeling_glm4_moe.py`
**Keywords extracted**: 49

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...s_torch_available():     from transformers import AutoTokenizer, Glm4MoeForCausalLM, Glm4MoeModel   class Glm4Moe...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `Glm4MoeIntegrationTest`

Occurrences: 1

Context: ...torch_accelerator @require_read_token @slow class Glm4MoeIntegrationTest(unittest.TestCase):     def tearDown(self):      ...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `Glm4MoeModelTest`

Occurrences: 1

Context: ...lf.topk_group = topk_group   @require_torch class Glm4MoeModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `Glm4MoeModelTester`

Occurrences: 2

Context: ...kenizer, Glm4MoeForCausalLM, Glm4MoeModel   class Glm4MoeModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The ZhipuAI Inc. team and HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `LlamaIntegrationTest`

Occurrences: 2

Context: ....TestCase):     def tearDown(self):         # See LlamaIntegrationTest.tearDown(). Can be removed once LlamaIntegrationT...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch GLM-4-MoE model."""  import unittest  import pyte...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...lass Glm4MoeModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Glm4MoeModelTester    ...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...         base_model_class = Glm4MoeModel      def __init__(         self,         parent,         n_routed_e...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = Glm4MoeModel      def __init__(         self,  ...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...do_sample=False)         dynamic_text = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)         ...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `cache_implementation`

Occurrences: 3

Context: ...w_tokens=NUM_TOKENS_TO_GENERATE, do_sample=False, cache_implementation="static"         )         static_text = tokenize...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...celerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...MoeForCausalLM.from_pretrained("zai-org/GLM-4.5", device_map=torch_device, dtype=torch.bfloat16)         input...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `do_sample`

Occurrences: 3

Context: ...(**inputs, max_new_tokens=NUM_TOKENS_TO_GENERATE, do_sample=False)         dynamic_text = tokenizer.batch_dec...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `dynamic_text`

Occurrences: 2

Context: ...=NUM_TOKENS_TO_GENERATE, do_sample=False)         dynamic_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...]<sop>tell me"]         tokenizer = AutoTokenizer.from_pretrained("zai-org/GLM-4.5")         model = Glm4MoeForCaus...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...rDown() is removed.         cleanup(torch_device, gc_collect=False)      @slow     @require_torch_accelerator ...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `generated_ids`

Occurrences: 6

Context: ...to(model.device)          # Dynamic Cache         generated_ids = model.generate(**inputs, max_new_tokens=NUM_TOK...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...ackaging import version  from transformers import is_torch_available from transformers.testing_utils import (     clea...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `max_new_tokens`

Occurrences: 3

Context: ...         generated_ids = model.generate(**inputs, max_new_tokens=NUM_TOKENS_TO_GENERATE, do_sample=False)         ...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Glm4MoeModelTester     # used in `test_torch_co...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `n_group`

Occurrences: 3

Context: ...ed_experts=8,         n_shared_experts=1,         n_group=1,         topk_group=1,         num_experts_per_...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `n_routed_experts`

Occurrences: 3

Context: ...f __init__(         self,         parent,         n_routed_experts=8,         n_shared_experts=1,         n_group=1,...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `n_shared_experts`

Occurrences: 3

Context: ...      parent,         n_routed_experts=8,         n_shared_experts=1,         n_group=1,         topk_group=1,      ...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `num_experts_per_tok`

Occurrences: 3

Context: ...         n_group=1,         topk_group=1,         num_experts_per_tok=8,     ):         super().__init__(parent=parent,...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `packaging`

Occurrences: 1

Context: ... import unittest  import pytest import torch from packaging import version  from transformers import is_torch...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...orch GLM-4-MoE model."""  import unittest  import pytest import torch from packaging import version  from ...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `require_read_token`

Occurrences: 3

Context: ...nsformers.testing_utils import (     cleanup,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...import (     cleanup,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `require_torch_accelerator`

Occurrences: 3

Context: ...p,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...rch.bfloat16)         inputs = tokenizer(prompts, return_tensors="pt", padding=True).to(model.device)          # D...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...amic_text = tokenizer.batch_decode(generated_ids, skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT_COMP...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `static_compiled_text`

Occurrences: 2

Context: ..., cache_implementation="static"         )         static_compiled_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `static_text`

Occurrences: 2

Context: ..., cache_implementation="static"         )         static_text = tokenizer.batch_decode(generated_ids, skip_spec...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `tearDown`

Occurrences: 3

Context: ...lm4MoeIntegrationTest(unittest.TestCase):     def tearDown(self):         # See LlamaIntegrationTest.tearDow...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `test_compile_static_cache`

Occurrences: 1

Context: ...orch_compile_test     @require_read_token     def test_compile_static_cache(self):         # `torch==2.2` will throw an error...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `test_torch_compile_for_training`

Occurrences: 1

Context: ..._tester_class = Glm4MoeModelTester     # used in `test_torch_compile_for_training`. Skip as "Dynamic control flow in MoE"     _torc...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     cleanup,     require_read_token,    ...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `topk_group`

Occurrences: 3

Context: ...   n_shared_experts=1,         n_group=1,         topk_group=1,         num_experts_per_tok=8,     ):         ...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `torch`

Occurrences: 8

Context: ... model."""  import unittest  import pytest import torch from packaging import version  from transformers ...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...w     @require_torch_accelerator     @pytest.mark.torch_compile_test     @require_read_token     def test_compile_stat...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... import torch from packaging import version  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     cleanup,     require_read_token,    ...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...suite for the PyTorch GLM-4-MoE model."""  import unittest  import pytest import torch from packaging import...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

### `version`

Occurrences: 3

Context: ... import pytest import torch from packaging import version  from transformers import is_torch_available from...

[View in documentation](test_modeling_glm4_moe.py_docs.md)

