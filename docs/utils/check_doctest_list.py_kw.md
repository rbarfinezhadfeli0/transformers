# Keywords: check_doctest_list.py

**File**: `utils/check_doctest_list.py`
**Keywords extracted**: 16

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--fix_and_overwrite", ...

[View in documentation](check_doctest_list.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](check_doctest_list.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... {f}" for f in non_existent_paths])         raise ValueError(f"`{doctest_file}` contains non-existent paths:\n...

[View in documentation](check_doctest_list.py_docs.md)

### `add_argument`

Occurrences: 1

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--fix_and_overwrite", action="store_true", help=...

[View in documentation](check_doctest_list.py_docs.md)

### `all_paths`

Occurrences: 4

Context: ...ot clean.     """     non_existent_paths = []     all_paths = []     with open(doctest_file, "r", encoding="u...

[View in documentation](check_doctest_list.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ctest_list.py --fix_and_overwrite ``` """  import argparse import os   # All paths are set with the intent y...

[View in documentation](check_doctest_list.py_docs.md)

### `check_doctest_list`

Occurrences: 3

Context: ...n `make repo-consistency`):  ```bash python utils/check_doctest_list.py ```  Auto-sort the doctest list if it is not p...

[View in documentation](check_doctest_list.py_docs.md)

### `clean_doctest_list`

Occurrences: 2

Context: ...ested.txt", "slow_documentation_tests.txt"]   def clean_doctest_list(doctest_file: str, overwrite: bool = False):     ...

[View in documentation](check_doctest_list.py_docs.md)

### `doctest_file`

Occurrences: 10

Context: ...ocumentation_tests.txt"]   def clean_doctest_list(doctest_file: str, overwrite: bool = False):     """     Clean...

[View in documentation](check_doctest_list.py_docs.md)

### `fix_and_overwrite`

Occurrences: 3

Context: ...`):  ```bash python utils/check_doctest_list.py --fix_and_overwrite ``` """  import argparse import os   # All paths ...

[View in documentation](check_doctest_list.py_docs.md)

### `non_existent_paths`

Occurrences: 6

Context: ...ill error when the file is not clean.     """     non_existent_paths = []     all_paths = []     with open(doctest_fil...

[View in documentation](check_doctest_list.py_docs.md)

### `not_doctested`

Occurrences: 1

Context: ...st_list.py REPO_PATH = "." DOCTEST_FILE_PATHS = ["not_doctested.txt", "slow_documentation_tests.txt"]   def clean...

[View in documentation](check_doctest_list.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ether to fix inconsistencies.")     args = parser.parse_args()      for doctest_file in DOCTEST_FILE_PATHS:   ...

[View in documentation](check_doctest_list.py_docs.md)

### `slow_documentation_tests`

Occurrences: 1

Context: ...= "." DOCTEST_FILE_PATHS = ["not_doctested.txt", "slow_documentation_tests.txt"]   def clean_doctest_list(doctest_file: str,...

[View in documentation](check_doctest_list.py_docs.md)

### `sorted_paths`

Occurrences: 3

Context: ... non-existent paths:\n{non_existent_paths}")      sorted_paths = sorted(all_paths)     if all_paths != sorted_pa...

[View in documentation](check_doctest_list.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...arser.add_argument("--fix_and_overwrite", action="store_true", help="Whether to fix inconsistencies.")     arg...

[View in documentation](check_doctest_list.py_docs.md)

