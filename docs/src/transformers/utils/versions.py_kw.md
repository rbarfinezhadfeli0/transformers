# Keywords: versions.py

**File**: `src/transformers/utils/versions.py`
**Keywords extracted**: 18

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](versions.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...got_ver), version.parse(want_ver)):         raise ImportError(             f"{requirement} is required for a no...

[View in documentation](versions.py_docs.md)

### `PackageNotFoundError`

Occurrences: 2

Context: ...tadata.version(pkg)     except importlib.metadata.PackageNotFoundError:         raise importlib.metadata.PackageNotFound...

[View in documentation](versions.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...ot_ver is None or want_ver is None:         raise ValueError(             f"Unable to compare versions for {re...

[View in documentation](versions.py_docs.md)

### `_compare_versions`

Occurrences: 3

Context: ... ">=": operator.ge,     ">": operator.gt, }   def _compare_versions(op, got_ver, want_ver, requirement, pkg, hint):  ...

[View in documentation](versions.py_docs.md)

### `got_ver`

Occurrences: 9

Context: ...  ">": operator.gt, }   def _compare_versions(op, got_ver, want_ver, requirement, pkg, hint):     if got_ve...

[View in documentation](versions.py_docs.md)

### `importlib.metadata`

Occurrences: 5

Context: ...ies for working with package versions """  import importlib.metadata import operator import re import sys  from packag...

[View in documentation](versions.py_docs.md)

### `operator`

Occurrences: 7

Context: ...ge versions """  import importlib.metadata import operator import re import sys  from packaging import versi...

[View in documentation](versions.py_docs.md)

### `package_a`

Occurrences: 2

Context: ...ent needs to be in the pip package format, .e.g., package_a==1.23, or package_b>=1.23, but"                 f...

[View in documentation](versions.py_docs.md)

### `package_b`

Occurrences: 2

Context: ...he pip package format, .e.g., package_a==1.23, or package_b>=1.23, but"                 f" got {requirement}"...

[View in documentation](versions.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...tadata import operator import re import sys  from packaging import version   ops = {     "<": operator.lt,   ...

[View in documentation](versions.py_docs.md)

### `require_version`

Occurrences: 5

Context: ...ut found {pkg}=={got_ver}.{hint}"         )   def require_version(requirement: str, hint: str | None = None) -> Non...

[View in documentation](versions.py_docs.md)

### `require_version_core`

Occurrences: 1

Context: ... got_ver, want_ver, requirement, pkg, hint)   def require_version_core(requirement):     """require_version wrapper whic...

[View in documentation](versions.py_docs.md)

### `version`

Occurrences: 8

Context: ...rator import re import sys  from packaging import version   ops = {     "<": operator.lt,     "<=": operato...

[View in documentation](versions.py_docs.md)

### `version_info`

Occurrences: 1

Context: ...:         got_ver = ".".join([str(x) for x in sys.version_info[:3]])         for op, want_ver in wanted.items():...

[View in documentation](versions.py_docs.md)

### `want_full`

Occurrences: 2

Context: ... f" got {requirement}"             )         pkg, want_full = match[0]         want_range = want_full.split("...

[View in documentation](versions.py_docs.md)

### `want_range`

Occurrences: 2

Context: ...      )         pkg, want_full = match[0]         want_range = want_full.split(",")  # there could be multiple...

[View in documentation](versions.py_docs.md)

### `want_ver`

Occurrences: 12

Context: ...erator.gt, }   def _compare_versions(op, got_ver, want_ver, requirement, pkg, hint):     if got_ver is None ...

[View in documentation](versions.py_docs.md)

