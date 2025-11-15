# Keywords: conftest.py

**File**: `tests/cli/conftest.py`
**Keywords extracted**: 7

---

## Keyword Index

### `CliRunner`

Occurrences: 2

Context: ... License. import pytest from typer.testing import CliRunner  import transformers.cli.transformers   @pytest.f...

[View in documentation](conftest.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](conftest.py_docs.md)

### `_cli_invoke`

Occurrences: 2

Context: ...transformers   @pytest.fixture def cli():     def _cli_invoke(*args):         runner = CliRunner()         retu...

[View in documentation](conftest.py_docs.md)

### `catch_exceptions`

Occurrences: 1

Context: ...ke(transformers.cli.transformers.app, list(args), catch_exceptions=False)      return _cli_invoke ...

[View in documentation](conftest.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...sions and # limitations under the License. import pytest from typer.testing import CliRunner  import trans...

[View in documentation](conftest.py_docs.md)

### `transformers.cli.transformers`

Occurrences: 2

Context: ...ytest from typer.testing import CliRunner  import transformers.cli.transformers   @pytest.fixture def cli():     def _cli_invoke(...

[View in documentation](conftest.py_docs.md)

### `typer.testing`

Occurrences: 1

Context: ...limitations under the License. import pytest from typer.testing import CliRunner  import transformers.cli.transfo...

[View in documentation](conftest.py_docs.md)

