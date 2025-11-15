# Keywords: test_hub_kernels.py

**File**: `tests/integrations/test_hub_kernels.py`
**Keywords extracted**: 25

---

## Keyword Index

### `DummyLayer`

Occurrences: 1

Context: ...orator = hub_kernels.use_kernel_forward_from_hub("DummyLayer")              # Verify that the kernels function...

[View in documentation](test_hub_kernels.py_docs.md)

### `FooClass`

Occurrences: 3

Context: ...y that we get a no-op decorator             class FooClass:                 pass              result = decor...

[View in documentation](test_hub_kernels.py_docs.md)

### `FooLayer`

Occurrences: 4

Context: ...         hub_kernels.use_kernel_forward_from_hub("FooLayer")              # Verify that the kernels function...

[View in documentation](test_hub_kernels.py_docs.md)

### `HubKernelsTests`

Occurrences: 1

Context: ...s import require_kernels   @require_kernels class HubKernelsTests(unittest.TestCase):     def test_disable_hub_kern...

[View in documentation](test_hub_kernels.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...  @require_kernels class HubKernelsTests(unittest.TestCase):     def test_disable_hub_kernels(self):        ...

[View in documentation](test_hub_kernels.py_docs.md)

### `assert_called_once_with`

Occurrences: 2

Context: ...ct argument             mocked_use_kernel_forward.assert_called_once_with("FooLayer")      @patch("kernels.use_kernel_forwa...

[View in documentation](test_hub_kernels.py_docs.md)

### `assert_not_called`

Occurrences: 1

Context: ...ever called             mocked_use_kernel_forward.assert_not_called()              # Verify that we get a no-op decor...

[View in documentation](test_hub_kernels.py_docs.md)

### `env_without_hub_kernels`

Occurrences: 4

Context: ...KERNELS from the environment if it exists         env_without_hub_kernels = {k: v for k, v in os.environ.items() if k != "U...

[View in documentation](test_hub_kernels.py_docs.md)

### `hub_kernels`

Occurrences: 18

Context: ...            from transformers.integrations import hub_kernels              importlib.reload(hub_kernels)       ...

[View in documentation](test_hub_kernels.py_docs.md)

### `importlib`

Occurrences: 12

Context: ...ironment variable takes effect             import importlib              from transformers.integrations impor...

[View in documentation](test_hub_kernels.py_docs.md)

### `mocked_use_kernel_forward`

Occurrences: 6

Context: ...l_forward_from_hub_not_called_when_disabled(self, mocked_use_kernel_forward):         """         Test that kernels.use_kerne...

[View in documentation](test_hub_kernels.py_docs.md)

### `patch`

Occurrences: 10

Context: ...port os import unittest from unittest.mock import patch  from transformers.testing_utils import require_k...

[View in documentation](test_hub_kernels.py_docs.md)

### `require_kernels`

Occurrences: 2

Context: ...ort patch  from transformers.testing_utils import require_kernels   @require_kernels class HubKernelsTests(unittest...

[View in documentation](test_hub_kernels.py_docs.md)

### `test_disable_hub_kernels`

Occurrences: 1

Context: ...class HubKernelsTests(unittest.TestCase):     def test_disable_hub_kernels(self):         """         Test that _kernels_ena...

[View in documentation](test_hub_kernels.py_docs.md)

### `test_enable_hub_kernels_default`

Occurrences: 1

Context: ...ssertFalse(hub_kernels._kernels_enabled)      def test_enable_hub_kernels_default(self):         """         Test that _kernels_ena...

[View in documentation](test_hub_kernels.py_docs.md)

### `test_enable_hub_kernels_on`

Occurrences: 1

Context: ...assertTrue(hub_kernels._kernels_enabled)      def test_enable_hub_kernels_on(self):         """         Test that _kernels_ena...

[View in documentation](test_hub_kernels.py_docs.md)

### `test_use_kernel_forward_from_hub_called_when_enabled_default`

Occurrences: 1

Context: ...ch("kernels.use_kernel_forward_from_hub")     def test_use_kernel_forward_from_hub_called_when_enabled_default(self, mocked_use_kernel_forward):         """    ...

[View in documentation](test_hub_kernels.py_docs.md)

### `test_use_kernel_forward_from_hub_called_when_enabled_on`

Occurrences: 1

Context: ...ch("kernels.use_kernel_forward_from_hub")     def test_use_kernel_forward_from_hub_called_when_enabled_on(self, mocked_use_kernel_forward):         """    ...

[View in documentation](test_hub_kernels.py_docs.md)

### `test_use_kernel_forward_from_hub_not_called_when_disabled`

Occurrences: 1

Context: ...ch("kernels.use_kernel_forward_from_hub")     def test_use_kernel_forward_from_hub_not_called_when_disabled(self, mocked_use_kernel_forward):         """    ...

[View in documentation](test_hub_kernels.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rom unittest.mock import patch  from transformers.testing_utils import require_kernels   @require_kernels class H...

[View in documentation](test_hub_kernels.py_docs.md)

### `transformers.integrations`

Occurrences: 6

Context: ...ct             import importlib              from transformers.integrations import hub_kernels              importlib.reload(...

[View in documentation](test_hub_kernels.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rt unittest from unittest.mock import patch  from transformers.testing_utils import require_kernels   @require_kernels class H...

[View in documentation](test_hub_kernels.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...import os import unittest from unittest.mock import patch  from transformer...

[View in documentation](test_hub_kernels.py_docs.md)

### `unittest.mock`

Occurrences: 1

Context: ...import os import unittest from unittest.mock import patch  from transformers.testing_utils imp...

[View in documentation](test_hub_kernels.py_docs.md)

### `use_kernel_forward_from_hub`

Occurrences: 9

Context: ...ub_kernels._kernels_enabled)      @patch("kernels.use_kernel_forward_from_hub")     def test_use_kernel_forward_from_hub_not_ca...

[View in documentation](test_hub_kernels.py_docs.md)

