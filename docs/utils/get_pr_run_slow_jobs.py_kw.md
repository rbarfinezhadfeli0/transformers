# Keywords: get_pr_run_slow_jobs.py

**File**: `utils/get_pr_run_slow_jobs.py`
**Keywords extracted**: 24

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--message", type=str, ...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `GitHub`

Occurrences: 4

Context: ...st, and it is prepared by     # the caller (using GitHub api).     # We can also use the following api to ...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--message", type=str, default="", help="The cont...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...import argparse import json import re import string   MAX_NUM_JOB...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `ascii_letters`

Occurrences: 1

Context: ...check_name(model_name: str):     allowed = string.ascii_letters + string.digits + "_"     return not (model_name....

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `check_name`

Occurrences: 3

Context: ...    return models.replace(",", " ").split()   def check_name(model_name: str):     allowed = string.ascii_lett...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `get_jobs`

Occurrences: 2

Context: ...e = message.strip()[1:]      return message   def get_jobs(message: str):     models = parse_message(message...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `get_jobs_to_run`

Occurrences: 2

Context: ...mport string   MAX_NUM_JOBS_TO_SUGGEST = 16   def get_jobs_to_run():     # The file `pr_files.txt` contains the inf...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `jobs_to_run`

Occurrences: 19

Context: ...    regexes = [re_1, re_2, re_3, re_4, re_5]      jobs_to_run = []     for pr_file in pr_files:         for reg...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `json`

Occurrences: 3

Context: ...import argparse import json import re import string   MAX_NUM_JOBS_TO_SUGGEST...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `model_name`

Occurrences: 4

Context: ...models.replace(",", " ").split()   def check_name(model_name: str):     allowed = string.ascii_letters + strin...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...we collect quantization tests")     args = parser.parse_args()      # The files are prepared by the caller (us...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `parse_message`

Occurrences: 2

Context: ...d(set(jobs_to_run))      return jobs_to_run   def parse_message(message: str) -> str:     """     Parses a GitHub...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `pr_file`

Occurrences: 2

Context: ..., re_3, re_4, re_5]      jobs_to_run = []     for pr_file in pr_files:         for regex in regexes:       ...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `pr_files`

Occurrences: 8

Context: ...EST = 16   def get_jobs_to_run():     # The file `pr_files.txt` contains the information about the files cha...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `pr_sha`

Occurrences: 2

Context: ...ingface/transformers/pulls/PULL_NUMBER/files?ref={pr_sha}"     with open("pr_files.txt") as fp:         pr...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `repo_content`

Occurrences: 6

Context: ...using a fuzzy matching                 if item in repo_content:                     jobs_to_run.append(item)    ...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `run_slow`

Occurrences: 2

Context: ...tr`: The substring in `message` after `run-slow`, run_slow` or run slow`. If no such prefix is found, the   ...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `specified_jobs`

Occurrences: 4

Context: ...we need to add them.     if args.message:         specified_jobs = get_jobs(args.message)         specified_jobs =...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...    parser.add_argument("--quantization", action="store_true", help="If we collect quantization tests")     ar...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `string`

Occurrences: 4

Context: ...import argparse import json import re import string   MAX_NUM_JOBS_TO_SUGGEST = 16   def get_jobs_to_...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `tests_dir`

Occurrences: 1

Context: ...ible)     repo_content = []     for filename in ["tests_dir.txt", "tests_models_dir.txt", "tests_quantization...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `tests_models_dir`

Occurrences: 1

Context: ...ntent = []     for filename in ["tests_dir.txt", "tests_models_dir.txt", "tests_quantization_dir.txt"]:         with...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

### `tests_quantization_dir`

Occurrences: 1

Context: ...ame in ["tests_dir.txt", "tests_models_dir.txt", "tests_quantization_dir.txt"]:         with open(filename) as fp:        ...

[View in documentation](get_pr_run_slow_jobs.py_docs.md)

