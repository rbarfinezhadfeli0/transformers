# Keywords: test_skip_decorators.py

**File**: `tests/utils/test_skip_decorators.py`
**Keywords extracted**: 24

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2019-present, the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_skip_decorators.py_docs.md)

### `SkipTester`

Occurrences: 1

Context: ..."should have been skipped"   @require_torch class SkipTester(unittest.TestCase):     @slow     @require_torch_...

[View in documentation](test_skip_decorators.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...ipped"   @require_torch class SkipTester(unittest.TestCase):     @slow     @require_torch_accelerator     de...

[View in documentation](test_skip_decorators.py_docs.md)

### `check_slow`

Occurrences: 5

Context: ...our skip decorators with 3rd party decorators def check_slow():     run_slow = bool(os.getenv("RUN_SLOW", "0")...

[View in documentation](test_skip_decorators.py_docs.md)

### `check_slow_torch_accelerator`

Occurrences: 5

Context: ...   assert False, "should have been skipped"   def check_slow_torch_accelerator():     run_slow = bool(os.getenv("RUN_SLOW", "0")...

[View in documentation](test_skip_decorators.py_docs.md)

### `check_slow_torch_cuda`

Occurrences: 1

Context: ... # test that we can stack our skip decorators def check_slow_torch_cuda():     run_slow = bool(os.getenv("RUN_SLOW", "0")...

[View in documentation](test_skip_decorators.py_docs.md)

### `parameterized`

Occurrences: 8

Context: ...py  import os import unittest  import pytest from parameterized import parameterized  from transformers.testing_u...

[View in documentation](test_skip_decorators.py_docs.md)

### `pytest`

Occurrences: 7

Context: ...ll combinations should get covered # # RUN_SLOW=1 pytest -rA tests/test_skip_decorators.py # RUN_SLOW=1 CU...

[View in documentation](test_skip_decorators.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...meterized  from transformers.testing_utils import require_torch, require_torch_accelerator, slow, torch_device   ...

[View in documentation](test_skip_decorators.py_docs.md)

### `require_torch_accelerator`

Occurrences: 5

Context: ... transformers.testing_utils import require_torch, require_torch_accelerator, slow, torch_device   # skipping in unittest test...

[View in documentation](test_skip_decorators.py_docs.md)

### `run_slow`

Occurrences: 6

Context: ...s with 3rd party decorators def check_slow():     run_slow = bool(os.getenv("RUN_SLOW", "0"))     if run_slo...

[View in documentation](test_skip_decorators.py_docs.md)

### `test_2_skips_slow_first`

Occurrences: 1

Context: ...     @slow     @require_torch_accelerator     def test_2_skips_slow_first(self):         check_slow_torch_accelerator()    ...

[View in documentation](test_skip_decorators.py_docs.md)

### `test_2_skips_slow_last`

Occurrences: 1

Context: ...     @require_torch_accelerator     @slow     def test_2_skips_slow_last(self):         check_slow_torch_accelerator()    ...

[View in documentation](test_skip_decorators.py_docs.md)

### `test_param_slow_first`

Occurrences: 2

Context: ...e tests     # 1. @slow manages to correctly skip `test_param_slow_first`     # 2. but then `parameterized` creates new te...

[View in documentation](test_skip_decorators.py_docs.md)

### `test_param_slow_last`

Occurrences: 1

Context: ...  @parameterized.expand(params)     @slow     def test_param_slow_last(self, param=None):         check_slow()   # skipp...

[View in documentation](test_skip_decorators.py_docs.md)

### `test_pytest_2_skips_slow_first`

Occurrences: 1

Context: ...t all here   @slow @require_torch_accelerator def test_pytest_2_skips_slow_first():     check_slow_torch_accelerator()   @require_...

[View in documentation](test_skip_decorators.py_docs.md)

### `test_pytest_2_skips_slow_last`

Occurrences: 1

Context: ...elerator()   @require_torch_accelerator @slow def test_pytest_2_skips_slow_last():     check_slow_torch_accelerator()   @slow @py...

[View in documentation](test_skip_decorators.py_docs.md)

### `test_pytest_param_slow_first`

Occurrences: 1

Context: ... @slow @pytest.mark.parametrize("param", [1]) def test_pytest_param_slow_first(param):     check_slow()   @pytest.mark.parametri...

[View in documentation](test_skip_decorators.py_docs.md)

### `test_pytest_param_slow_last`

Occurrences: 1

Context: ... @pytest.mark.parametrize("param", [1]) @slow def test_pytest_param_slow_last(param):     check_slow() ...

[View in documentation](test_skip_decorators.py_docs.md)

### `test_skip_decorators`

Occurrences: 4

Context: ...hould get covered # # RUN_SLOW=1 pytest -rA tests/test_skip_decorators.py # RUN_SLOW=1 CUDA_VISIBLE_DEVICES="" pytest -r...

[View in documentation](test_skip_decorators.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...meterized import parameterized  from transformers.testing_utils import require_torch, require_torch_accelerator, ...

[View in documentation](test_skip_decorators.py_docs.md)

### `torch_device`

Occurrences: 3

Context: ...t require_torch, require_torch_accelerator, slow, torch_device   # skipping in unittest tests  params = [(1,)]  ...

[View in documentation](test_skip_decorators.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...est from parameterized import parameterized  from transformers.testing_utils import require_torch, require_torch_accelerator, ...

[View in documentation](test_skip_decorators.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...A tests/test_skip_decorators.py  import os import unittest  import pytest from parameterized import paramete...

[View in documentation](test_skip_decorators.py_docs.md)

