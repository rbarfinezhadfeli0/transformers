# Keywords: test_check_docstrings.py

**File**: `tests/repo_utils/test_check_docstrings.py`
**Keywords extracted**: 17

---

## Keyword Index

### `CheckDostringsTested`

Occurrences: 1

Context: ..._default_in_arg_description  # noqa: E402   class CheckDostringsTested(unittest.TestCase):     def test_replace_default_...

[View in documentation](test_check_docstrings.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_check_docstrings.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ... noqa: E402   class CheckDostringsTested(unittest.TestCase):     def test_replace_default_in_arg_description...

[View in documentation](test_check_docstrings.py_docs.md)

### `_fake_function`

Occurrences: 2

Context: ...e function to have arguments to test.         def _fake_function(a, b: int, c=1, d: float = 2.0, e: str = "blob"):...

[View in documentation](test_check_docstrings.py_docs.md)

### `check_docstrings`

Occurrences: 1

Context: ...ppend(os.path.join(git_repo_path, "utils"))  from check_docstrings import get_default_description, replace_default_i...

[View in documentation](test_check_docstrings.py_docs.md)

### `desc_with_default`

Occurrences: 13

Context: ...       # Standard docstring with default.         desc_with_default = "`float`, *optional*, defaults to 2.0"         ...

[View in documentation](test_check_docstrings.py_docs.md)

### `desc_with_default_typo`

Occurrences: 3

Context: ...ault but optional is not using the stars.         desc_with_default_typo = "`float`, `optional`, defaults to 2.0"         ...

[View in documentation](test_check_docstrings.py_docs.md)

### `desc_with_no_optional`

Occurrences: 5

Context: ...th_optional, inspect._empty), "`float`")          desc_with_no_optional = "`float`"         self.assertEqual(            ...

[View in documentation](test_check_docstrings.py_docs.md)

### `desc_with_optional`

Occurrences: 5

Context: ...ptional*, defaults to `1/255`"         )          desc_with_optional = "`float`, *optional*"         self.assertEqual(...

[View in documentation](test_check_docstrings.py_docs.md)

### `fill_type`

Occurrences: 2

Context: ...assert get_default_description(params["a"]) == "`<fill_type>`"         assert get_default_description(params[...

[View in documentation](test_check_docstrings.py_docs.md)

### `get_default_description`

Occurrences: 6

Context: ...epo_path, "utils"))  from check_docstrings import get_default_description, replace_default_in_arg_description  # noqa: E402...

[View in documentation](test_check_docstrings.py_docs.md)

### `git_repo_path`

Occurrences: 2

Context: ...rt inspect import os import sys import unittest   git_repo_path = os.path.abspath(os.path.dirname(os.path.dirname...

[View in documentation](test_check_docstrings.py_docs.md)

### `inspect`

Occurrences: 5

Context: ...ions and # limitations under the License.  import inspect import os import sys import unittest   git_repo_p...

[View in documentation](test_check_docstrings.py_docs.md)

### `replace_default_in_arg_description`

Occurrences: 19

Context: ... check_docstrings import get_default_description, replace_default_in_arg_description  # noqa: E402   class CheckDostringsTested(unitte...

[View in documentation](test_check_docstrings.py_docs.md)

### `test_get_default_description`

Occurrences: 1

Context: ...no_optional, inspect._empty), "`float`")      def test_get_default_description(self):         # Fake function to have arguments ...

[View in documentation](test_check_docstrings.py_docs.md)

### `test_replace_default_in_arg_description`

Occurrences: 1

Context: ... CheckDostringsTested(unittest.TestCase):     def test_replace_default_in_arg_description(self):         # Standard docstring with default....

[View in documentation](test_check_docstrings.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ense.  import inspect import os import sys import unittest   git_repo_path = os.path.abspath(os.path.dirname...

[View in documentation](test_check_docstrings.py_docs.md)

