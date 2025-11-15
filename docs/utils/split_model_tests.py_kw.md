# Keywords: split_model_tests.py

**File**: `utils/split_model_tests.py`
**Keywords extracted**: 15

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--subdirs",  ...

[View in documentation](split_model_tests.py_docs.md)

### `GitHub`

Occurrences: 1

Context: ... into `NUM_SLICES` splits. The main use case is a GitHub Actions workflow file calling this script to get ...

[View in documentation](split_model_tests.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](split_model_tests.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--subdirs",         type=str,         d...

[View in documentation](split_model_tests.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...it_model_tests.py --num_splits 64 ``` """  import argparse import ast import os   if __name__ == "__main__":...

[View in documentation](split_model_tests.py_docs.md)

### `literal_eval`

Occurrences: 1

Context: ... if args.subdirs != "":         model_tests = ast.literal_eval(args.subdirs)         # We handle both cases with...

[View in documentation](split_model_tests.py_docs.md)

### `model_splits`

Occurrences: 3

Context: ...obs_per_splits = num_jobs // args.num_splits      model_splits = []     end = 0     for idx in range(args.num_sp...

[View in documentation](split_model_tests.py_docs.md)

### `model_tests`

Occurrences: 4

Context: ... parser.parse_args()      tests = os.getcwd()     model_tests = os.listdir(os.path.join(tests, "models"))     d...

[View in documentation](split_model_tests.py_docs.md)

### `num_jobs`

Occurrences: 3

Context: ....append(f"models/{x}")         d = sorted(d)      num_jobs = len(d)     num_jobs_per_splits = num_jobs // ar...

[View in documentation](split_model_tests.py_docs.md)

### `num_jobs_per_splits`

Occurrences: 2

Context: ...         d = sorted(d)      num_jobs = len(d)     num_jobs_per_splits = num_jobs // args.num_splits      model_splits =...

[View in documentation](split_model_tests.py_docs.md)

### `num_splits`

Occurrences: 5

Context: ...h cd tests python ../utils/split_model_tests.py --num_splits 64 ``` """  import argparse import ast import os ...

[View in documentation](split_model_tests.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... folders will be split.",     )     args = parser.parse_args()      tests = os.getcwd()     model_tests = os.l...

[View in documentation](split_model_tests.py_docs.md)

### `pr_slow_ci_models`

Occurrences: 1

Context: ...t         # the prefix (i.e. `models`) but `utils/pr_slow_ci_models.py` (called by `self-comment-ci.yml`) returns the...

[View in documentation](split_model_tests.py_docs.md)

### `run_models_gpu`

Occurrences: 1

Context: ...um of 256 jobs in a matrix.  See the `setup` and `run_models_gpu` jobs defined in the workflow file `.github/workf...

[View in documentation](split_model_tests.py_docs.md)

### `split_model_tests`

Occurrences: 1

Context: ... root directory: ```bash cd tests python ../utils/split_model_tests.py --num_splits 64 ``` """  import argparse impor...

[View in documentation](split_model_tests.py_docs.md)

