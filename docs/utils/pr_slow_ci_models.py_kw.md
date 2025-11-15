# Keywords: pr_slow_ci_models.py

**File**: `utils/pr_slow_ci_models.py`
**Keywords extracted**: 36

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--message", type=str, ...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ... locally         main = repo.refs.main     except AttributeError:         # On GitHub Actions runners, it doesn't ...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `GitHub`

Occurrences: 4

Context: ...ill be included, as well as models specified in a GitHub pull request's comment with a prefix `run-slow`, ...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `Path`

Occurrences: 2

Context: ....path import re import string from pathlib import Path  from git import Repo   PATH_TO_REPO = Path(__fil...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `Repo`

Occurrences: 3

Context: ... string from pathlib import Path  from git import Repo   PATH_TO_REPO = Path(__file__).parent.parent.res...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--message", type=str, default="", help="The cont...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...python utils/pr_slow_ci_models.py ``` """  import argparse import json import os.path import re import strin...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `ascii_letters`

Occurrences: 1

Context: ...odel_names(model_name: str):     allowed = string.ascii_letters + string.digits + "_"     return not (model_name....

[View in documentation](pr_slow_ci_models.py_docs.md)

### `b_path`

Occurrences: 2

Context: ...      if diff_obj.change_type == "A" and diff_obj.b_path.endswith(".py"):                 code_diff.append...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `base_commit`

Occurrences: 4

Context: ...olve()   def get_new_python_files_between_commits(base_commit: str, commits: list[str]) -> list[str]:     """  ...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `change_type`

Occurrences: 1

Context: ...ways add new python files             if diff_obj.change_type == "A" and diff_obj.b_path.endswith(".py"):      ...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `check_model_names`

Occurrences: 2

Context: ...    return models.replace(",", " ").split()   def check_model_names(model_name: str):     allowed = string.ascii_lett...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `code_diff`

Occurrences: 3

Context: ...se commit and one or several commits.     """     code_diff = []     for commit in commits:         for diff_...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `diff_obj`

Occurrences: 4

Context: ..._diff = []     for commit in commits:         for diff_obj in commit.diff(base_commit):             # We alw...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `diff_with_last_commit`

Occurrences: 4

Context: ...      return code_diff   def get_new_python_files(diff_with_last_commit=False) -> list[str]:     """     Return a list of...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `final_list`

Occurrences: 5

Context: ...f check_model_names(model)]      # Add prefix     final_list = []     for model in models:         if not args...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `find_new_model`

Occurrences: 3

Context: ...   new_model = ""     for x in new_files:         find_new_model = reg.findall(x)         if len(find_new_model) >...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `get_models`

Occurrences: 2

Context: ...e = message.strip()[1:]      return message   def get_models(message: str):     models = parse_message(message...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `get_new_model`

Occurrences: 2

Context: ..._between_commits(repo.head.commit, commits)   def get_new_model(diff_with_last_commit=False):     new_files = get...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `get_new_python_files`

Occurrences: 2

Context: ...pend(diff_obj.b_path)      return code_diff   def get_new_python_files(diff_with_last_commit=False) -> list[str]:     ""...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `get_new_python_files_between_commits`

Occurrences: 2

Context: ...PO = Path(__file__).parent.parent.resolve()   def get_new_python_files_between_commits(base_commit: str, commits: list[str]) -> list[str...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `json`

Occurrences: 3

Context: ...slow_ci_models.py ``` """  import argparse import json import os.path import re import string from pathl...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `merge_base`

Occurrences: 1

Context: ...s at {repo.head.commit}")          commits = repo.merge_base(main, repo.head)         for commit in commits:  ...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...replace(",", " ").split()   def check_model_names(model_name: str):     allowed = string.ascii_letters + strin...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `new_files`

Occurrences: 2

Context: ...f get_new_model(diff_with_last_commit=False):     new_files = get_new_python_files(diff_with_last_commit)    ...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `new_model`

Occurrences: 6

Context: ...c/transformers/models/(.*)/modeling_.*\.py")      new_model = ""     for x in new_files:         find_new_mod...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `os.path`

Occurrences: 4

Context: ...ls.py ``` """  import argparse import json import os.path import re import string from pathlib import Path ...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...we collect quantization tests")     args = parser.parse_args()      new_model = get_new_model()     specified_...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `parse_message`

Occurrences: 2

Context: ...est.             break     return new_model   def parse_message(message: str) -> str:     """     Parses a GitHub...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ... json import os.path import re import string from pathlib import Path  from git import Repo   PATH_TO_REPO ...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `pr_slow_ci_models`

Occurrences: 1

Context: ... `bert` and `gpt2`.  Usage:  ```bash python utils/pr_slow_ci_models.py ``` """  import argparse import json import os...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `run_slow`

Occurrences: 4

Context: ...pull request's comment with a prefix `run-slow`, `run_slow` or `run slow`. For example, the commit message `...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `specified_models`

Occurrences: 2

Context: ...parse_args()      new_model = get_new_model()     specified_models = get_models(args.message)     models = ([] if ne...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...    parser.add_argument("--quantization", action="store_true", help="If we collect quantization tests")     ar...

[View in documentation](pr_slow_ci_models.py_docs.md)

### `string`

Occurrences: 4

Context: ...parse import json import os.path import re import string from pathlib import Path  from git import Repo   ...

[View in documentation](pr_slow_ci_models.py_docs.md)

