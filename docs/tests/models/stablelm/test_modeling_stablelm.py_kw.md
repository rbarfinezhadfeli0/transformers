# Keywords: test_modeling_stablelm.py

**File**: `tests/models/stablelm/test_modeling_stablelm.py`
**Keywords extracted**: 43

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 3

Context: ...ort torch      from transformers import (         AutoTokenizer,         StableLmForCausalLM,         StableLmMod...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 2

Context: ...unittest  import pytest  from transformers import BitsAndBytesConfig, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ...leLmModel,     )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   class StableLmModelTester(...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch StableLm model."""  import unittest  import pytes...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `StableLm`

Occurrences: 1

Context: ...der the License. """Testing suite for the PyTorch StableLm model."""  import unittest  import pytest  from t...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `StableLmModel`

Occurrences: 2

Context: ...toTokenizer,         StableLmForCausalLM,         StableLmModel,     )  from ...causal_lm_tester import CausalLMM...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `StableLmModelIntegrationTest`

Occurrences: 1

Context: ...lass = StableLmModelTester   @require_torch class StableLmModelIntegrationTest(unittest.TestCase):     @slow     def test_model_...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `StableLmModelTest`

Occurrences: 1

Context: ...odel_class = StableLmModel   @require_torch class StableLmModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `StableLmModelTester`

Occurrences: 2

Context: ...rt CausalLMModelTest, CausalLMModelTester   class StableLmModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ass StableLmModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = StableLmModelTester   ...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `assert_close`

Occurrences: 4

Context: ... 2.6790]]).to(torch_device)         torch.testing.assert_close(output.mean(dim=-1), EXPECTED_MEAN, rtol=1e-4, at...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `attn_implementation`

Occurrences: 1

Context: ...itsAndBytesConfig(load_in_4bit=True),             attn_implementation="flash_attention_2",         )         input_ids ...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = StableLmModel   @require_torch class StableLmMo...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...orCausalLM,         StableLmModel,     )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   c...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...      "stabilityai/stablelm-3b-4e1t",             device_map="auto",             dtype="auto",             qua...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `embed_tokens`

Occurrences: 1

Context: ...ut_ids = torch.tensor([input_ids]).to(model.model.embed_tokens.weight.device)         generated_ids = model.gene...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...   @slow     @require_flash_attn     @pytest.mark.flash_attn_test     def test_model_3b_long_prompt(self):         ...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...rch_device)}          model = StableLmForCausalLM.from_pretrained("stabilityai/stablelm-3b-4e1t").to(torch_device) ...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...o(model.model.embed_tokens.weight.device)         generated_ids = model.generate(input_ids, max_new_tokens=4, tem...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `input_ids`

Occurrences: 14

Context: ...test_model_stablelm_3b_4e1t_logits(self):         input_ids = {"input_ids": torch.tensor([[510, 8588, 310, 19...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...est  from transformers import BitsAndBytesConfig, is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `max_new_tokens`

Occurrences: 3

Context: ...   )          outputs = model.generate(input_ids, max_new_tokens=20, temperature=0)         text = tokenizer.decod...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = StableLmModelTester   @require_torch class Stab...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...Torch StableLm model."""  import unittest  import pytest  from transformers import BitsAndBytesConfig, is_...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `quantization_config`

Occurrences: 1

Context: ...map="auto",             dtype="auto",             quantization_config=BitsAndBytesConfig(load_in_4bit=True),           ...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `require_bitsandbytes`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_bitsandbytes,     require_flash_attn,     require_torch,     s...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...ting_utils import (     require_bitsandbytes,     require_flash_attn,     require_torch,     slow,     torch_device, )...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...require_bitsandbytes,     require_flash_attn,     require_torch,     slow,     torch_device, )   if is_torch_avai...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...d has always been pizza, but lately",             return_tensors="pt",         )          outputs = model.generate...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...re=0)         text = tokenizer.decode(outputs[0], skip_special_tokens=True)          EXPECTED_TEXT_COMPLETION = """My f...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `test_model_3b_long_prompt`

Occurrences: 1

Context: ...ash_attn     @pytest.mark.flash_attn_test     def test_model_3b_long_prompt(self):         EXPECTED_OUTPUT_TOKEN_IDS = [3, 3,...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `test_model_stablelm_3b_4e1t_generation`

Occurrences: 1

Context: ...D_SLICE, rtol=1e-4, atol=1e-4)      @slow     def test_model_stablelm_3b_4e1t_generation(self):         tokenizer = AutoTokenizer.from_pre...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `test_model_stablelm_3b_4e1t_logits`

Occurrences: 1

Context: ...grationTest(unittest.TestCase):     @slow     def test_model_stablelm_3b_4e1t_logits(self):         input_ids = {"input_ids": torch.te...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `test_model_tiny_random_stablelm_2_generation`

Occurrences: 1

Context: ...D_SLICE, rtol=1e-4, atol=1e-4)      @slow     def test_model_tiny_random_stablelm_2_generation(self):         # Check parallel residual and qk l...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `test_model_tiny_random_stablelm_2_logits`

Occurrences: 1

Context: ...ext, EXPECTED_TEXT_COMPLETION)      @slow     def test_model_tiny_random_stablelm_2_logits(self):         # Check parallel residual and qk l...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...BytesConfig, is_torch_available from transformers.testing_utils import (     require_bitsandbytes,     require_fl...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `torch`

Occurrences: 14

Context: ...h_device, )   if is_torch_available():     import torch      from transformers import (         AutoToken...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `torch_device`

Occurrences: 9

Context: ...uire_flash_attn,     require_torch,     slow,     torch_device, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...m model."""  import unittest  import pytest  from transformers import BitsAndBytesConfig, is_torch_available fro...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mport BitsAndBytesConfig, is_torch_available from transformers.testing_utils import (     require_bitsandbytes,     require_fl...

[View in documentation](test_modeling_stablelm.py_docs.md)

### `unittest`

Occurrences: 3

Context: ... suite for the PyTorch StableLm model."""  import unittest  import pytest  from transformers import BitsAndB...

[View in documentation](test_modeling_stablelm.py_docs.md)

