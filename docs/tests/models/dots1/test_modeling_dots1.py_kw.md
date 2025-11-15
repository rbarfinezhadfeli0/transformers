# Keywords: test_modeling_dots1.py

**File**: `tests/models/dots1/test_modeling_dots1.py`
**Keywords extracted**: 46

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...port gc import unittest  from transformers import AutoTokenizer, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_dots1.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_dots1.py_docs.md)

### `Dots1IntegrationTest`

Occurrences: 1

Context: ...ts1ModelTester   @require_torch_accelerator class Dots1IntegrationTest(unittest.TestCase):     # This variable is used t...

[View in documentation](test_modeling_dots1.py_docs.md)

### `Dots1ModelTest`

Occurrences: 1

Context: ...lf.topk_group = topk_group   @require_torch class Dots1ModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_dots1.py_docs.md)

### `Dots1ModelTester`

Occurrences: 2

Context: ...ts1ForCausalLM,         Dots1Model,     )   class Dots1ModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_dots1.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_dots1.py_docs.md)

### `LlamaIntegrationTest`

Occurrences: 2

Context: ...ility()[0]      def tearDown(self):         # See LlamaIntegrationTest.tearDown(). Can be removed once LlamaIntegrationT...

[View in documentation](test_modeling_dots1.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch dots1 model."""  import gc import unittest  from ...

[View in documentation](test_modeling_dots1.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ... class Dots1ModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Dots1ModelTester   @re...

[View in documentation](test_modeling_dots1.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...):         base_model_class = Dots1Model      def __init__(         self,         parent,         n_routed_e...

[View in documentation](test_modeling_dots1.py_docs.md)

### `backend_empty_cache`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     backend_empty_cache,     cleanup,     require_torch,     require_torc...

[View in documentation](test_modeling_dots1.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = Dots1Model      def __init__(         self,    ...

[View in documentation](test_modeling_dots1.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...celerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_dots1.py_docs.md)

### `cuda_compute_capability_major_version`

Occurrences: 2

Context: ...ardware we get different logits / generations     cuda_compute_capability_major_version = None      @classmethod     def setUpClass(cls):...

[View in documentation](test_modeling_dots1.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...LM.from_pretrained("redmoe-ai-v1/dots.llm1.test", device_map="auto")         input_ids = tokenizer.encode(prom...

[View in documentation](test_modeling_dots1.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...ds = model.generate(input_ids, max_new_tokens=20, do_sample=False)         text = tokenizer.decode(generated_...

[View in documentation](test_modeling_dots1.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...ncode(prompt, return_tensors="pt").to(model.model.embed_tokens.weight.device)          # greedy generation outpu...

[View in documentation](test_modeling_dots1.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...o be or not to"         tokenizer = AutoTokenizer.from_pretrained("redmoe-ai-v1/dots.llm1.test", use_fast=False)   ...

[View in documentation](test_modeling_dots1.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...rDown() is removed.         cleanup(torch_device, gc_collect=False)      @slow     def test_model_15b_a2b_gene...

[View in documentation](test_modeling_dots1.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...ice)          # greedy generation outputs         generated_ids = model.generate(input_ids, max_new_tokens=20, do...

[View in documentation](test_modeling_dots1.py_docs.md)

### `get_device_capability`

Occurrences: 1

Context: ...uda_compute_capability_major_version = torch.cuda.get_device_capability()[0]      def tearDown(self):         # See Llama...

[View in documentation](test_modeling_dots1.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...ai-v1/dots.llm1.test", device_map="auto")         input_ids = tokenizer.encode(prompt, return_tensors="pt").t...

[View in documentation](test_modeling_dots1.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...):         if is_torch_available() and torch.cuda.is_available():             # 8 is for A100 / A10 and 7 for T4...

[View in documentation](test_modeling_dots1.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...unittest  from transformers import AutoTokenizer, is_torch_available from transformers.testing_utils import (     back...

[View in documentation](test_modeling_dots1.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...        generated_ids = model.generate(input_ids, max_new_tokens=20, do_sample=False)         text = tokenizer.dec...

[View in documentation](test_modeling_dots1.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Dots1ModelTester   @require_torch_accelerator c...

[View in documentation](test_modeling_dots1.py_docs.md)

### `n_group`

Occurrences: 3

Context: ...ed_experts=8,         n_shared_experts=1,         n_group=1,         topk_group=1,         num_experts_per_...

[View in documentation](test_modeling_dots1.py_docs.md)

### `n_routed_experts`

Occurrences: 3

Context: ...f __init__(         self,         parent,         n_routed_experts=8,         n_shared_experts=1,         n_group=1,...

[View in documentation](test_modeling_dots1.py_docs.md)

### `n_shared_experts`

Occurrences: 3

Context: ...      parent,         n_routed_experts=8,         n_shared_experts=1,         n_group=1,         topk_group=1,      ...

[View in documentation](test_modeling_dots1.py_docs.md)

### `num_experts_per_tok`

Occurrences: 3

Context: ...         n_group=1,         topk_group=1,         num_experts_per_tok=8,     ):         super().__init__(parent=parent,...

[View in documentation](test_modeling_dots1.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...mport (     backend_empty_cache,     cleanup,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_dots1.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ..._empty_cache,     cleanup,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_dots1.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...to")         input_ids = tokenizer.encode(prompt, return_tensors="pt").to(model.model.embed_tokens.weight.device) ...

[View in documentation](test_modeling_dots1.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...ty_major_version = None      @classmethod     def setUpClass(cls):         if is_torch_available() and torch.c...

[View in documentation](test_modeling_dots1.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...        text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT_COMP...

[View in documentation](test_modeling_dots1.py_docs.md)

### `tearDown`

Occurrences: 3

Context: ... = torch.cuda.get_device_capability()[0]      def tearDown(self):         # See LlamaIntegrationTest.tearDow...

[View in documentation](test_modeling_dots1.py_docs.md)

### `test_model_15b_a2b_generation`

Occurrences: 1

Context: ...orch_device, gc_collect=False)      @slow     def test_model_15b_a2b_generation(self):         EXPECTED_TEXT_COMPLETION = (      ...

[View in documentation](test_modeling_dots1.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...toTokenizer, is_torch_available from transformers.testing_utils import (     backend_empty_cache,     cleanup,   ...

[View in documentation](test_modeling_dots1.py_docs.md)

### `topk_group`

Occurrences: 3

Context: ...   n_shared_experts=1,         n_group=1,         topk_group=1,         num_experts_per_tok=8,     ):         ...

[View in documentation](test_modeling_dots1.py_docs.md)

### `torch`

Occurrences: 3

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         Dots1ForC...

[View in documentation](test_modeling_dots1.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_dots1.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... dots1 model."""  import gc import unittest  from transformers import AutoTokenizer, is_torch_available from tra...

[View in documentation](test_modeling_dots1.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ers import AutoTokenizer, is_torch_available from transformers.testing_utils import (     backend_empty_cache,     cleanup,   ...

[View in documentation](test_modeling_dots1.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...for the PyTorch dots1 model."""  import gc import unittest  from transformers import AutoTokenizer, is_torch...

[View in documentation](test_modeling_dots1.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...er.from_pretrained("redmoe-ai-v1/dots.llm1.test", use_fast=False)         model = Dots1ForCausalLM.from_pret...

[View in documentation](test_modeling_dots1.py_docs.md)

