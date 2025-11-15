# Keywords: test_system.py

**File**: `tests/cli/test_system.py`
**Keywords extracted**: 6

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025-present, the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_system.py_docs.md)

### `__version__`

Occurrences: 2

Context: ...ions under the License.  from transformers import __version__   def test_cli_env(cli):     output = cli("env") ...

[View in documentation](test_system.py_docs.md)

### `exit_code`

Occurrences: 2

Context: ...v(cli):     output = cli("env")     assert output.exit_code == 0     assert "Python version" in output.output...

[View in documentation](test_system.py_docs.md)

### `test_cli_env`

Occurrences: 1

Context: ...ense.  from transformers import __version__   def test_cli_env(cli):     output = cli("env")     assert output.e...

[View in documentation](test_system.py_docs.md)

### `test_cli_version`

Occurrences: 1

Context: ...arallel set-up in script?" in output.output   def test_cli_version(cli):     output = cli("version")     assert outp...

[View in documentation](test_system.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...ssions and # limitations under the License.  from transformers import __version__   def test_cli_env(cli):     o...

[View in documentation](test_system.py_docs.md)

