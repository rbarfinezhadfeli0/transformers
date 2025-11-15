# Keywords: split_doctest_jobs.py

**File**: `utils/split_doctest_jobs.py`
**Keywords extracted**: 26

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--only_return...

[View in documentation](split_doctest_jobs.py_docs.md)

### `GitHub`

Occurrences: 2

Context: ...ive is to run doctest against them in independent GitHub Actions jobs.  Assume we are under `transformers`...

[View in documentation](split_doctest_jobs.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](split_doctest_jobs.py_docs.md)

### `Path`

Occurrences: 2

Context: ...ollections import defaultdict from pathlib import Path  from tests_fetcher import get_all_doctest_files ...

[View in documentation](split_doctest_jobs.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--only_return_keys",         action="st...

[View in documentation](split_doctest_jobs.py_docs.md)

### `all_doctest_files`

Occurrences: 2

Context: ...rue`.",     )     args = parser.parse_args()      all_doctest_files = get_all_doctest_files()      raw_test_collectio...

[View in documentation](split_doctest_jobs.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...rate more than 256 jobs using matrix) """  import argparse from collections import defaultdict from pathlib ...

[View in documentation](split_doctest_jobs.py_docs.md)

### `collections`

Occurrences: 1

Context: ... 256 jobs using matrix) """  import argparse from collections import defaultdict from pathlib import Path  from...

[View in documentation](split_doctest_jobs.py_docs.md)

### `defaultdict`

Occurrences: 2

Context: ...rix) """  import argparse from collections import defaultdict from pathlib import Path  from tests_fetcher impo...

[View in documentation](split_doctest_jobs.py_docs.md)

### `file_dir`

Occurrences: 11

Context: ...list)      for file in all_doctest_files:         file_dir = "/".join(Path(file).parents[0].parts)          ...

[View in documentation](split_doctest_jobs.py_docs.md)

### `file_directory_splits`

Occurrences: 3

Context: ...obs_per_splits = num_jobs // args.num_splits      file_directory_splits = []     end = 0     for idx in range(args.num_sp...

[View in documentation](split_doctest_jobs.py_docs.md)

### `get_all_doctest_files`

Occurrences: 3

Context: ...we will run doc testing. This uses `tests_fetcher.get_all_doctest_files` then groups the test files by their directory pa...

[View in documentation](split_doctest_jobs.py_docs.md)

### `model_doc`

Occurrences: 2

Context: ...ir directory paths.  The files in `docs/source/en/model_doc` or `docs/source/en/tasks` are **NOT** grouped to...

[View in documentation](split_doctest_jobs.py_docs.md)

### `num_jobs`

Occurrences: 3

Context: ...dir] = refined_test_collection_map[file_dir]      num_jobs = len(test_collection_map)     num_jobs_per_split...

[View in documentation](split_doctest_jobs.py_docs.md)

### `num_jobs_per_splits`

Occurrences: 2

Context: ...dir]      num_jobs = len(test_collection_map)     num_jobs_per_splits = num_jobs // args.num_splits      file_directory...

[View in documentation](split_doctest_jobs.py_docs.md)

### `num_splits`

Occurrences: 5

Context: ... utils/split_doctest_jobs.py --only_return_keys --num_splits 4 ``` (this is used to allow GitHub Actions to ge...

[View in documentation](split_doctest_jobs.py_docs.md)

### `only_return_keys`

Occurrences: 4

Context: ...aths ```bash python utils/split_doctest_jobs.py --only_return_keys --num_splits 4 ``` (this is used to allow GitHub ...

[View in documentation](split_doctest_jobs.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...return_keys` is `True`.",     )     args = parser.parse_args()      all_doctest_files = get_all_doctest_files(...

[View in documentation](split_doctest_jobs.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...argparse from collections import defaultdict from pathlib import Path  from tests_fetcher import get_all_do...

[View in documentation](split_doctest_jobs.py_docs.md)

### `raw_test_collection_map`

Occurrences: 5

Context: ... all_doctest_files = get_all_doctest_files()      raw_test_collection_map = defaultdict(list)      for file in all_doctest_...

[View in documentation](split_doctest_jobs.py_docs.md)

### `refined_test_collection_map`

Occurrences: 5

Context: ...w_test_collection_map[file_dir].append(file)      refined_test_collection_map = {}     for file_dir in raw_test_collection_map:...

[View in documentation](split_doctest_jobs.py_docs.md)

### `sorted_file_dirs`

Occurrences: 3

Context: ...n(sorted(raw_test_collection_map[file_dir]))      sorted_file_dirs = sorted(refined_test_collection_map.keys())     ...

[View in documentation](split_doctest_jobs.py_docs.md)

### `split_doctest_jobs`

Occurrences: 2

Context: ... and the corresponding files ```bash python utils/split_doctest_jobs.py ``` or to get a list of lists of directory (or...

[View in documentation](split_doctest_jobs.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...nt(         "--only_return_keys",         action="store_true",         help="if to only return the keys (which...

[View in documentation](split_doctest_jobs.py_docs.md)

### `test_collection_map`

Occurrences: 4

Context: ...= sorted(refined_test_collection_map.keys())      test_collection_map = {}     for file_dir in sorted_file_dirs:       ...

[View in documentation](split_doctest_jobs.py_docs.md)

### `tests_fetcher`

Occurrences: 2

Context: ...against which we will run doc testing. This uses `tests_fetcher.get_all_doctest_files` then groups the test files...

[View in documentation](split_doctest_jobs.py_docs.md)

