# Keywords: test_modeling_hunyuan_v1_dense.py

**File**: `tests/models/hunyuan_v1_dense/test_modeling_hunyuan_v1_dense.py`
**Keywords extracted**: 30

---

## Keyword Index

### `CausalLMModelTest`

Occurrences: 2

Context: ...nseV1Model,     ) from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   class HunYuanDenseV1ModelT...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...) 2024 THL A29 Limited, a Tencent company and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1IntegrationTest`

Occurrences: 1

Context: ...    ):         return True   @require_torch class HunYuanDenseV1IntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1ModelTest`

Occurrences: 1

Context: ...lass = HunYuanDenseV1Model   @require_torch class HunYuanDenseV1ModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `HunYuanDenseV1ModelTester`

Occurrences: 2

Context: ...rt CausalLMModelTest, CausalLMModelTester   class HunYuanDenseV1ModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch HunYuanDenseV1 model."""  import unittest  from t...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...nYuanDenseV1ModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = HunYuanDenseV1ModelTes...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = HunYuanDenseV1Model   @require_torch class HunY...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...port (         HunYuanDenseV1Model,     ) from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   c...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         return Tr...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...   def setUp(self):         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...tester_class = HunYuanDenseV1ModelTester      def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...el."""  import unittest  from transformers import is_torch_available from transformers.testing_utils import (     clea...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = HunYuanDenseV1ModelTester      def is_pipeline_...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 1

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         return True   @require_torch clas...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...nsformers.testing_utils import (     cleanup,     require_torch,     slow,     torch_device, )   if is_torch_avai...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...enseV1IntegrationTest(unittest.TestCase):     def setUp(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `test_model_generation`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_model_generation(self):         # TODO Need new Dense Model       ...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     cleanup,     require_torch,     slow...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...t (     cleanup,     require_torch,     slow,     torch_device, )   if is_torch_available():     from transforme...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...h HunYuanDenseV1 model."""  import unittest  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     cleanup,     require_torch,     slow...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

### `unittest`

Occurrences: 3

Context: ... for the PyTorch HunYuanDenseV1 model."""  import unittest  from transformers import is_torch_available from...

[View in documentation](test_modeling_hunyuan_v1_dense.py_docs.md)

