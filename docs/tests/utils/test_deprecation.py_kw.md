# Keywords: test_deprecation.py

**File**: `tests/utils/test_deprecation.py`
**Keywords extracted**: 44

---

## Keyword Index

### `DeprecationDecoratorTester`

Occurrences: 1

Context: ...ort torch   INFINITE_VERSION = "9999.0.0"   class DeprecationDecoratorTester(unittest.TestCase):     def test_rename_kwarg(sel...

[View in documentation](test_deprecation.py_docs.md)

### `FutureWarning`

Occurrences: 4

Context: ...w_name, other_name          with self.assertWarns(FutureWarning):             dummy_function(deprecated_name="old...

[View in documentation](test_deprecation.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_deprecation.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ....0.0"   class DeprecationDecoratorTester(unittest.TestCase):     def test_rename_kwarg(self):         with w...

[View in documentation](test_deprecation.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ..._name, other_name          with self.assertRaises(ValueError):             dummy_function(deprecated_name="old...

[View in documentation](test_deprecation.py_docs.md)

### `__version__`

Occurrences: 3

Context: ...ed import parameterized  from transformers import __version__, is_torch_available from transformers.testing_uti...

[View in documentation](test_deprecation.py_docs.md)

### `additional_message`

Occurrences: 1

Context: ...warg("deprecated_name", version=INFINITE_VERSION, additional_message="Additional message")         def dummy_function(...

[View in documentation](test_deprecation.py_docs.md)

### `catch_warnings`

Occurrences: 4

Context: ...ef test_rename_kwarg(self):         with warnings.catch_warnings():             warnings.simplefilter("ignore")   ...

[View in documentation](test_deprecation.py_docs.md)

### `compiled_function`

Occurrences: 4

Context: ...tor * torch.ones(1, device=torch_device)          compiled_function = torch.compile(dummy_function, fullgraph=True)  ...

[View in documentation](test_deprecation.py_docs.md)

### `deprecate_kwarg`

Occurrences: 14

Context: ...device from transformers.utils.deprecation import deprecate_kwarg   if is_torch_available():     import torch   INF...

[View in documentation](test_deprecation.py_docs.md)

### `deprecated_factor`

Occurrences: 3

Context: ...est_compile_safe(self):         @deprecate_kwarg("deprecated_factor", new_name="new_factor", version=INFINITE_VERSION...

[View in documentation](test_deprecation.py_docs.md)

### `deprecated_name`

Occurrences: 31

Context: ...lefilter("ignore")              @deprecate_kwarg("deprecated_name", new_name="new_name", version=INFINITE_VERSION) ...

[View in documentation](test_deprecation.py_docs.md)

### `deprecated_value`

Occurrences: 4

Context: ...          value = dummy_function(deprecated_name="deprecated_value")         self.assertEqual(value, "deprecated_val...

[View in documentation](test_deprecation.py_docs.md)

### `dummy_function`

Occurrences: 29

Context: ..._name", version=INFINITE_VERSION)             def dummy_function(new_name=None, other_name=None):                 ...

[View in documentation](test_deprecation.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ameterized  from transformers import __version__, is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_deprecation.py_docs.md)

### `new_factor`

Occurrences: 5

Context: ...  @deprecate_kwarg("deprecated_factor", new_name="new_factor", version=INFINITE_VERSION)         def dummy_fun...

[View in documentation](test_deprecation.py_docs.md)

### `new_name`

Occurrences: 28

Context: ...              @deprecate_kwarg("deprecated_name", new_name="new_name", version=INFINITE_VERSION)            ...

[View in documentation](test_deprecation.py_docs.md)

### `new_value`

Occurrences: 7

Context: ...    value, other_value = dummy_function(new_name="new_value")             self.assertEqual(value, "new_value"...

[View in documentation](test_deprecation.py_docs.md)

### `old_value`

Occurrences: 11

Context: ...ue, other_value = dummy_function(deprecated_name="old_value")             self.assertEqual(value, "old_value"...

[View in documentation](test_deprecation.py_docs.md)

### `other_name`

Occurrences: 12

Context: ...ON)             def dummy_function(new_name=None, other_name=None):                 return new_name, other_nam...

[View in documentation](test_deprecation.py_docs.md)

### `other_value`

Occurrences: 20

Context: ...st keyword argument is renamed             value, other_value = dummy_function(deprecated_name="old_value")    ...

[View in documentation](test_deprecation.py_docs.md)

### `parameterized`

Occurrences: 3

Context: ...port unittest import warnings  import pytest from parameterized import parameterized  from transformers import __...

[View in documentation](test_deprecation.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...License.  import unittest import warnings  import pytest from parameterized import parameterized  from tra...

[View in documentation](test_deprecation.py_docs.md)

### `raise_if_both_names`

Occurrences: 2

Context: ... deprecated name and new name are both passed and raise_if_both_names is set -> raise error         @deprecate_kwarg("d...

[View in documentation](test_deprecation.py_docs.md)

### `raise_if_greater_or_equal_version`

Occurrences: 2

Context: ...ate_kwarg("deprecated_name", version=__version__, raise_if_greater_or_equal_version=True)         def dummy_function(deprecated_name=...

[View in documentation](test_deprecation.py_docs.md)

### `raised_warnings`

Occurrences: 5

Context: ...     with warnings.catch_warnings(record=True) as raised_warnings:             warnings.simplefilter("always")     ...

[View in documentation](test_deprecation.py_docs.md)

### `require_torch_accelerator`

Occurrences: 2

Context: ..._available from transformers.testing_utils import require_torch_accelerator, torch_device from transformers.utils.deprecation...

[View in documentation](test_deprecation.py_docs.md)

### `test_additional_message`

Occurrences: 1

Context: ...my_function(deprecated_name="old_value")      def test_additional_message(self):         # Test additional message is added...

[View in documentation](test_deprecation.py_docs.md)

### `test_compile_safe`

Occurrences: 1

Context: ...mpile_test     @require_torch_accelerator     def test_compile_safe(self):         @deprecate_kwarg("deprecated_facto...

[View in documentation](test_deprecation.py_docs.md)

### `test_raises`

Occurrences: 1

Context: ...f.assertEqual(value, "deprecated_value")      def test_raises(self):         # Test if deprecated name and new ...

[View in documentation](test_deprecation.py_docs.md)

### `test_rename_kwarg`

Occurrences: 1

Context: ...cationDecoratorTester(unittest.TestCase):     def test_rename_kwarg(self):         with warnings.catch_warnings():   ...

[View in documentation](test_deprecation.py_docs.md)

### `test_rename_multiple_kwargs`

Occurrences: 1

Context: ...          self.assertIsNone(other_value)      def test_rename_multiple_kwargs(self):         with warnings.catch_warnings():   ...

[View in documentation](test_deprecation.py_docs.md)

### `test_warning_for_both_names`

Occurrences: 1

Context: ...["0.0.0", __version__, INFINITE_VERSION])     def test_warning_for_both_names(self, version):         # We should raise warning...

[View in documentation](test_deprecation.py_docs.md)

### `test_warnings`

Occurrences: 1

Context: ....assertEqual(other_value, "other_value")      def test_warnings(self):         # Test warning is raised for futur...

[View in documentation](test_deprecation.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...__version__, is_torch_available from transformers.testing_utils import require_torch_accelerator, torch_device fr...

[View in documentation](test_deprecation.py_docs.md)

### `torch`

Occurrences: 3

Context: ...ecate_kwarg   if is_torch_available():     import torch   INFINITE_VERSION = "9999.0.0"   class Deprecati...

[View in documentation](test_deprecation.py_docs.md)

### `torch_compile_test`

Occurrences: 1

Context: ...ssertEqual(result, "new_value")      @pytest.mark.torch_compile_test     @require_torch_accelerator     def test_compi...

[View in documentation](test_deprecation.py_docs.md)

### `torch_device`

Occurrences: 2

Context: ...s.testing_utils import require_torch_accelerator, torch_device from transformers.utils.deprecation import deprec...

[View in documentation](test_deprecation.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...est from parameterized import parameterized  from transformers import __version__, is_torch_available from trans...

[View in documentation](test_deprecation.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rmers import __version__, is_torch_available from transformers.testing_utils import require_torch_accelerator, torch_device fr...

[View in documentation](test_deprecation.py_docs.md)

### `transformers.utils.deprecation`

Occurrences: 1

Context: ...port require_torch_accelerator, torch_device from transformers.utils.deprecation import deprecate_kwarg   if is_torch_available():...

[View in documentation](test_deprecation.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest import warnings  import pytest from parameterized...

[View in documentation](test_deprecation.py_docs.md)

### `warn_if_greater_or_equal_version`

Occurrences: 2

Context: ...   # Test warning is raised for future version if warn_if_greater_or_equal_version is set         @deprecate_kwarg("deprecated_name"...

[View in documentation](test_deprecation.py_docs.md)

### `warnings`

Occurrences: 9

Context: ...ations under the License.  import unittest import warnings  import pytest from parameterized import paramete...

[View in documentation](test_deprecation.py_docs.md)

