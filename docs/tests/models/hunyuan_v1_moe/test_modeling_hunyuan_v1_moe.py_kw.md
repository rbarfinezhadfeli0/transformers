# Keywords: test_modeling_hunyuan_v1_moe.py

**File**: `tests/models/hunyuan_v1_moe/test_modeling_hunyuan_v1_moe.py`
**Keywords extracted**: 48

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...rs import (         AutoModelForCausalLM,         AutoTokenizer,         HunYuanMoEV1Model,     )  from ...causal...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ...oEV1Model,     )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   class HunYuanMoEV1ModelTes...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...) 2024 THL A29 Limited, a Tencent company and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `HunYuanMoEV1IntegrationTest`

Occurrences: 1

Context: ..._cache(self):         pass   @require_torch class HunYuanMoEV1IntegrationTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `HunYuanMoEV1ModelTest`

Occurrences: 1

Context: ..._class = HunYuanMoEV1Model   @require_torch class HunYuanMoEV1ModelTest(CausalLMModelTest, unittest.TestCase):     test_a...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `HunYuanMoEV1ModelTester`

Occurrences: 2

Context: ...rt CausalLMModelTest, CausalLMModelTester   class HunYuanMoEV1ModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch HunYuanMoEV1 model."""  import unittest  import p...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...HunYuanMoEV1ModelTest(CausalLMModelTest, unittest.TestCase):     test_all_params_have_gradient = False     m...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `add_generation_prompt`

Occurrences: 1

Context: ... messages,             tokenize=True,             add_generation_prompt=True,             return_tensors="pt",         ) ...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `apply_chat_template`

Occurrences: 1

Context: ...pt},         ]         tokenized_chat = tokenizer.apply_chat_template(             messages,             tokenize=True,...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = HunYuanMoEV1Model   @require_torch class HunYua...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...enizer,         HunYuanMoEV1Model,     )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   c...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...   self,         pipeline_test_case_name,         config_class,         model_architecture,         tokenizer_na...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `device_map`

Occurrences: 1

Context: ...ned(             "tencent/Hunyuan-A13B-Instruct", device_map="auto", dtype=torch.bfloat16         )         me...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `feature_extractor_name`

Occurrences: 1

Context: ...nizer_name,         image_processor_name,         feature_extractor_name,         processor_name,     ):         return Tr...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...gular exercise"         tokenizer = AutoTokenizer.from_pretrained("tencent/Hunyuan-A13B-Instruct")         model = ...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...   def setUp(self):         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...           return_tensors="pt",         )         generated_ids = model.generate(tokenized_chat.to(model.device),...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `image_processor_name`

Occurrences: 1

Context: ...del_architecture,         tokenizer_name,         image_processor_name,         feature_extractor_name,         processo...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `is_pipeline_test_to_skip`

Occurrences: 1

Context: ...l_tester_class = HunYuanMoEV1ModelTester      def is_pipeline_test_to_skip(         self,         pipeline_test_case_name,  ...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...ort pytest import torch  from transformers import is_torch_available from transformers.testing_utils import (     clea...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...= model.generate(tokenized_chat.to(model.device), max_new_tokens=10, top_k=1)         text = tokenizer.decode(gene...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `model_architecture`

Occurrences: 1

Context: ...ine_test_case_name,         config_class,         model_architecture,         tokenizer_name,         image_processor_...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...e):     test_all_params_have_gradient = False     model_tester_class = HunYuanMoEV1ModelTester      def is_pipeline_te...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `pipeline_test_case_name`

Occurrences: 1

Context: ...f is_pipeline_test_to_skip(         self,         pipeline_test_case_name,         config_class,         model_architecture...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `processor_name`

Occurrences: 1

Context: ...sor_name,         feature_extractor_name,         processor_name,     ):         return True      @unittest.skip("...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...h HunYuanMoEV1 model."""  import unittest  import pytest import torch  from transformers import is_torch_a...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...nsformers.testing_utils import (     cleanup,     require_torch,     slow,     torch_device, )   if is_torch_avai...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...          add_generation_prompt=True,             return_tensors="pt",         )         generated_ids = model.gen...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `setUp`

Occurrences: 1

Context: ...nMoEV1IntegrationTest(unittest.TestCase):     def setUp(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `test_all_params_have_gradient`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     test_all_params_have_gradient = False     model_tester_class = HunYuanMoEV1Mode...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `test_generate_compilation_all_outputs`

Occurrences: 1

Context: ...ted")     @pytest.mark.torch_compile_test     def test_generate_compilation_all_outputs(self):         pass      @unittest.skip("Hunyuan ...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `test_generate_compile_model_forward`

Occurrences: 1

Context: ...ted")     @pytest.mark.torch_compile_test     def test_generate_compile_model_forward(self):         pass      @unittest.skip("Hunyuan ...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `test_generate_from_inputs_embeds_with_static_cache`

Occurrences: 1

Context: ...nittest.skip("Hunyuan model Unsupported")     def test_generate_from_inputs_embeds_with_static_cache(self):         pass      @unittest.skip("Hunyuan ...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `test_generate_with_static_cache`

Occurrences: 1

Context: ...nittest.skip("Hunyuan model Unsupported")     def test_generate_with_static_cache(self):         pass   @require_torch class HunYua...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `test_model_generation`

Occurrences: 1

Context: ...torch_device, gc_collect=True)      @slow     def test_model_generation(self):         # we will compele this when model ...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     cleanup,     require_torch,     slow...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `tokenized_chat`

Occurrences: 2

Context: ...e": "user", "content": prompt},         ]         tokenized_chat = tokenizer.apply_chat_template(             mess...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `tokenizer_name`

Occurrences: 1

Context: ...config_class,         model_architecture,         tokenizer_name,         image_processor_name,         feature_ex...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `top_k`

Occurrences: 1

Context: ...kenized_chat.to(model.device), max_new_tokens=10, top_k=1)         text = tokenizer.decode(generated_ids[...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `torch`

Occurrences: 2

Context: ... model."""  import unittest  import pytest import torch  from transformers import is_torch_available from...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `torch_compile_test`

Occurrences: 2

Context: ...kip("Hunyuan model Unsupported")     @pytest.mark.torch_compile_test     def test_generate_compilation_all_outputs(sel...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...t (     cleanup,     require_torch,     slow,     torch_device, )   if is_torch_available():     from transforme...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...import unittest  import pytest import torch  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     cleanup,     require_torch,     slow...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

### `unittest`

Occurrences: 7

Context: ...te for the PyTorch HunYuanMoEV1 model."""  import unittest  import pytest import torch  from transformers im...

[View in documentation](test_modeling_hunyuan_v1_moe.py_docs.md)

