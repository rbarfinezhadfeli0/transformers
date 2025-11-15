# Keywords: parse_test_outputs.py

**File**: `.circleci/parse_test_outputs.py`
**Keywords extracted**: 18

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...       exit(1)  def main():     parser = argparse.ArgumentParser()     parser.add_argument("--file", help="file to...

[View in documentation](parse_test_outputs.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--file", help="file to parse")     parser.add_ar...

[View in documentation](parse_test_outputs.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...import argparse import re   def parse_pytest_output(file_path):  ...

[View in documentation](parse_test_outputs.py_docs.md)

### `error_count`

Occurrences: 4

Context: ...h):     print(file_path)     error_tests = {}     error_count = 0     with open(file_path, 'r') as file:       ...

[View in documentation](parse_test_outputs.py_docs.md)

### `error_tests`

Occurrences: 4

Context: ...rrors_output(file_path):     print(file_path)     error_tests = {}     error_count = 0     with open(file_path,...

[View in documentation](parse_test_outputs.py_docs.md)

### `failed_count`

Occurrences: 4

Context: ...lure_output(file_path):     failed_tests = {}     failed_count = 0     with open(file_path, 'r') as file:       ...

[View in documentation](parse_test_outputs.py_docs.md)

### `failed_tests`

Occurrences: 4

Context: ...  def parse_pytest_failure_output(file_path):     failed_tests = {}     failed_count = 0     with open(file_path...

[View in documentation](parse_test_outputs.py_docs.md)

### `file_path`

Occurrences: 7

Context: ...port argparse import re   def parse_pytest_output(file_path):     skipped_tests = {}     skipped_count = 0   ...

[View in documentation](parse_test_outputs.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...rue", help="show failed tests")     args = parser.parse_args()      if args.skip:         parse_pytest_output(...

[View in documentation](parse_test_outputs.py_docs.md)

### `parse_pytest_errors_output`

Occurrences: 2

Context: ...ount)     if failed_count>0:         exit(1)  def parse_pytest_errors_output(file_path):     print(file_path)     error_tests ...

[View in documentation](parse_test_outputs.py_docs.md)

### `parse_pytest_failure_output`

Occurrences: 2

Context: ...t("Number of skipped tests:", skipped_count)  def parse_pytest_failure_output(file_path):     failed_tests = {}     failed_coun...

[View in documentation](parse_test_outputs.py_docs.md)

### `parse_pytest_output`

Occurrences: 2

Context: ...import argparse import re   def parse_pytest_output(file_path):     skipped_tests = {}     skipped_co...

[View in documentation](parse_test_outputs.py_docs.md)

### `skipped_count`

Occurrences: 3

Context: ...est_output(file_path):     skipped_tests = {}     skipped_count = 0     with open(file_path, 'r') as file:       ...

[View in documentation](parse_test_outputs.py_docs.md)

### `skipped_tests`

Occurrences: 4

Context: ...port re   def parse_pytest_output(file_path):     skipped_tests = {}     skipped_count = 0     with open(file_pat...

[View in documentation](parse_test_outputs.py_docs.md)

### `store_true`

Occurrences: 3

Context: ...parse")     parser.add_argument("--skip", action="store_true", help="show skipped reasons")     parser.add_arg...

[View in documentation](parse_test_outputs.py_docs.md)

### `test_error`

Occurrences: 2

Context: ...              error_count += 1                 _, test_error, reason = match.groups()                 error_te...

[View in documentation](parse_test_outputs.py_docs.md)

### `test_file`

Occurrences: 2

Context: ...               skipped_count += 1                 test_file, test_line, reason = match.groups()              ...

[View in documentation](parse_test_outputs.py_docs.md)

### `test_line`

Occurrences: 2

Context: ...    skipped_count += 1                 test_file, test_line, reason = match.groups()                 skipped_...

[View in documentation](parse_test_outputs.py_docs.md)

