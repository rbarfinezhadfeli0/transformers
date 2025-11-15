# Keywords: check_self_hosted_runner.py

**File**: `utils/check_self_hosted_runner.py`
**Keywords extracted**: 11

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...  return values.split(",")      parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](check_self_hosted_runner.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...["name"] for x in offline_runners])         raise ValueError(f"The following runners are offline:\n{failed}") ...

[View in documentation](check_self_hosted_runner.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...mentParser()     # Required parameters     parser.add_argument(         "--target_runners",         default=None...

[View in documentation](check_self_hosted_runner.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...import argparse import json import subprocess   def get_runner_st...

[View in documentation](check_self_hosted_runner.py_docs.md)

### `get_runner_status`

Occurrences: 2

Context: ...port argparse import json import subprocess   def get_runner_status(target_runners, token):     offline_runners = [] ...

[View in documentation](check_self_hosted_runner.py_docs.md)

### `json`

Occurrences: 4

Context: ...import argparse import json import subprocess   def get_runner_status(target_...

[View in documentation](check_self_hosted_runner.py_docs.md)

### `list_str`

Occurrences: 2

Context: ...n{failed}")   if __name__ == "__main__":      def list_str(values):         return values.split(",")      pa...

[View in documentation](check_self_hosted_runner.py_docs.md)

### `offline_runners`

Occurrences: 6

Context: ...def get_runner_status(target_runners, token):     offline_runners = []      cmd = [         "curl",         "-H",  ...

[View in documentation](check_self_hosted_runner.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...actions:read permission."     )     args = parser.parse_args()      get_runner_status(args.target_runners, arg...

[View in documentation](check_self_hosted_runner.py_docs.md)

### `subprocess`

Occurrences: 3

Context: ...import argparse import json import subprocess   def get_runner_status(target_runners, token):  ...

[View in documentation](check_self_hosted_runner.py_docs.md)

### `target_runners`

Occurrences: 4

Context: ...rt json import subprocess   def get_runner_status(target_runners, token):     offline_runners = []      cmd = [   ...

[View in documentation](check_self_hosted_runner.py_docs.md)

