# Keywords: test_modeling_nemotron.py

**File**: `tests/models/nemotron/test_modeling_nemotron.py`
**Keywords extracted**: 42

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 4

Context: ...ort torch      from transformers import (         AutoTokenizer,         NemotronForCausalLM,         NemotronMod...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 HuggingFace Inc. team. All rights reserved. # Copyright (c) 2...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `NemotronIntegrationTest`

Occurrences: 1

Context: ...:         pass   @require_torch_accelerator class NemotronIntegrationTest(unittest.TestCase):     @slow     @require_read_t...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `NemotronModel`

Occurrences: 2

Context: ...toTokenizer,         NemotronForCausalLM,         NemotronModel,     )   class NemotronModelTester(CausalLMModelT...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `NemotronModelTest`

Occurrences: 1

Context: ...odel_class = NemotronModel   @require_torch class NemotronModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `NemotronModelTester`

Occurrences: 2

Context: ...ForCausalLM,         NemotronModel,     )   class NemotronModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Nemotron model."""  import unittest  from transfo...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ass NemotronModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = NemotronModelTester   ...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `attn_implementation`

Occurrences: 3

Context: ...model_id, dtype=torch.float16, device_map="auto", attn_implementation="sdpa"         )         tokenizer = AutoTokenize...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = NemotronModel   @require_torch class NemotronMo...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...ax_new_tokens=10)         output_text = tokenizer.batch_decode(output, skip_special_tokens=True)         self.as...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...celerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...his is because we are hitting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...ained(             model_id, dtype=torch.float16, device_map="auto", attn_implementation="sdpa"         )     ...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `do_sample`

Occurrences: 3

Context: ...evice)          output = model.generate(**inputs, do_sample=False, max_new_tokens=10)         output_text = t...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...nemotron3-8b"         model = NemotronForCausalLM.from_pretrained(             model_id, dtype=torch.float16, devic...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...         )         EXPECTED_TEXT = EXPECTED_TEXTS.get_expectation()         model_id = "thhaus/nemotron3-8b"       ...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...el."""  import unittest  from transformers import is_torch_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...utput = model.generate(**inputs, do_sample=False, max_new_tokens=10)         output_text = tokenizer.batch_decode(...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `model_id`

Occurrences: 9

Context: ...Jupiter\n\nWhat is the answer",         ]         model_id = "thhaus/nemotron3-8b"         model = NemotronF...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...itting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_comp...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = NemotronModelTester     # Need to use `0.8` ins...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `output_text`

Occurrences: 6

Context: ...puts, do_sample=False, max_new_tokens=10)         output_text = tokenizer.batch_decode(output, skip_special_tok...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `require_read_token`

Occurrences: 4

Context: ...mers.testing_utils import (     Expectations,     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...t (     Expectations,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...s,     require_read_token,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...rained(model_id)         inputs = tokenizer(text, return_tensors="pt").to(torch_device)          output = model.ge...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...     output_text = tokenizer.batch_decode(output, skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT, out...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...ter     # Need to use `0.8` instead of `0.9` for `test_cpu_offload`     # This is because we are hitting edge cases ...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `test_model_outputs_equivalence`

Occurrences: 1

Context: ... the same outputs, thus this test fails")     def test_model_outputs_equivalence(self, **kwargs):         pass   @require_torch_ac...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `test_nemotron_8b_generation_eager`

Occurrences: 1

Context: ..._text)      @slow     @require_read_token     def test_nemotron_8b_generation_eager(self):         text = ["What is the largest plane...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `test_nemotron_8b_generation_fa2`

Occurrences: 1

Context: ..._text)      @slow     @require_read_token     def test_nemotron_8b_generation_fa2(self):         text = ["What is the largest plane...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `test_nemotron_8b_generation_sdpa`

Occurrences: 1

Context: ...tCase):     @slow     @require_read_token     def test_nemotron_8b_generation_sdpa(self):         text = ["What is the largest plane...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `test_torch_compile_for_training`

Occurrences: 1

Context: ..._split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_compile_for_training`     _torch_compile_train_cls = NemotronForCausal...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     Expectations,     require_read_token...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `torch`

Occurrences: 4

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         AutoToken...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `torch_device`

Occurrences: 4

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...PyTorch Nemotron model."""  import unittest  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     Expectations,     require_read_token...

[View in documentation](test_modeling_nemotron.py_docs.md)

### `unittest`

Occurrences: 4

Context: ... suite for the PyTorch Nemotron model."""  import unittest  from transformers import is_torch_available from...

[View in documentation](test_modeling_nemotron.py_docs.md)

