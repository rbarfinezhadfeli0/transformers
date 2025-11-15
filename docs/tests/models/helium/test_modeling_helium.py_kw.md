# Keywords: test_modeling_helium.py

**File**: `tests/models/helium/test_modeling_helium.py`
**Keywords extracted**: 36

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 2

Context: ...el."""  import unittest  from transformers import AutoModelForCausalLM, AutoTokenizer, is_torch_available from transform...

[View in documentation](test_modeling_helium.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...t  from transformers import AutoModelForCausalLM, AutoTokenizer, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_helium.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_helium.py_docs.md)

### `HeliumIntegrationTest`

Occurrences: 1

Context: ...el_tester_class = HeliumModelTester   @slow class HeliumIntegrationTest(unittest.TestCase):     input_text = ["Hello, tod...

[View in documentation](test_modeling_helium.py_docs.md)

### `HeliumModel`

Occurrences: 2

Context: ...ort torch      from transformers import (         HeliumModel,     )   class HeliumModelTester(CausalLMModelTes...

[View in documentation](test_modeling_helium.py_docs.md)

### `HeliumModelTest`

Occurrences: 1

Context: ..._model_class = HeliumModel   @require_torch class HeliumModelTest(CausalLMModelTest, unittest.TestCase):     _is_st...

[View in documentation](test_modeling_helium.py_docs.md)

### `HeliumModelTester`

Occurrences: 2

Context: ...rmers import (         HeliumModel,     )   class HeliumModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_helium.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_helium.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Helium model."""  import unittest  from transform...

[View in documentation](test_modeling_helium.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...class HeliumModelTest(CausalLMModelTest, unittest.TestCase):     _is_stateful = True     model_split_percent...

[View in documentation](test_modeling_helium.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = HeliumModel   @require_torch class HeliumModelT...

[View in documentation](test_modeling_helium.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ... do_sample=False)         output_text = tokenizer.batch_decode(output, skip_special_tokens=True)          self.a...

[View in documentation](test_modeling_helium.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...ire_torch,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_helium.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...put = model.generate(**inputs, max_new_tokens=20, do_sample=False)         output_text = tokenizer.batch_deco...

[View in documentation](test_modeling_helium.py_docs.md)

### `expected_texts`

Occurrences: 2

Context: ...     model_id = "kyutai/helium-1-preview"         expected_texts = Expectations(             {                 ("r...

[View in documentation](test_modeling_helium.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...pectation()          model = AutoModelForCausalLM.from_pretrained(model_id, dtype=torch.bfloat16, revision="refs/pr...

[View in documentation](test_modeling_helium.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...fmt: skip         EXPECTED_TEXTS = expected_texts.get_expectation()          model = AutoModelForCausalLM.from_pret...

[View in documentation](test_modeling_helium.py_docs.md)

### `input_text`

Occurrences: 2

Context: ...ass HeliumIntegrationTest(unittest.TestCase):     input_text = ["Hello, today is a great day to"]      @requir...

[View in documentation](test_modeling_helium.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...rmers import AutoModelForCausalLM, AutoTokenizer, is_torch_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_helium.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...evice)          output = model.generate(**inputs, max_new_tokens=20, do_sample=False)         output_text = tokeni...

[View in documentation](test_modeling_helium.py_docs.md)

### `model_id`

Occurrences: 3

Context: ...e_read_token     def test_model_2b(self):         model_id = "kyutai/helium-1-preview"         expected_text...

[View in documentation](test_modeling_helium.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ..., unittest.TestCase):     _is_stateful = True     model_split_percents = [0.5, 0.6]     model_tester_class = HeliumModel...

[View in documentation](test_modeling_helium.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ... = True     model_split_percents = [0.5, 0.6]     model_tester_class = HeliumModelTester   @slow class HeliumIntegrati...

[View in documentation](test_modeling_helium.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...puts, max_new_tokens=20, do_sample=False)         output_text = tokenizer.batch_decode(output, skip_special_tok...

[View in documentation](test_modeling_helium.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     require_read_token,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_helium.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...t (     Expectations,     require_read_token,     require_torch,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_helium.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...r/1")         inputs = tokenizer(self.input_text, return_tensors="pt", padding=True).to(torch_device)          out...

[View in documentation](test_modeling_helium.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...     output_text = tokenizer.batch_decode(output, skip_special_tokens=True)          self.assertEqual(output_text, EXPE...

[View in documentation](test_modeling_helium.py_docs.md)

### `test_model_2b`

Occurrences: 1

Context: ...a great day to"]      @require_read_token     def test_model_2b(self):         model_id = "kyutai/helium-1-previe...

[View in documentation](test_modeling_helium.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...toTokenizer, is_torch_available from transformers.testing_utils import (     Expectations,     require_read_token...

[View in documentation](test_modeling_helium.py_docs.md)

### `torch`

Occurrences: 2

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         HeliumMod...

[View in documentation](test_modeling_helium.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...uire_read_token,     require_torch,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_helium.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...e PyTorch Helium model."""  import unittest  from transformers import AutoModelForCausalLM, AutoTokenizer, is_to...

[View in documentation](test_modeling_helium.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rCausalLM, AutoTokenizer, is_torch_available from transformers.testing_utils import (     Expectations,     require_read_token...

[View in documentation](test_modeling_helium.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...ng suite for the PyTorch Helium model."""  import unittest  from transformers import AutoModelForCausalLM, A...

[View in documentation](test_modeling_helium.py_docs.md)

