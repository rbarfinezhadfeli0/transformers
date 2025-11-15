# Keywords: conftest.py

**File**: `examples/pytorch/conftest.py`
**Keywords extracted**: 13

---

## Keyword Index

### `FutureWarning`

Occurrences: 2

Context: ...")) sys.path.insert(1, git_repo_path)   # silence FutureWarning warnings in tests since often we can't act on the...

[View in documentation](conftest.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](conftest.py_docs.md)

### `abspath`

Occurrences: 2

Context: ...n  import sys import warnings from os.path import abspath, dirname, join   # allow having multiple reposito...

[View in documentation](conftest.py_docs.md)

### `git_repo_path`

Occurrences: 2

Context: ...en switching between checkouts and running tests. git_repo_path = abspath(join(dirname(dirname(dirname(__file__))...

[View in documentation](conftest.py_docs.md)

### `make_reports`

Occurrences: 3

Context: ...ng_utils import pytest_terminal_summary_main      make_reports = terminalreporter.config.getoption("--make-repor...

[View in documentation](conftest.py_docs.md)

### `os.path`

Occurrences: 1

Context: ...ny tests are run  import sys import warnings from os.path import abspath, dirname, join   # allow having mu...

[View in documentation](conftest.py_docs.md)

### `pytest_addoption`

Occurrences: 1

Context: ...er(action="ignore", category=FutureWarning)   def pytest_addoption(parser):     from transformers.testing_utils impo...

[View in documentation](conftest.py_docs.md)

### `pytest_addoption_shared`

Occurrences: 2

Context: ...rser):     from transformers.testing_utils import pytest_addoption_shared      pytest_addoption_shared(parser)   def pytest...

[View in documentation](conftest.py_docs.md)

### `pytest_terminal_summary`

Occurrences: 1

Context: ...shared      pytest_addoption_shared(parser)   def pytest_terminal_summary(terminalreporter):     from transformers.testing_...

[View in documentation](conftest.py_docs.md)

### `pytest_terminal_summary_main`

Occurrences: 2

Context: ...rter):     from transformers.testing_utils import pytest_terminal_summary_main      make_reports = terminalreporter.config.getop...

[View in documentation](conftest.py_docs.md)

### `testing_utils`

Occurrences: 2

Context: ...f pytest_addoption(parser):     from transformers.testing_utils import pytest_addoption_shared      pytest_addopt...

[View in documentation](conftest.py_docs.md)

### `transformers.testing_utils`

Occurrences: 2

Context: ...Warning)   def pytest_addoption(parser):     from transformers.testing_utils import pytest_addoption_shared      pytest_addopt...

[View in documentation](conftest.py_docs.md)

### `warnings`

Occurrences: 4

Context: ...ytest before any tests are run  import sys import warnings from os.path import abspath, dirname, join   # al...

[View in documentation](conftest.py_docs.md)

