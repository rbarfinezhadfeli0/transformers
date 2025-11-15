# Keywords: get_modified_files.py

**File**: `utils/get_modified_files.py`
**Keywords extracted**: 8

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2020 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](get_modified_files.py_docs.md)

### `check_output`

Occurrences: 2

Context: ...bprocess import sys   fork_point_sha = subprocess.check_output("git merge-base main HEAD".split()).decode("utf-8...

[View in documentation](get_modified_files.py_docs.md)

### `fork_point_sha`

Occurrences: 2

Context: ...results  import re import subprocess import sys   fork_point_sha = subprocess.check_output("git merge-base main HE...

[View in documentation](get_modified_files.py_docs.md)

### `get_modified_files`

Occurrences: 1

Context: ... as a list of arguments, e.g.: #   python ./utils/get_modified_files.py utils src tests examples # # it uses git to fi...

[View in documentation](get_modified_files.py_docs.md)

### `joined_dirs`

Occurrences: 2

Context: ...k_point_sha}".split()).decode("utf-8").split() )  joined_dirs = "|".join(sys.argv[1:]) regex = re.compile(rf"^(...

[View in documentation](get_modified_files.py_docs.md)

### `modified_files`

Occurrences: 2

Context: ...it merge-base main HEAD".split()).decode("utf-8") modified_files = (     subprocess.check_output(f"git diff --diff...

[View in documentation](get_modified_files.py_docs.md)

### `relevant_modified_files`

Occurrences: 2

Context: ...regex = re.compile(rf"^({joined_dirs}).*?\.py$")  relevant_modified_files = [x for x in modified_files if regex.match(x)] p...

[View in documentation](get_modified_files.py_docs.md)

### `subprocess`

Occurrences: 3

Context: ...int a newline after the results  import re import subprocess import sys   fork_point_sha = subprocess.check_ou...

[View in documentation](get_modified_files.py_docs.md)

