# Keywords: test_modeling_flex_olmo.py

**File**: `tests/models/flex_olmo/test_modeling_flex_olmo.py`
**Keywords extracted**: 47

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...transformers.models.auto.tokenization_auto import AutoTokenizer from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `FlexOlmo`

Occurrences: 1

Context: ...der the License. """Testing suite for the PyTorch FlexOlmo model."""  import unittest  import pytest  from t...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `FlexOlmoIntegrationTest`

Occurrences: 1

Context: ...aining(self):         pass   @require_torch class FlexOlmoIntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `FlexOlmoModel`

Occurrences: 2

Context: ...ers import (         FlexOlmoForCausalLM,         FlexOlmoModel,     )   class FlexOlmoModelTester(CausalLMModelT...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `FlexOlmoModelTest`

Occurrences: 1

Context: ...odel_class = FlexOlmoModel   @require_torch class FlexOlmoModelTest(CausalLMModelTest, unittest.TestCase):     test_a...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `FlexOlmoModelTester`

Occurrences: 2

Context: ...ForCausalLM,         FlexOlmoModel,     )   class FlexOlmoModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 the HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch FlexOlmo model."""  import unittest  import pytes...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ass FlexOlmoModelTest(CausalLMModelTest, unittest.TestCase):     test_all_params_have_gradient = False     m...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...ion(), device=torch_device)         torch.testing.assert_close(out.mean(-1), EXPECTED_MEAN, rtol=1e-2, atol=1e-2...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = FlexOlmoModel   @require_torch class FlexOlmoMo...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...ire_torch,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...his is because we are hitting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `device_map`

Occurrences: 2

Context: ...nizer.from_pretrained("allenai/dolma2-tokenizer", device_map="auto")         model = FlexOlmoForCausalLM.from_...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...ds, max_new_tokens=64, top_p=None, temperature=1, do_sample=False)         text = tokenizer.decode(generated_...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ..., 2834, 338]]         model = FlexOlmoForCausalLM.from_pretrained("shanearora/Flex-reddit-2x7B-1T").to(            ...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...   def setUp(self):         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...ice)          # greedy generation outputs         generated_ids = model.generate(input_ids, max_new_tokens=64, to...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `get_expectation`

Occurrences: 2

Context: ...        EXPECTED_MEAN = torch.tensor(expectations.get_expectation(), device=torch_device)         torch.testing.ass...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...@slow     def test_model_7b_logits(self):         input_ids = [[1, 306, 4658, 278, 6593, 310, 2834, 338]]    ...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...unittest  import pytest  from transformers import is_torch_available from transformers.models.auto.tokenization_auto i...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...        generated_ids = model.generate(input_ids, max_new_tokens=64, top_p=None, temperature=1, do_sample=False)  ...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...itting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_comp...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...e):     test_all_params_have_gradient = False     model_tester_class = FlexOlmoModelTester      # Need to use `0.8` in...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...Torch FlexOlmo model."""  import unittest  import pytest  from transformers import is_torch_available from...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...utils import (     Expectations,     cleanup,     require_torch,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...to")         input_ids = tokenizer.encode(prompt, return_tensors="pt").to(model.device)          # greedy generati...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...exOlmoIntegrationTest(unittest.TestCase):     def setUp(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...        text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT_COMP...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `test_all_params_have_gradient`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     test_all_params_have_gradient = False     model_tester_class = FlexOlmoModelTes...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...er      # Need to use `0.8` instead of `0.9` for `test_cpu_offload`     # This is because we are hitting edge cases ...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `test_model_7b_greedy_generation`

Occurrences: 1

Context: ...D_SLICE, rtol=1e-2, atol=1e-2)      @slow     def test_model_7b_greedy_generation(self):         EXPECTED_TEXT_COMPLETION = """Simp...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `test_model_7b_logits`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_model_7b_logits(self):         input_ids = [[1, 306, 4658, 278, 6...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `test_torch_compile_for_training`

Occurrences: 2

Context: ..._split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_compile_for_training`     _torch_compile_train_cls = FlexOlmoForCausal...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...ation_auto import AutoTokenizer from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `tokenization_auto`

Occurrences: 1

Context: ... is_torch_available from transformers.models.auto.tokenization_auto import AutoTokenizer from transformers.testing_ut...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...ds = model.generate(input_ids, max_new_tokens=64, top_p=None, temperature=1, do_sample=False)         tex...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `torch`

Occurrences: 7

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         FlexOlmoF...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...p("Dynamic control flow in MoE")     @pytest.mark.torch_compile_test     def test_torch_compile_for_training(self):   ...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `torch_device`

Occurrences: 7

Context: ...ns,     cleanup,     require_torch,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...o model."""  import unittest  import pytest  from transformers import is_torch_available from transformers.model...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `transformers.models.auto.tokenization_auto`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.models.auto.tokenization_auto import AutoTokenizer from transformers.testing_ut...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ....auto.tokenization_auto import AutoTokenizer from transformers.testing_utils import (     Expectations,     cleanup,     requi...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

### `unittest`

Occurrences: 4

Context: ... suite for the PyTorch FlexOlmo model."""  import unittest  import pytest  from transformers import is_torch...

[View in documentation](test_modeling_flex_olmo.py_docs.md)

