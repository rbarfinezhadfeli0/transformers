# Keywords: test_modeling_glm4.py

**File**: `tests/models/glm4/test_modeling_glm4.py`
**Keywords extracted**: 45

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 6

Context: ...unittest  import pytest  from transformers import AutoModelForCausalLM, AutoTokenizer, is_torch_available from transform...

[View in documentation](test_modeling_glm4.py_docs.md)

### `AutoTokenizer`

Occurrences: 6

Context: ...t  from transformers import AutoModelForCausalLM, AutoTokenizer, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_glm4.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_glm4.py_docs.md)

### `Glm4IntegrationTest`

Occurrences: 1

Context: ...6]   @slow @require_torch_large_accelerator class Glm4IntegrationTest(unittest.TestCase):     input_text = ["Hello I am...

[View in documentation](test_modeling_glm4.py_docs.md)

### `Glm4ModelTest`

Occurrences: 1

Context: ...se_model_class = Glm4Model   @require_torch class Glm4ModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_glm4.py_docs.md)

### `Glm4ModelTester`

Occurrences: 2

Context: ...formers import (         Glm4Model,     )   class Glm4ModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_glm4.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_glm4.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Glm4 model."""  import unittest  import pytest  f...

[View in documentation](test_modeling_glm4.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...h class Glm4ModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Glm4ModelTester     _i...

[View in documentation](test_modeling_glm4.py_docs.md)

### `attn_implementation`

Occurrences: 3

Context: ...id,             dtype=torch.bfloat16,             attn_implementation="eager",         )         model.to(torch_device)...

[View in documentation](test_modeling_glm4.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = Glm4Model   @require_torch class Glm4ModelTest(...

[View in documentation](test_modeling_glm4.py_docs.md)

### `batch_decode`

Occurrences: 5

Context: ... do_sample=False)         output_text = tokenizer.batch_decode(output, skip_special_tokens=True)          self.a...

[View in documentation](test_modeling_glm4.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...large_gpu,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_glm4.py_docs.md)

### `do_sample`

Occurrences: 5

Context: ...put = model.generate(**inputs, max_new_tokens=20, do_sample=False)         output_text = tokenizer.batch_deco...

[View in documentation](test_modeling_glm4.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...ttn     @require_torch_large_gpu     @pytest.mark.flash_attn_test     def test_model_9b_flash_attn(self):         E...

[View in documentation](test_modeling_glm4.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...pectation()          model = AutoModelForCausalLM.from_pretrained(self.model_id, dtype=torch.float16).to(torch_devi...

[View in documentation](test_modeling_glm4.py_docs.md)

### `gc_collect`

Occurrences: 1

Context: ...def tearDown(self):         cleanup(torch_device, gc_collect=True)      def test_model_9b_fp16(self):         ...

[View in documentation](test_modeling_glm4.py_docs.md)

### `get_expectation`

Occurrences: 5

Context: ...         )         EXPECTED_TEXT = EXPECTED_TEXTS.get_expectation()          model = AutoModelForCausalLM.from_pret...

[View in documentation](test_modeling_glm4.py_docs.md)

### `input_text`

Occurrences: 6

Context: ...class Glm4IntegrationTest(unittest.TestCase):     input_text = ["Hello I am doing", "Hi today"]     model_id =...

[View in documentation](test_modeling_glm4.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...rmers import AutoModelForCausalLM, AutoTokenizer, is_torch_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_glm4.py_docs.md)

### `max_new_tokens`

Occurrences: 5

Context: ...evice)          output = model.generate(**inputs, max_new_tokens=20, do_sample=False)         output_text = tokeni...

[View in documentation](test_modeling_glm4.py_docs.md)

### `model_id`

Occurrences: 11

Context: ...input_text = ["Hello I am doing", "Hi today"]     model_id = "THUDM/GLM-4-9B-0414"      def tearDown(self): ...

[View in documentation](test_modeling_glm4.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...ass = Glm4ModelTester     _is_stateful = True     model_split_percents = [0.5, 0.6]   @slow @require_torch_large_acceler...

[View in documentation](test_modeling_glm4.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Glm4ModelTester     _is_stateful = True     mod...

[View in documentation](test_modeling_glm4.py_docs.md)

### `output_text`

Occurrences: 10

Context: ...puts, max_new_tokens=20, do_sample=False)         output_text = tokenizer.batch_decode(output, skip_special_tok...

[View in documentation](test_modeling_glm4.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...e PyTorch Glm4 model."""  import unittest  import pytest  from transformers import AutoModelForCausalLM, A...

