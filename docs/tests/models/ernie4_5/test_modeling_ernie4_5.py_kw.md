# Keywords: test_modeling_ernie4_5.py

**File**: `tests/models/ernie4_5/test_modeling_ernie4_5.py`
**Keywords extracted**: 44

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...ort torch      from transformers import (         AutoTokenizer,         Ernie4_5ForCausalLM,         Ernie4_5Mod...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `Ernie4_5IntegrationTest`

Occurrences: 1

Context: ...le() else None   @require_torch_accelerator class Ernie4_5IntegrationTest(unittest.TestCase):     def setup(self):         ...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `Ernie4_5ModelTest`

Occurrences: 1

Context: ...odel_class = Ernie4_5Model   @require_torch class Ernie4_5ModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `Ernie4_5ModelTester`

Occurrences: 2

Context: ...ForCausalLM,         Ernie4_5Model,     )   class Ernie4_5ModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Ernie4.5 model."""  import unittest  from transfo...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ass Ernie4_5ModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Ernie4_5ModelTester   ...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ...zer.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)         model_inputs = tokenizer([text], ad...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...pt=True)         model_inputs = tokenizer([text], add_special_tokens=False, return_tensors="pt").to(model.device)     ...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...er", "content": prompt}]         text = tokenizer.apply_chat_template(messages, tokenize=False, add_generation_prompt=T...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = Ernie4_5Model   @require_torch class Ernie4_5Mo...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...celerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...his is because we are hitting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...           "baidu/ERNIE-4.5-0.3B-PT",             device_map="auto",             dtype=torch.bfloat16,        ...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ..._ids,             max_new_tokens=128,             do_sample=False,         )          generated_text = tokeni...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `expected_texts`

Occurrences: 2

Context: ...tion test for Ernie 4.5 0.3B.         """         expected_texts = Expectations(             {                 ("x...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ..._expectation()          tokenizer = AutoTokenizer.from_pretrained("baidu/ERNIE-4.5-0.3B-PT", revision="refs/pr/3") ...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...   def setup(self):         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...e, return_tensors="pt").to(model.device)          generated_ids = model.generate(             model_inputs.input_...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `generated_text`

Occurrences: 2

Context: ...,             do_sample=False,         )          generated_text = tokenizer.decode(generated_ids[0], skip_special...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ... fmt: skip         EXPECTED_TEXT = expected_texts.get_expectation()          tokenizer = AutoTokenizer.from_pretrai...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...ed_ids = model.generate(             model_inputs.input_ids,             max_new_tokens=128,             do_s...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...el."""  import unittest  from transformers import is_torch_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...(             model_inputs.input_ids,             max_new_tokens=128,             do_sample=False,         )      ...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `model_inputs`

Occurrences: 2

Context: ...kenize=False, add_generation_prompt=True)         model_inputs = tokenizer([text], add_special_tokens=False, ret...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...itting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_comp...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = Ernie4_5ModelTester      # Need to use `0.8` in...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...utils import (     Expectations,     cleanup,     require_torch,     require_torch_accelerator,     slow,     tor...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ...Expectations,     cleanup,     require_torch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...uts = tokenizer([text], add_special_tokens=False, return_tensors="pt").to(model.device)          generated_ids = m...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `setup`

Occurrences: 1

Context: ...nie4_5IntegrationTest(unittest.TestCase):     def setup(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...nerated_text = tokenizer.decode(generated_ids[0], skip_special_tokens=True).strip("\n")         self.assertEqual(genera...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...er      # Need to use `0.8` instead of `0.9` for `test_cpu_offload`     # This is because we are hitting edge cases ...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `test_ernie4_5_0p3B`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_ernie4_5_0p3B(self):         """         An integration test fo...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `test_torch_compile_for_training`

Occurrences: 1

Context: ..._split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_compile_for_training`     _torch_compile_train_cls = Ernie4_5ForCausal...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `torch`

Occurrences: 2

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         AutoToken...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...rch,     require_torch_accelerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...PyTorch Ernie4.5 model."""  import unittest  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

### `unittest`

Occurrences: 3

Context: ... suite for the PyTorch Ernie4.5 model."""  import unittest  from transformers import is_torch_available from...

[View in documentation](test_modeling_ernie4_5.py_docs.md)

