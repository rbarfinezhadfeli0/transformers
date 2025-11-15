# Keywords: test_modeling_apertus.py

**File**: `tests/models/apertus/test_modeling_apertus.py`
**Keywords extracted**: 24

---

## Keyword Index

### `ApertusIntegrationTest`

Occurrences: 1

Context: ...torch_accelerator @require_read_token @slow class ApertusIntegrationTest(unittest.TestCase):     pass ...

[View in documentation](test_modeling_apertus.py_docs.md)

### `ApertusModel`

Occurrences: 2

Context: ...mers import (         ApertusForCausalLM,         ApertusModel,     )   class ApertusModelTester(CausalLMModelTe...

[View in documentation](test_modeling_apertus.py_docs.md)

### `ApertusModelTest`

Occurrences: 1

Context: ...model_class = ApertusModel   @require_torch class ApertusModelTest(CausalLMModelTest, unittest.TestCase):     model_...

[View in documentation](test_modeling_apertus.py_docs.md)

### `ApertusModelTester`

Occurrences: 2

Context: ...sForCausalLM,         ApertusModel,     )   class ApertusModelTester(CausalLMModelTester):     if is_torch_available()...

[View in documentation](test_modeling_apertus.py_docs.md)

### `CausalLMModelTest`

Occurrences: 2

Context: ...tor,     slow, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   if is_torch_available():  ...

[View in documentation](test_modeling_apertus.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team and the Swiss AI Initiative. All rights...

[View in documentation](test_modeling_apertus.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...tions under the License. """Testing suite for the PyTorch Apertus model."""  import unittest  from transfor...

[View in documentation](test_modeling_apertus.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...lass ApertusModelTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = ApertusModelTester    ...

[View in documentation](test_modeling_apertus.py_docs.md)

### `base_model_class`

Occurrences: 1

Context: ...odelTester):     if is_torch_available():         base_model_class = ApertusModel   @require_torch class ApertusMode...

[View in documentation](test_modeling_apertus.py_docs.md)

### `causal_lm_tester`

Occurrences: 1

Context: ...  require_torch_accelerator,     slow, )  from ...causal_lm_tester import CausalLMModelTest, CausalLMModelTester   i...

[View in documentation](test_modeling_apertus.py_docs.md)

### `causal_mask`

Occurrences: 1

Context: ...his is because we are hitting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]...

[View in documentation](test_modeling_apertus.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...el."""  import unittest  from transformers import is_torch_available from transformers.testing_utils import (     requ...

[View in documentation](test_modeling_apertus.py_docs.md)

### `model_split_percents`

Occurrences: 1

Context: ...itting edge cases with the causal_mask buffer     model_split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_comp...

[View in documentation](test_modeling_apertus.py_docs.md)

### `model_tester_class`

Occurrences: 1

Context: ...elTest(CausalLMModelTest, unittest.TestCase):     model_tester_class = ApertusModelTester      # Need to use `0.8` ins...

[View in documentation](test_modeling_apertus.py_docs.md)

### `require_read_token`

Occurrences: 2

Context: ...able from transformers.testing_utils import (     require_read_token,     require_torch,     require_torch_accelerator...

[View in documentation](test_modeling_apertus.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...esting_utils import (     require_read_token,     require_torch,     require_torch_accelerator,     slow, )  from...

[View in documentation](test_modeling_apertus.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ... (     require_read_token,     require_torch,     require_torch_accelerator,     slow, )  from ...causal_lm_tester import Cau...

[View in documentation](test_modeling_apertus.py_docs.md)

### `test_cpu_offload`

Occurrences: 1

Context: ...er      # Need to use `0.8` instead of `0.9` for `test_cpu_offload`     # This is because we are hitting edge cases ...

[View in documentation](test_modeling_apertus.py_docs.md)

### `test_torch_compile_for_training`

Occurrences: 1

Context: ..._split_percents = [0.5, 0.7, 0.8]      # used in `test_torch_compile_for_training`     _torch_compile_train_cls = ApertusForCausalL...

[View in documentation](test_modeling_apertus.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import (     require_read_token,     require_torc...

[View in documentation](test_modeling_apertus.py_docs.md)

### `transformers`

Occurrences: 3

Context: ... PyTorch Apertus model."""  import unittest  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_modeling_apertus.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import (     require_read_token,     require_torc...

[View in documentation](test_modeling_apertus.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...g suite for the PyTorch Apertus model."""  import unittest  from transformers import is_torch_available from...

[View in documentation](test_modeling_apertus.py_docs.md)