[View in documentation](test_modeling_glm4.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...utils import (     Expectations,     cleanup,     require_flash_attn,     require_torch,     require_torch_large_accel...

[View in documentation](test_modeling_glm4.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...tations,     cleanup,     require_flash_attn,     require_torch,     require_torch_large_accelerator,     require...

[View in documentation](test_modeling_glm4.py_docs.md)

### `require_torch_large_accelerator`

Occurrences: 2

Context: ...p,     require_flash_attn,     require_torch,     require_torch_large_accelerator,     require_torch_large_gpu,     slow,     torch...

[View in documentation](test_modeling_glm4.py_docs.md)

### `require_torch_large_gpu`

Occurrences: 2

Context: ...e_torch,     require_torch_large_accelerator,     require_torch_large_gpu,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_glm4.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...l_id)         inputs = tokenizer(self.input_text, return_tensors="pt", padding=True).to(torch_device)          out...

[View in documentation](test_modeling_glm4.py_docs.md)

### `skip_special_tokens`

Occurrences: 5

Context: ...     output_text = tokenizer.batch_decode(output, skip_special_tokens=True)          self.assertEqual(output_text, EXPE...

[View in documentation](test_modeling_glm4.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...y"]     model_id = "THUDM/GLM-4-9B-0414"      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_glm4.py_docs.md)

### `test_model_9b_bf16`

Occurrences: 1

Context: ....assertEqual(output_text, EXPECTED_TEXT)      def test_model_9b_bf16(self):         EXPECTED_TEXTS = Expectations(    ...

[View in documentation](test_modeling_glm4.py_docs.md)

### `test_model_9b_eager`

Occurrences: 1

Context: ....assertEqual(output_text, EXPECTED_TEXT)      def test_model_9b_eager(self):         EXPECTED_TEXTS = Expectations(    ...

[View in documentation](test_modeling_glm4.py_docs.md)

### `test_model_9b_flash_attn`

Occurrences: 1

Context: ...arge_gpu     @pytest.mark.flash_attn_test     def test_model_9b_flash_attn(self):         EXPECTED_TEXTS = Expectations(    ...

[View in documentation](test_modeling_glm4.py_docs.md)

### `test_model_9b_fp16`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def test_model_9b_fp16(self):         EXPECTED_TEXTS = Expectations(    ...

[View in documentation](test_modeling_glm4.py_docs.md)

### `test_model_9b_sdpa`

Occurrences: 1

Context: ....assertEqual(output_text, EXPECTED_TEXT)      def test_model_9b_sdpa(self):         EXPECTED_TEXTS = Expectations(    ...

[View in documentation](test_modeling_glm4.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...toTokenizer, is_torch_available from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_glm4.py_docs.md)

### `torch`

Occurrences: 6

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         Glm4Model...

[View in documentation](test_modeling_glm4.py_docs.md)

### `torch_device`

Occurrences: 12

Context: ...rator,     require_torch_large_gpu,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_glm4.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...4 model."""  import unittest  import pytest  from transformers import AutoModelForCausalLM, AutoTokenizer, is_to...

[View in documentation](test_modeling_glm4.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rCausalLM, AutoTokenizer, is_torch_available from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_glm4.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ting suite for the PyTorch Glm4 model."""  import unittest  import pytest  from transformers import AutoMode...

[View in documentation](test_modeling_glm4.py_docs.md)

