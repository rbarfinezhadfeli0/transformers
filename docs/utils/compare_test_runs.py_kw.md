# Keywords: compare_test_runs.py

**File**: `utils/compare_test_runs.py`
**Keywords extracted**: 14

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](compare_test_runs.py_docs.md)

### `albert_test_reports`

Occurrences: 2

Context: ...  "albert": "prev/multi-gpu_run_models_gpu_models/albert_test_reports/summary_short.txt", #     "bloom": "prev/multi-gp...

[View in documentation](compare_test_runs.py_docs.md)

### `all_job_names`

Occurrences: 2

Context: ...t   def compare_job_sets(job_set1, job_set2):     all_job_names = sorted(set(job_set1) | set(job_set2))     repor...

[View in documentation](compare_test_runs.py_docs.md)

### `bloom_test_reports`

Occurrences: 2

Context: ...   "bloom": "prev/multi-gpu_run_models_gpu_models/bloom_test_reports/summary_short.txt", # }  # job_set_2 = { #     "a...

[View in documentation](compare_test_runs.py_docs.md)

### `compare_job_sets`

Occurrences: 2

Context: ...est_set.add(normalized)     return test_set   def compare_job_sets(job_set1, job_set2):     all_job_names = sorted(s...

[View in documentation](compare_test_runs.py_docs.md)

### `file_path`

Occurrences: 2

Context: ...strip()      return line   def parse_summary_file(file_path):     test_set = set()     with open(file_path, "...

[View in documentation](compare_test_runs.py_docs.md)

### `gpu_run_models_gpu_models`

Occurrences: 4

Context: ...sage: # job_set_1 = { #     "albert": "prev/multi-gpu_run_models_gpu_models/albert_test_reports/summary_short.txt", #     "bl...

[View in documentation](compare_test_runs.py_docs.md)

### `in_summary`

Occurrences: 4

Context: ...n(file_path, "r", encoding="utf-8") as f:         in_summary = False         for line in f:             if lin...

[View in documentation](compare_test_runs.py_docs.md)

### `job_name`

Occurrences: 4

Context: ...) | set(job_set2))     report_lines = []      for job_name in all_job_names:         file1 = job_set1.get(jo...

[View in documentation](compare_test_runs.py_docs.md)

### `normalize_test_line`

Occurrences: 2

Context: ...# limitations under the License.  import re   def normalize_test_line(line):     line = line.strip()      # Normalize S...

[View in documentation](compare_test_runs.py_docs.md)

### `parse_summary_file`

Occurrences: 3

Context: ...\s+-\s+", line)[0].strip()      return line   def parse_summary_file(file_path):     test_set = set()     with open(fi...

[View in documentation](compare_test_runs.py_docs.md)

### `report_lines`

Occurrences: 9

Context: ...names = sorted(set(job_set1) | set(job_set2))     report_lines = []      for job_name in all_job_names:         ...

[View in documentation](compare_test_runs.py_docs.md)

### `summary_short`

Occurrences: 4

Context: ...lti-gpu_run_models_gpu_models/albert_test_reports/summary_short.txt", #     "bloom": "prev/multi-gpu_run_models_g...

[View in documentation](compare_test_runs.py_docs.md)

### `test_set`

Occurrences: 3

Context: ...urn line   def parse_summary_file(file_path):     test_set = set()     with open(file_path, "r", encoding="u...

[View in documentation](compare_test_runs.py_docs.md)

