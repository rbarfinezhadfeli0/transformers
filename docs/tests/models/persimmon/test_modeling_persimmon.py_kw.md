# Keywords: test_modeling_persimmon.py

**File**: `tests/models/persimmon/test_modeling_persimmon.py`
**Keywords extracted**: 43

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 2

Context: ...ort torch      from transformers import (         AutoTokenizer,         BitsAndBytesConfig,         PersimmonFor...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `BitsAndBytesConfig`

Occurrences: 3

Context: ...nsformers import (         AutoTokenizer,         BitsAndBytesConfig,         PersimmonForCausalLM,         PersimmonF...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ...mmonModel,     )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   class PersimmonModelTester...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `PersimmonForSequenceClassification`

Occurrences: 3

Context: ...ytesConfig,         PersimmonForCausalLM,         PersimmonForSequenceClassification,         PersimmonForTokenClassification,        ...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `PersimmonForTokenClassification`

Occurrences: 2

Context: ...      PersimmonForSequenceClassification,         PersimmonForTokenClassification,         PersimmonModel,     )  from ...causal_lm...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `PersimmonIntegrationTest`

Occurrences: 1

Context: ...on_ids(self):         pass   @require_torch class PersimmonIntegrationTest(unittest.TestCase):     @slow     @require_torch_...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `PersimmonModel`

Occurrences: 3

Context: ...         PersimmonForTokenClassification,         PersimmonModel,     )  from ...causal_lm_tester import CausalLMM...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `PersimmonModelTest`

Occurrences: 1

Context: ...del_class = PersimmonModel   @require_torch class PersimmonModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `PersimmonModelTester`

Occurrences: 2

Context: ...rt CausalLMModelTest, CausalLMModelTester   class PersimmonModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Persimmon model."""  import gc import unittest  f...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...ss PersimmonModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = PersimmonModelTester  ...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...mean` to avoid `nan` values         torch.testing.assert_close(out.cpu().to(torch.float32).mean(-1), EXPECTED_ME...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `backend_empty_cache`

Occurrences: 3

Context: ...able from transformers.testing_utils import (     backend_empty_cache,     require_bitsandbytes,     require_torch,    ...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = PersimmonModel   @require_torch class Persimmon...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...ification,         PersimmonModel,     )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   c...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `device_map`

Occurrences: 2

Context: ...itsAndBytesConfig(load_in_8bit=True),             device_map={"": 0},             dtype=torch.float16,        ...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ..., 2834, 338]         model = PersimmonForCausalLM.from_pretrained(             "adept/persimmon-8b-chat",          ...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `generated_ids`

Occurrences: 2

Context: ...   )          # greedy generation outputs         generated_ids = model.generate(input_ids, max_new_tokens=64)   ...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...     def test_model_8b_chat_logits(self):         input_ids = [1, 306, 4658, 278, 6593, 310, 2834, 338]      ...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...port gc import unittest  from transformers import is_torch_available from transformers.testing_utils import (     back...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ...        generated_ids = model.generate(input_ids, max_new_tokens=64)         text = tokenizer.decode(generated_ids...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = PersimmonModelTester     pipeline_model_mapping...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 1

Context: ...    model_tester_class = PersimmonModelTester     pipeline_model_mapping = (         {             "feature-extraction": P...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `quantization_config`

Occurrences: 2

Context: ...           "adept/persimmon-8b-chat",             quantization_config=BitsAndBytesConfig(load_in_8bit=True),           ...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `require_bitsandbytes`

Occurrences: 3

Context: ...sting_utils import (     backend_empty_cache,     require_bitsandbytes,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ...ackend_empty_cache,     require_bitsandbytes,     require_torch,     require_torch_accelerator,     require_torch...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `require_torch_accelerator`

Occurrences: 3

Context: ...     require_bitsandbytes,     require_torch,     require_torch_accelerator,     require_torch_fp16,     slow,     torch_devi...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...lse)         input_ids = tokenizer.encode(prompt, return_tensors="pt").to(torch_device)         model = PersimmonF...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...        text = tokenizer.decode(generated_ids[0], skip_special_tokens=True)         self.assertEqual(EXPECTED_TEXT_COMP...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `test_eager_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...ry norm which doesn't work with packing")     def test_eager_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("Persimmo...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `test_flash_attention_2_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...ry norm which doesn't work with packing")     def test_flash_attention_2_padding_matches_padding_free_with_position_ids(self):         pass      @unittest.skip("Persimmo...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `test_model_8b_chat_greedy_generation`

Occurrences: 1

Context: ...uire_torch_fp16     @require_bitsandbytes     def test_model_8b_chat_greedy_generation(self):         EXPECTED_TEXT_COMPLETION = """huma...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `test_model_8b_chat_logits`

Occurrences: 1

Context: ...rch_accelerator     @require_bitsandbytes     def test_model_8b_chat_logits(self):         input_ids = [1, 306, 4658, 278, 65...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `test_sdpa_padding_matches_padding_free_with_position_ids`

Occurrences: 1

Context: ...ry norm which doesn't work with packing")     def test_sdpa_padding_matches_padding_free_with_position_ids(self):         pass   @require_torch class Persim...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     backend_empty_cache,     require_bit...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `torch`

Occurrences: 11

Context: ...h_device, )   if is_torch_available():     import torch      from transformers import (         AutoToken...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `torch_device`

Occurrences: 5

Context: ...ccelerator,     require_torch_fp16,     slow,     torch_device, )   if is_torch_available():     import torch   ...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...simmon model."""  import gc import unittest  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     backend_empty_cache,     require_bit...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...the PyTorch Persimmon model."""  import gc import unittest  from transformers import is_torch_available from...

[View in documentation](test_modeling_persimmon.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...enizer.from_pretrained("adept/persimmon-8b-chat", use_fast=False)         input_ids = tokenizer.encode(promp...

[View in documentation](test_modeling_persimmon.py_docs.md)

