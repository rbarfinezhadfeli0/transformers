# Keywords: pytest_helpers.py

**File**: `src/transformers/utils/pytest_helpers.py`
**Keywords extracted**: 27

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...ng_key,     }   def main():     parser = argparse.ArgumentParser(description="Summarize pytest JSON report failure...

[View in documentation](pytest_helpers.py_docs.md)

### `Counter`

Occurrences: 7

Context: ...rse import json import re from collections import Counter from pathlib import Path   def _base_test_name(no...

[View in documentation](pytest_helpers.py_docs.md)

### `FileNotFoundError`

Occurrences: 2

Context: ...report_path)     if not p.exists():         raise FileNotFoundError(f"Report file not found: {p.resolve()}")      dat...

[View in documentation](pytest_helpers.py_docs.md)

### `Path`

Occurrences: 3

Context: ...om collections import Counter from pathlib import Path   def _base_test_name(nodeid: str) -> str:     # ...

[View in documentation](pytest_helpers.py_docs.md)

### `_base_test_name`

Occurrences: 2

Context: ...ons import Counter from pathlib import Path   def _base_test_name(nodeid: str) -> str:     # Strip parameters like ...

[View in documentation](pytest_helpers.py_docs.md)

### `_class_name`

Occurrences: 2

Context: ...-1]     return re.sub(r"\[.*\]$", "", name)   def _class_name(nodeid: str) -> str | None:     parts = nodeid.sp...

[View in documentation](pytest_helpers.py_docs.md)

### `_file_path`

Occurrences: 3

Context: ...3:         return parts[-2]     return None   def _file_path(nodeid: str) -> str:     return nodeid.split("::"...

[View in documentation](pytest_helpers.py_docs.md)

### `_modeling_key`

Occurrences: 2

Context: ...r) -> str:     return nodeid.split("::")[0]   def _modeling_key(file_path: str) -> str | None:     # Extract "xxx...

[View in documentation](pytest_helpers.py_docs.md)

### `_print_counter`

Occurrences: 5

Context: ...        print(f"{k:>10}: {outcomes[k]}")      def _print_counter(title, counter: Counter, label=""):         print...

[View in documentation](pytest_helpers.py_docs.md)

### `add_argument`

Occurrences: 1

Context: ...ummarize pytest JSON report failures")     parser.add_argument(         "--report", default="report.json", help=...

[View in documentation](pytest_helpers.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...import argparse import json import re from collections import Cou...

[View in documentation](pytest_helpers.py_docs.md)

### `collections`

Occurrences: 1

Context: ...import argparse import json import re from collections import Counter from pathlib import Path   def _ba...

[View in documentation](pytest_helpers.py_docs.md)

### `failures_per_class`

Occurrences: 4

Context: ...ures per class (if any; otherwise "NO_CLASS")     failures_per_class = Counter((_class_name(t.get("nodeid", "")) or "N...

[View in documentation](pytest_helpers.py_docs.md)

### `failures_per_file`

Occurrences: 4

Context: ...", "error")]      # 1) Failures per test file     failures_per_file = Counter(_file_path(t.get("nodeid", "")) for t i...

[View in documentation](pytest_helpers.py_docs.md)

### `failures_per_modeling_key`

Occurrences: 5

Context: ...per test_modeling_xxx (derived from filename)     failures_per_modeling_key = Counter()     for t in failed:         key = _m...

[View in documentation](pytest_helpers.py_docs.md)

### `failures_per_testname`

Occurrences: 4

Context: ...me (function), aggregating parametrized cases     failures_per_testname = Counter(_base_test_name(t.get("nodeid", "")) fo...

[View in documentation](pytest_helpers.py_docs.md)

### `file_path`

Occurrences: 2

Context: ... return nodeid.split("::")[0]   def _modeling_key(file_path: str) -> str | None:     # Extract "xxx" from tes...

[View in documentation](pytest_helpers.py_docs.md)

### `filename`

Occurrences: 1

Context: ...# 4) Failures per test_modeling_xxx (derived from filename)     failures_per_modeling_key = Counter()     fo...

[View in documentation](pytest_helpers.py_docs.md)

### `json`

Occurrences: 5

Context: ...import argparse import json import re from collections import Counter from pa...

[View in documentation](pytest_helpers.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...e (default: report.json)"     )     args = parser.parse_args()      try:         summary = summarize(args.repo...

[View in documentation](pytest_helpers.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...on import re from collections import Counter from pathlib import Path   def _base_test_name(nodeid: str) ->...

[View in documentation](pytest_helpers.py_docs.md)

### `read_text`

Occurrences: 1

Context: ...t found: {p.resolve()}")      data = json.loads(p.read_text())     tests = data.get("tests", [])      # Overa...

[View in documentation](pytest_helpers.py_docs.md)

### `report_path`

Occurrences: 2

Context: ...return m.group(1)     return None   def summarize(report_path: str):     p = Path(report_path)     if not p.exi...

[View in documentation](pytest_helpers.py_docs.md)

### `summarize`

Occurrences: 2

Context: ...:         return m.group(1)     return None   def summarize(report_path: str):     p = Path(report_path)     ...

[View in documentation](pytest_helpers.py_docs.md)

### `test_modeling_`

Occurrences: 1

Context: ...xx" from test_modeling_xxx.py     m = re.search(r"test_modeling_([A-Za-z0-9_]+)\.py$", file_path)     if m:       ...

[View in documentation](pytest_helpers.py_docs.md)

### `test_modeling_xxx`

Occurrences: 3

Context: ...ath: str) -> str | None:     # Extract "xxx" from test_modeling_xxx.py     m = re.search(r"test_modeling_([A-Za-z0-9_...

[View in documentation](pytest_helpers.py_docs.md)

### `test_modeling_xxx.py`

Occurrences: 1

Context: ...ath: str) -> str | None:     # Extract "xxx" from test_modeling_xxx.py     m = re.search(r"test_modeling_([A-Za-z0-9_]+)...

[View in documentation](pytest_helpers.py_docs.md)

