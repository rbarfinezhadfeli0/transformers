# Keywords: test_modeling_phi.py

**File**: `tests/models/phi/test_modeling_phi.py`
**Keywords extracted**: 41

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...ort torch      from transformers import (         AutoTokenizer,         PhiForCausalLM,         PhiModel,     ) ...

[View in documentation](test_modeling_phi.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_phi.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 Microsoft and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_phi.py_docs.md)

### `PhiIntegrationTest`

Occurrences: 1

Context: ...         return True   @slow @require_torch class PhiIntegrationTest(unittest.TestCase):     def test_model_phi_1_logi...

[View in documentation](test_modeling_phi.py_docs.md)

### `PhiModel`

Occurrences: 2

Context: ...   AutoTokenizer,         PhiForCausalLM,         PhiModel,     )   class PhiModelTester(CausalLMModelTester...

[View in documentation](test_modeling_phi.py_docs.md)

### `PhiModelTest`

Occurrences: 1

Context: ...ase_model_class = PhiModel   @require_torch class PhiModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_phi.py_docs.md)

### `PhiModelTester`

Occurrences: 2

Context: ...  PhiForCausalLM,         PhiModel,     )   class PhiModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_phi.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ions under the License.  """Testing suite for the PyTorch Phi model."""  import unittest  from transformers...

[View in documentation](test_modeling_phi.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ch class PhiModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = PhiModelTester      # ...

[View in documentation](test_modeling_phi.py_docs.md)

### `assert_close`

Occurrences: 3

Context: ...torch_device)  # fmt: skip          torch.testing.assert_close(EXPECTED_OUTPUT, output[0, :2, :30], rtol=1e-4, a...

[View in documentation](test_modeling_phi.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = PhiModel   @require_torch class PhiModelTest(Ca...

[View in documentation](test_modeling_phi.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...ax_new_tokens=30)         output_text = tokenizer.batch_decode(outputs)          EXPECTED_OUTPUT = [            ...

[View in documentation](test_modeling_phi.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...ire_torch,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_phi.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_phi.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         return Tr...

[View in documentation](test_modeling_phi.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...      )         }          model = PhiForCausalLM.from_pretrained("microsoft/phi-1").to(torch_device)         model...

[View in documentation](test_modeling_phi.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_phi.py_docs.md)

### `input_ids`

Occurrences: 9

Context: ...):     def test_model_phi_1_logits(self):         input_ids = {             "input_ids": torch.tensor(       ...

[View in documentation](test_modeling_phi.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...-8953-44a6-8f67-ccd69ca6a476/jobs/1012905     def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_phi.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...el."""  import unittest  from transformers import is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_phi.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...    )          outputs = model.generate(**inputs, max_new_tokens=30)         output_text = tokenizer.batch_decode(...

[View in documentation](test_modeling_phi.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_phi.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = PhiModelTester      # TODO (ydshieh): Check thi...

[View in documentation](test_modeling_phi.py_docs.md)

### `output_text`

Occurrences: 2

Context: ...del.generate(**inputs, max_new_tokens=30)         output_text = tokenizer.batch_decode(outputs)          EXPECT...

[View in documentation](test_modeling_phi.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 1

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_phi.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         return True   @slow @require_torc...

[View in documentation](test_modeling_phi.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...able from transformers.testing_utils import (     require_torch,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_phi.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...e?",             return_tensors="pt",             return_attention_mask=False,         )          outputs = model.generat...

[View in documentation](test_modeling_phi.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ... partner proposing a joint venture?",             return_tensors="pt",             return_attention_mask=False,   ...

[View in documentation](test_modeling_phi.py_docs.md)

### `test_model_phi_1_5_logits`

Occurrences: 1

Context: ...utput[0, :2, :30], rtol=1e-4, atol=1e-4)      def test_model_phi_1_5_logits(self):         input_ids = {             "input_i...

[View in documentation](test_modeling_phi.py_docs.md)

### `test_model_phi_1_logits`

Occurrences: 1

Context: ...ss PhiIntegrationTest(unittest.TestCase):     def test_model_phi_1_logits(self):         input_ids = {             "input_i...

[View in documentation](test_modeling_phi.py_docs.md)

### `test_model_phi_2_logits`

Occurrences: 1

Context: ...utput[0, :2, :30], rtol=1e-4, atol=1e-4)      def test_model_phi_2_logits(self):         input_ids = {             "input_i...

[View in documentation](test_modeling_phi.py_docs.md)

### `test_phi_2_generation`

Occurrences: 1

Context: ...utput[0, :2, :30], rtol=1e-3, atol=1e-3)      def test_phi_2_generation(self):         model = PhiForCausalLM.from_pretra...

[View in documentation](test_modeling_phi.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     require_torch,     slow,     torch_d...

[View in documentation](test_modeling_phi.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_phi.py_docs.md)

### `torch`

Occurrences: 13

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         AutoToken...

[View in documentation](test_modeling_phi.py_docs.md)

### `torch_device`

Occurrences: 10

Context: ...g_utils import (     require_torch,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_phi.py_docs.md)

### `transformers`

Occurrences: 4

Context: ... the PyTorch Phi model."""  import unittest  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_phi.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     require_torch,     slow,     torch_d...

[View in documentation](test_modeling_phi.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...sting suite for the PyTorch Phi model."""  import unittest  from transformers import is_torch_available from...

[View in documentation](test_modeling_phi.py_docs.md)

