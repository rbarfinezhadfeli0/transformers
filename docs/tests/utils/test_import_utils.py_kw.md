# Keywords: test_import_utils.py

**File**: `tests/utils/test_import_utils.py`
**Keywords extracted**: 11

---

## Keyword Index

### `clear_import_cache`

Occurrences: 4

Context: ...ocess from transformers.utils.import_utils import clear_import_cache   @run_test_using_subprocess def test_clear_impor...

[View in documentation](test_import_utils.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...run_test_using_subprocess from transformers.utils.import_utils import clear_import_cache   @run_test_using_subpr...

[View in documentation](test_import_utils.py_docs.md)

### `initial_modules`

Occurrences: 3

Context: ..._cache function."""      # Save initial state     initial_modules = {name: mod for name, mod in sys.modules.items()...

[View in documentation](test_import_utils.py_docs.md)

### `modeling_auto`

Occurrences: 4

Context: ...e exists     from transformers.models.auto import modeling_auto      assert "transformers.models.auto.modeling_au...

[View in documentation](test_import_utils.py_docs.md)

### `remaining_modules`

Occurrences: 2

Context: ...rt_cache()      # Verify modules were removed     remaining_modules = {name: mod for name, mod in sys.modules.items()...

[View in documentation](test_import_utils.py_docs.md)

### `run_test_using_subprocess`

Occurrences: 2

Context: ...mport sys  from transformers.testing_utils import run_test_using_subprocess from transformers.utils.import_utils import clear...

[View in documentation](test_import_utils.py_docs.md)

### `test_clear_import_cache`

Occurrences: 1

Context: ...ear_import_cache   @run_test_using_subprocess def test_clear_import_cache():     """Test the clear_import_cache function.""...

[View in documentation](test_import_utils.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...import sys  from transformers.testing_utils import run_test_using_subprocess from transformer...

[View in documentation](test_import_utils.py_docs.md)

### `transformers.models.auto`

Occurrences: 3

Context: ..."      # Import and verify module exists     from transformers.models.auto import modeling_auto      assert "transformers.mo...

[View in documentation](test_import_utils.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...import sys  from transformers.testing_utils import run_test_using_subprocess from transformer...

[View in documentation](test_import_utils.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ...sting_utils import run_test_using_subprocess from transformers.utils.import_utils import clear_import_cache   @run_test_using_subpr...

[View in documentation](test_import_utils.py_docs.md)

