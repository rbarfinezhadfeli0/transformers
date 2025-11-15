# Keywords: check_bad_commit.py

**File**: `utils/check_bad_commit.py`
**Keywords extracted**: 37

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--start_commit", type=...

[View in documentation](check_bad_commit.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...n/env python # coding=utf-8  # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](check_bad_commit.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...low run, this script may fail at some point with `KeyError` at     # `pr_number = pr_info_for_commit[0]["num...

[View in documentation](check_bad_commit.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... is None, args.file is None}) != 2:         raise ValueError("Exactly one argument `test` or `file` must be sp...

[View in documentation](check_bad_commit.py_docs.md)

### `add_argument`

Occurrences: 5

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--start_commit", type=str, required=True, help="...

[View in documentation](check_bad_commit.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import json import os import re import subprocess...

[View in documentation](check_bad_commit.py_docs.md)

### `bad_commit`

Occurrences: 6

Context: ...sult.stderr}\nbash output:\n{result.stdout}\nset `bad_commit` to `None`."         print(error_msg)         ret...

[View in documentation](check_bad_commit.py_docs.md)

### `capture_output`

Occurrences: 4

Context: ...python3", "-m", "pip", "install", "-e", "."],     capture_output = True,     text=True, )  result = subprocess.run...

[View in documentation](check_bad_commit.py_docs.md)

### `commit_info`

Occurrences: 7

Context: ...os/huggingface/transformers/commits/{commit}"     commit_info = requests.get(url).json()     parent = commit_in...

[View in documentation](check_bad_commit.py_docs.md)

### `commit_info_cache`

Occurrences: 4

Context: ...ommit info. and reuse them whenever possible.     commit_info_cache = {}      if len({args.test is None, args.file is...

[View in documentation](check_bad_commit.py_docs.md)

### `create_script`

Occurrences: 3

Context: ...port subprocess  import git import requests   def create_script(target_test):     """Create a python script to be...

[View in documentation](check_bad_commit.py_docs.md)

### `end_commit`

Occurrences: 21

Context: ...   def find_bad_commit(target_test, start_commit, end_commit):     """Find (backward) the earliest commit betw...

[View in documentation](check_bad_commit.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...UTF-8") as fp:             json.dump(reports, fp, ensure_ascii=False, indent=4) ...

[View in documentation](check_bad_commit.py_docs.md)

### `error_msg`

Occurrences: 2

Context: ...ror: bisect run failed" in result.stderr:         error_msg = f"Error when running git bisect:\nbash error: {...

[View in documentation](check_bad_commit.py_docs.md)

### `failed_before`

Occurrences: 2

Context: ... flaky on the previous run with `end_commit`)     failed_before, _, _ = is_bad_commit(target_test, end_commit)   ...

[View in documentation](check_bad_commit.py_docs.md)

### `failed_tests`

Occurrences: 2

Context: ...reports[model].pop("multi-gpu", None)             failed_tests = reports[model]["single-gpu"]              faile...

[View in documentation](check_bad_commit.py_docs.md)

### `failed_tests_with_bad_commits`

Occurrences: 4

Context: ...tests = reports[model]["single-gpu"]              failed_tests_with_bad_commits = []             for test in failed_tests:       ...

[View in documentation](check_bad_commit.py_docs.md)

### `find_bad_commit`

Occurrences: 3

Context: ... result.returncode != 0, n_failed, n_passed   def find_bad_commit(target_test, start_commit, end_commit):     """Fi...

[View in documentation](check_bad_commit.py_docs.md)

### `get_commit_info`

Occurrences: 3

Context: ..._commit, "git bisect found the bad commit."   def get_commit_info(commit):     """Get information for a commit via ...

[View in documentation](check_bad_commit.py_docs.md)

### `is_bad_commit`

Occurrences: 3

Context: ...w") as fp:         fp.write(script.strip())   def is_bad_commit(target_test, commit):     repo = git.Repo(".")  #...

[View in documentation](check_bad_commit.py_docs.md)

### `json`

Occurrences: 6

Context: ...tations under the License. import argparse import json import os import re import subprocess  import git...

[View in documentation](check_bad_commit.py_docs.md)

### `merged_author`

Occurrences: 3

Context: ...None}      pr_number = None     author = None     merged_author = None      url = f"https://api.github.com/repos/...

[View in documentation](check_bad_commit.py_docs.md)

### `merged_by`

Occurrences: 4

Context: ...ommit": None, "pr_number": None, "author": None, "merged_by": None}      pr_number = None     author = None  ...

[View in documentation](check_bad_commit.py_docs.md)

### `n_failed`

Occurrences: 4

Context: ... if len(o) > 0:         n_passed = int(o[0])      n_failed = 0     o = re.findall(r"====.* (\d+) failed", re...

[View in documentation](check_bad_commit.py_docs.md)

### `n_passed`

Occurrences: 5

Context: ... commit     repo.git.checkout(original_head)      n_passed = 0     o = re.findall(r"====.* (\d+) passed", re...

[View in documentation](check_bad_commit.py_docs.md)

### `original_head`

Occurrences: 2

Context: ...r repo      # Save the current HEAD reference     original_head = repo.head.commit      # Checkout to the commit ...

[View in documentation](check_bad_commit.py_docs.md)

### `output_file`

Occurrences: 3

Context: ...lp="The report file.")     parser.add_argument("--output_file", type=str, required=True, help="The path of the ...

[View in documentation](check_bad_commit.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ..."The path of the output file.")     args = parser.parse_args()      print(f"start_commit: {args.start_commit}"...

[View in documentation](check_bad_commit.py_docs.md)

### `pr_for_commit`

Occurrences: 4

Context: ...ggingface/transformers/pulls/{pr_number}"         pr_for_commit = requests.get(url).json()         author = pr_fo...

[View in documentation](check_bad_commit.py_docs.md)

### `pr_info_for_commit`

Occurrences: 4

Context: ...gingface/transformers/commits/{commit}/pulls"     pr_info_for_commit = requests.get(url).json()      if len(pr_info_fo...

[View in documentation](check_bad_commit.py_docs.md)

### `pr_number`

Occurrences: 7

Context: ... commit is None:         return {"commit": None, "pr_number": None, "author": None, "merged_by": None}      p...

[View in documentation](check_bad_commit.py_docs.md)

### `requests`

Occurrences: 5

Context: ...os import re import subprocess  import git import requests   def create_script(target_test):     """Create a...

[View in documentation](check_bad_commit.py_docs.md)

### `run_git_bisect`

Occurrences: 2

Context: ... run python3 target_script.py """      with open("run_git_bisect.sh", "w") as fp:         fp.write(bash.strip())  ...

[View in documentation](check_bad_commit.py_docs.md)

### `start_commit`

Occurrences: 19

Context: ...iled, n_passed   def find_bad_commit(target_test, start_commit, end_commit):     """Find (backward) the earliest...

[View in documentation](check_bad_commit.py_docs.md)

### `subprocess`

Occurrences: 6

Context: ...t argparse import json import os import re import subprocess  import git import requests   def create_script(t...

[View in documentation](check_bad_commit.py_docs.md)

### `target_script`

Occurrences: 3

Context: ... runs successfully.") exit(0) """      with open("target_script.py", "w") as fp:         fp.write(script.strip())...

[View in documentation](check_bad_commit.py_docs.md)

### `target_test`

Occurrences: 19

Context: ...s  import git import requests   def create_script(target_test):     """Create a python script to be run by `git...

[View in documentation](check_bad_commit.py_docs.md)

