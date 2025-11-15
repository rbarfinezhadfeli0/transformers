# Keywords: test_modeling_glm.py

**File**: `tests/models/glm/test_modeling_glm.py`
**Keywords extracted**: 43

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 6

Context: ...unittest  import pytest  from transformers import AutoModelForCausalLM, AutoTokenizer, is_torch_available from transform...

[View in documentation](test_modeling_glm.py_docs.md)

### `AutoTokenizer`

Occurrences: 6

Context: ...t  from transformers import AutoModelForCausalLM, AutoTokenizer, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_glm.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_glm.py_docs.md)

### `GlmIntegrationTest`

Occurrences: 1

Context: ...er   @slow @require_torch_large_accelerator class GlmIntegrationTest(unittest.TestCase):     input_text = ["Hello I am...

[View in documentation](test_modeling_glm.py_docs.md)

### `GlmModel`

Occurrences: 2

Context: ...ort torch      from transformers import (         GlmModel,     )   @require_torch class GlmModelTester(Caus...

[View in documentation](test_modeling_glm.py_docs.md)

### `GlmModelTest`

Occurrences: 1

Context: ...ase_model_class = GlmModel   @require_torch class GlmModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_glm.py_docs.md)

### `GlmModelTester`

Occurrences: 2

Context: ... (         GlmModel,     )   @require_torch class GlmModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_glm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_glm.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Glm model."""  import unittest  import pytest  fr...

[View in documentation](test_modeling_glm.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ch class GlmModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = GlmModelTester   @slow...

[View in documentation](test_modeling_glm.py_docs.md)

### `attn_implementation`

Occurrences: 3

Context: ...id,             dtype=torch.bfloat16,             attn_implementation="eager",             revision=self.revision,     ...

[View in documentation](test_modeling_glm.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = GlmModel   @require_torch class GlmModelTest(Ca...

[View in documentation](test_modeling_glm.py_docs.md)

### `batch_decode`

Occurrences: 5

Context: ... do_sample=False)         output_text = tokenizer.batch_decode(output, skip_special_tokens=True)          self.a...

[View in documentation](test_modeling_glm.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...celerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_glm.py_docs.md)

### `do_sample`

Occurrences: 5

Context: ...put = model.generate(**inputs, max_new_tokens=20, do_sample=False)         output_text = tokenizer.batch_deco...

[View in documentation](test_modeling_glm.py_docs.md)

### `expected_texts`

Occurrences: 2

Context: ...EXTS)      def test_model_9b_eager(self):         expected_texts = Expectations({             (None, None): [     ...

[View in documentation](test_modeling_glm.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ..._TEXTS)      @require_flash_attn     @pytest.mark.flash_attn_test     def test_model_9b_flash_attn(self):         E...

[View in documentation](test_modeling_glm.py_docs.md)

### `from_pretrained`

Occurrences: 10

Context: ...,         ]          model = AutoModelForCausalLM.from_pretrained(self.model_id, dtype=torch.float16, revision=self...

[View in documentation](test_modeling_glm.py_docs.md)

### `get_expectation`

Occurrences: 1

Context: ...fmt: skip         EXPECTED_TEXTS = expected_texts.get_expectation()          model = AutoModelForCausalLM.from_pret...

[View in documentation](test_modeling_glm.py_docs.md)

### `input_text`

Occurrences: 6

Context: ... class GlmIntegrationTest(unittest.TestCase):     input_text = ["Hello I am doing", "Hi today"]     model_id =...

[View in documentation](test_modeling_glm.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...rmers import AutoModelForCausalLM, AutoTokenizer, is_torch_available from transformers.testing_utils import (     Expe...

[View in documentation](test_modeling_glm.py_docs.md)

### `max_new_tokens`

Occurrences: 5

Context: ...evice)          output = model.generate(**inputs, max_new_tokens=20, do_sample=False)         output_text = tokeni...

[View in documentation](test_modeling_glm.py_docs.md)

### `model_id`

Occurrences: 11

Context: ...input_text = ["Hello I am doing", "Hi today"]     model_id = "THUDM/glm-4-9b"     revision = "refs/pr/15"   ...

[View in documentation](test_modeling_glm.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = GlmModelTester   @slow @require_torch_large_acc...

[View in documentation](test_modeling_glm.py_docs.md)

### `output_text`

Occurrences: 10

Context: ...puts, max_new_tokens=20, do_sample=False)         output_text = tokenizer.batch_decode(output, skip_special_tok...

[View in documentation](test_modeling_glm.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...he PyTorch Glm model."""  import unittest  import pytest  from transformers import AutoModelForCausalLM, A...

[View in documentation](test_modeling_glm.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...mers.testing_utils import (     Expectations,     require_flash_attn,     require_torch,     require_torch_large_accel...

[View in documentation](test_modeling_glm.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...t (     Expectations,     require_flash_attn,     require_torch,     require_torch_large_accelerator,     slow,  ...

[View in documentation](test_modeling_glm.py_docs.md)

### `require_torch_large_accelerator`

Occurrences: 2

Context: ...s,     require_flash_attn,     require_torch,     require_torch_large_accelerator,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_glm.py_docs.md)

### `return_tensors`

Occurrences: 5

Context: ...sion)         inputs = tokenizer(self.input_text, return_tensors="pt", padding=True).to(torch_device)          out...

[View in documentation](test_modeling_glm.py_docs.md)

### `skip_special_tokens`

Occurrences: 5

Context: ...     output_text = tokenizer.batch_decode(output, skip_special_tokens=True)          self.assertEqual(output_text, EXPE...

[View in documentation](test_modeling_glm.py_docs.md)

### `test_model_9b_bf16`

Occurrences: 1

Context: ...assertEqual(output_text, EXPECTED_TEXTS)      def test_model_9b_bf16(self):         EXPECTED_TEXTS = [             "He...

[View in documentation](test_modeling_glm.py_docs.md)

### `test_model_9b_eager`

Occurrences: 1

Context: ...assertEqual(output_text, EXPECTED_TEXTS)      def test_model_9b_eager(self):         expected_texts = Expectations({   ...

[View in documentation](test_modeling_glm.py_docs.md)

### `test_model_9b_flash_attn`

Occurrences: 1

Context: ...ash_attn     @pytest.mark.flash_attn_test     def test_model_9b_flash_attn(self):         EXPECTED_TEXTS = [             "He...

[View in documentation](test_modeling_glm.py_docs.md)

### `test_model_9b_fp16`

Occurrences: 1

Context: ...DM/glm-4-9b"     revision = "refs/pr/15"      def test_model_9b_fp16(self):         EXPECTED_TEXTS = [             "He...

[View in documentation](test_modeling_glm.py_docs.md)

### `test_model_9b_sdpa`

Occurrences: 1

Context: ...assertEqual(output_text, EXPECTED_TEXTS)      def test_model_9b_sdpa(self):         EXPECTED_TEXTS = [             "He...

[View in documentation](test_modeling_glm.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...toTokenizer, is_torch_available from transformers.testing_utils import (     Expectations,     require_flash_attn...

[View in documentation](test_modeling_glm.py_docs.md)

### `torch`

Occurrences: 6

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         GlmModel,...

[View in documentation](test_modeling_glm.py_docs.md)

### `torch_device`

Occurrences: 11

Context: ...   require_torch_large_accelerator,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_glm.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...m model."""  import unittest  import pytest  from transformers import AutoModelForCausalLM, AutoTokenizer, is_to...

[View in documentation](test_modeling_glm.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rCausalLM, AutoTokenizer, is_torch_available from transformers.testing_utils import (     Expectations,     require_flash_attn...

[View in documentation](test_modeling_glm.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...sting suite for the PyTorch Glm model."""  import unittest  import pytest  from transformers import AutoMode...

[View in documentation](test_modeling_glm.py_docs.md)

