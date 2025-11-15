# Keywords: test_dynamic_module_utils.py

**File**: `tests/utils/test_dynamic_module_utils.py`
**Keywords extracted**: 13

---

## Keyword Index

### `AttributeError`

Occurrences: 1

Context: ...port os  try:     import bar except (ImportError, AttributeError):     raise ValueError() """  EXCEPT_AS_IMPORT = ...

[View in documentation](test_dynamic_module_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_dynamic_module_utils.py_docs.md)

### `ImportError`

Occurrences: 6

Context: ...MPORT = """ import os  try:     import bar except ImportError:     raise ValueError() """  TRY_IMPORT_IN_FUNCTI...

[View in documentation](test_dynamic_module_utils.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...try:     import bar except ImportError:     raise ValueError() """  TRY_IMPORT_IN_FUNCTION = """ import os  de...

[View in documentation](test_dynamic_module_utils.py_docs.md)

### `dynamic_module_utils`

Occurrences: 1

Context: ...nse.  import os  import pytest  from transformers.dynamic_module_utils import get_imports   TOP_LEVEL_IMPORT = """ impor...

[View in documentation](test_dynamic_module_utils.py_docs.md)

### `get_imports`

Occurrences: 2

Context: ...st  from transformers.dynamic_module_utils import get_imports   TOP_LEVEL_IMPORT = """ import os """  IMPORT_IN...

[View in documentation](test_dynamic_module_utils.py_docs.md)

### `parsed_imports`

Occurrences: 2

Context: ... as _tmp_file:         _tmp_file.write(case)      parsed_imports = get_imports(tmp_file_path)     assert parsed_im...

[View in documentation](test_dynamic_module_utils.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...limitations under the License.  import os  import pytest  from transformers.dynamic_module_utils import ge...

[View in documentation](test_dynamic_module_utils.py_docs.md)

### `test_file`

Occurrences: 1

Context: ...ase):     tmp_file_path = os.path.join(tmp_path, "test_file.py")     with open(tmp_file_path, "w") as _tmp_fi...

[View in documentation](test_dynamic_module_utils.py_docs.md)

### `test_import_parsing`

Occurrences: 1

Context: ..., ]   @pytest.mark.parametrize("case", CASES) def test_import_parsing(tmp_path, case):     tmp_file_path = os.path.join...

[View in documentation](test_dynamic_module_utils.py_docs.md)

### `tmp_file_path`

Occurrences: 3

Context: ...SES) def test_import_parsing(tmp_path, case):     tmp_file_path = os.path.join(tmp_path, "test_file.py")     with...

[View in documentation](test_dynamic_module_utils.py_docs.md)

### `tmp_path`

Occurrences: 2

Context: ...arametrize("case", CASES) def test_import_parsing(tmp_path, case):     tmp_file_path = os.path.join(tmp_path...

[View in documentation](test_dynamic_module_utils.py_docs.md)

### `transformers.dynamic_module_utils`

Occurrences: 1

Context: ...nder the License.  import os  import pytest  from transformers.dynamic_module_utils import get_imports   TOP_LEVEL_IMPORT = """ impor...

[View in documentation](test_dynamic_module_utils.py_docs.md)

