# Keywords: sort_auto_mappings.py

**File**: `utils/sort_auto_mappings.py`
**Keywords extracted**: 15

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--check_only", action=...

[View in documentation](sort_auto_mappings.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](sort_auto_mappings.py_docs.md)

### `OrderedDict`

Occurrences: 3

Context: ...g introductions: #    SUPER_MODEL_MAPPING_NAMES = OrderedDict or SUPER_MODEL_MAPPING = OrderedDict _re_intro_ma...

[View in documentation](sort_auto_mappings.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...or f, d in zip(fnames, diffs) if d]         raise ValueError(             f"The following files have auto mapp...

[View in documentation](sort_auto_mappings.py_docs.md)

### `add_argument`

Occurrences: 1

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--check_only", action="store_true", help="Whethe...

[View in documentation](sort_auto_mappings.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ort_auto_mappings.py --check_only ``` """  import argparse import os import re   # Path are set with the int...

[View in documentation](sort_auto_mappings.py_docs.md)

### `check_only`

Occurrences: 3

Context: ...do:  ```bash python utils/sort_auto_mappings.py --check_only ``` """  import argparse import os import re   # ...

[View in documentation](sort_auto_mappings.py_docs.md)

### `line_idx`

Occurrences: 17

Context: ...ines = content.split("\n")     new_lines = []     line_idx = 0     while line_idx < len(lines):         if _...

[View in documentation](sort_auto_mappings.py_docs.md)

### `new_lines`

Occurrences: 6

Context: ...t = f.read()      lines = content.split("\n")     new_lines = []     line_idx = 0     while line_idx < len(li...

[View in documentation](sort_auto_mappings.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...r to only check or fix style.")     args = parser.parse_args()      sort_all_auto_mappings(not args.check_only...

[View in documentation](sort_auto_mappings.py_docs.md)

### `sort_all_auto_mappings`

Occurrences: 2

Context: ...     return "\n".join(new_lines) != content   def sort_all_auto_mappings(overwrite: bool = False):     """     Sort all au...

[View in documentation](sort_auto_mappings.py_docs.md)

### `sort_auto_mapping`

Occurrences: 2

Context: ...tifier = re.compile(r'\s*\(\s*"(\S[^"]+)"')   def sort_auto_mapping(fname: str, overwrite: bool = False) -> bool | No...

[View in documentation](sort_auto_mappings.py_docs.md)

### `sort_auto_mappings`

Occurrences: 2

Context: ... the root of the repo with:  ```bash python utils/sort_auto_mappings.py ```  to auto-fix all the auto mappings (used i...

[View in documentation](sort_auto_mappings.py_docs.md)

### `start_idx`

Occurrences: 2

Context: ...nes[line_idx].strip() == "(":                     start_idx = line_idx                     while not lines[li...

[View in documentation](sort_auto_mappings.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...)     parser.add_argument("--check_only", action="store_true", help="Whether to only check or fix style.")    ...

[View in documentation](sort_auto_mappings.py_docs.md)

