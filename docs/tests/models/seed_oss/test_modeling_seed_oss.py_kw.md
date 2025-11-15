# Keywords: test_modeling_seed_oss.py

**File**: `tests/models/seed_oss/test_modeling_seed_oss.py`
**Keywords extracted**: 50

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 4

Context: ...unittest  import pytest  from transformers import AutoModelForCausalLM, AutoTokenizer, is_torch_available from transform...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `AutoTokenizer`

Occurrences: 4

Context: ...t  from transformers import AutoModelForCausalLM, AutoTokenizer, is_torch_available from transformers.testing_uti...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `ByteDance`

Occurrences: 6

Context: ...ase):     input_text = ["How to make pasta?", "Hi ByteDance-Seed"]     model_id = "ByteDance-Seed/Seed-OSS-36...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ... torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 Bytedance-Seed Ltd and the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch SeedOss model."""  import unittest  import pytest...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `SeedOss`

Occurrences: 1

Context: ...der the License. """Testing suite for the PyTorch SeedOss model."""  import unittest  import pytest  from t...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `SeedOssIntegrationTest`

Occurrences: 1

Context: ...6]   @slow @require_torch_large_accelerator class SeedOssIntegrationTest(unittest.TestCase):     input_text = ["How to mak...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `SeedOssModel`

Occurrences: 2

Context: ...ort torch      from transformers import (         SeedOssModel,     )   class SeedOssModelTester(CausalLMModelTe...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `SeedOssModelTest`

Occurrences: 1

Context: ...model_class = SeedOssModel   @require_torch class SeedOssModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `SeedOssModelTester`

Occurrences: 2

Context: ...mers import (         SeedOssModel,     )   class SeedOssModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...lass SeedOssModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = SeedOssModelTester    ...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `attn_implementation`

Occurrences: 2

Context: ...          torch_dtype=torch.bfloat16,             attn_implementation="eager",             device_map="auto",         )...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = SeedOssModel   @require_torch class SeedOssMode...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ... do_sample=False)         output_text = tokenizer.batch_decode(output, skip_special_tokens=True)          self.a...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...large_gpu,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `device_map`

Occurrences: 3

Context: ...         attn_implementation="eager",             device_map="auto",         )          tokenizer = AutoTokeni...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `do_sample`

Occurrences: 3

Context: ...put = model.generate(**inputs, max_new_tokens=20, do_sample=False)         output_text = tokenizer.batch_deco...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `embed_tokens`

Occurrences: 3

Context: ...token_type_ids=False).to(             model.model.embed_tokens.weight.device         )          output = model.g...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...ttn     @require_torch_large_gpu     @pytest.mark.flash_attn_test     def test_model_36b_flash_attn(self):         ...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...,         ]          model = AutoModelForCausalLM.from_pretrained(             "ByteDance-Seed/Seed-OSS-36B-Base", ...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `gc_collect`

Occurrences: 2

Context: ...   def setUp(self):         cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(to...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `input_text`

Occurrences: 4

Context: ...ss SeedOssIntegrationTest(unittest.TestCase):     input_text = ["How to make pasta?", "Hi ByteDance-Seed"]    ...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `is_torch_available`

Occurrences: 3

Context: ...rmers import AutoModelForCausalLM, AutoTokenizer, is_torch_available from transformers.testing_utils import (     clea...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `max_new_tokens`

Occurrences: 3

Context: ...     )          output = model.generate(**inputs, max_new_tokens=20, do_sample=False)         output_text = tokeni...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `model_id`

Occurrences: 6

Context: ...= ["How to make pasta?", "Hi ByteDance-Seed"]     model_id = "ByteDance-Seed/Seed-OSS-36B-Base"      def set...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ... = SeedOssModelTester     _is_stateful = True     model_split_percents = [0.5, 0.6]   @slow @require_torch_large_acceler...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = SeedOssModelTester     _is_stateful = True     ...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `output_text`

Occurrences: 6

Context: ...puts, max_new_tokens=20, do_sample=False)         output_text = tokenizer.batch_decode(output, skip_special_tok...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...yTorch SeedOss model."""  import unittest  import pytest  from transformers import AutoModelForCausalLM, A...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `require_flash_attn`

Occurrences: 2

Context: ...nsformers.testing_utils import (     cleanup,     require_flash_attn,     require_torch,     require_torch_large_accel...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...import (     cleanup,     require_flash_attn,     require_torch,     require_torch_large_accelerator,     require...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `require_torch_large_accelerator`

Occurrences: 2

Context: ...p,     require_flash_attn,     require_torch,     require_torch_large_accelerator,     require_torch_large_gpu,     slow,     torch...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `require_torch_large_gpu`

Occurrences: 2

Context: ...e_torch,     require_torch_large_accelerator,     require_torch_large_gpu,     slow,     torch_device, )  from ...causal_lm...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...l_id)         inputs = tokenizer(self.input_text, return_tensors="pt", padding=True, return_token_type_ids=False)....

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `return_token_type_ids`

Occurrences: 3

Context: ...lf.input_text, return_tensors="pt", padding=True, return_token_type_ids=False).to(             model.model.embed_tokens.w...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `setUp`

Occurrences: 1

Context: ..._id = "ByteDance-Seed/Seed-OSS-36B-Base"      def setUp(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...     output_text = tokenizer.batch_decode(output, skip_special_tokens=True)          self.assertEqual(output_text, EXPE...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `tearDown`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def tearDown(self):         cleanup(torch_device, gc_collect=T...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `test_model_36b_eager`

Occurrences: 1

Context: ...  cleanup(torch_device, gc_collect=True)      def test_model_36b_eager(self):         EXPECTED_TEXTS = [             "Ho...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `test_model_36b_flash_attn`

Occurrences: 1

Context: ...arge_gpu     @pytest.mark.flash_attn_test     def test_model_36b_flash_attn(self):         EXPECTED_TEXTS = [             "Ho...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `test_model_36b_sdpa`

Occurrences: 1

Context: ...assertEqual(output_text, EXPECTED_TEXTS)      def test_model_36b_sdpa(self):         EXPECTED_TEXTS = [             "Ho...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...toTokenizer, is_torch_available from transformers.testing_utils import (     cleanup,     require_flash_attn,    ...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `torch`

Occurrences: 4

Context: ...ModelTester   if is_torch_available():     import torch      from transformers import (         SeedOssMo...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...rator,     require_torch_large_gpu,     slow,     torch_device, )  from ...causal_lm_tester import CausalLMModel...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `torch_dtype`

Occurrences: 3

Context: ...  "ByteDance-Seed/Seed-OSS-36B-Base",             torch_dtype=torch.bfloat16,             attn_implementation="...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...s model."""  import unittest  import pytest  from transformers import AutoModelForCausalLM, AutoTokenizer, is_to...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rCausalLM, AutoTokenizer, is_torch_available from transformers.testing_utils import (     cleanup,     require_flash_attn,    ...

[View in documentation](test_modeling_seed_oss.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...g suite for the PyTorch SeedOss model."""  import unittest  import pytest  from transformers import AutoMode...

[View in documentation](test_modeling_seed_oss.py_docs.md)

