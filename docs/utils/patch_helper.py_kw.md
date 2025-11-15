# Keywords: patch_helper.py

**File**: `utils/patch_helper.py`
**Keywords extracted**: 18

---

## Keyword Index

### `CalledProcessError`

Occurrences: 2

Context: ...cked out branch: {branch}")     except subprocess.CalledProcessError:         print(f"[FAIL] Failed to checkout branch...

[View in documentation](patch_helper.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # # Licensed un...

[View in documentation](patch_helper.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...minor of the previous major version         raise ValueError("Minor version is 0; need logic to find previous ...

[View in documentation](patch_helper.py_docs.md)

### `base_branch`

Occurrences: 3

Context: ...n required.")   def commit_in_history(commit_sha, base_branch="HEAD"):     """Return True if commit is already ...

[View in documentation](patch_helper.py_docs.md)

### `capture_output`

Occurrences: 2

Context: ...  ]     result = subprocess.run(cmd, check=False, capture_output=True, text=True)     result.check_returncode()   ...

[View in documentation](patch_helper.py_docs.md)

### `check_returncode`

Occurrences: 2

Context: ...False, capture_output=True, text=True)     result.check_returncode()     prs = json.loads(result.stdout)     for pr ...

[View in documentation](patch_helper.py_docs.md)

### `checkout_branch`

Occurrences: 2

Context: ...r")      return f"v{major}.{minor}-release"   def checkout_branch(branch):     """Checkout the target branch."""   ...

[View in documentation](patch_helper.py_docs.md)

### `cherry_pick_commit`

Occurrences: 2

Context: ...ode()     return int(result.stdout.strip())   def cherry_pick_commit(sha):     """Cherry-pick a given commit SHA."""  ...

[View in documentation](patch_helper.py_docs.md)

### `commit_in_history`

Occurrences: 2

Context: ...pick {sha}. Manual intervention required.")   def commit_in_history(commit_sha, base_branch="HEAD"):     """Return Tr...

[View in documentation](patch_helper.py_docs.md)

### `commit_sha`

Occurrences: 4

Context: ...("oid")     return prs   def get_commit_timestamp(commit_sha):     """Get UNIX timestamp of a commit using git...

[View in documentation](patch_helper.py_docs.md)

### `get_commit_timestamp`

Occurrences: 2

Context: ...oid"] = is_merged.get("oid")     return prs   def get_commit_timestamp(commit_sha):     """Get UNIX timestamp of a commi...

[View in documentation](patch_helper.py_docs.md)

### `get_prs_by_label`

Occurrences: 2

Context: ... {branch}. Does it exist?")         exit(1)   def get_prs_by_label(label):     """Call gh CLI to get PRs with a spec...

[View in documentation](patch_helper.py_docs.md)

### `get_release_branch_name`

Occurrences: 2

Context: ...ers"  # Optional if already in correct repo   def get_release_branch_name():     """Derive branch name from transformers ve...

[View in documentation](patch_helper.py_docs.md)

### `is_merged`

Occurrences: 3

Context: ...n.loads(result.stdout)     for pr in prs:         is_merged = pr.get("mergeCommit", {})         if is_merged:...

[View in documentation](patch_helper.py_docs.md)

### `json`

Occurrences: 3

Context: ...cc116f #2024-05-29 13:33:26+01:00 ``` """  import json import subprocess  import transformers   LABEL = ...

[View in documentation](patch_helper.py_docs.md)

### `patch_helper`

Occurrences: 1

Context: ...-picks them.  Pass in a list of PR: `python utils/patch_helper.py --prs 31108 31054 31008 31010 31004` will prod...

[View in documentation](patch_helper.py_docs.md)

### `subprocess`

Occurrences: 10

Context: ...-05-29 13:33:26+01:00 ``` """  import json import subprocess  import transformers   LABEL = "for patch"  # Rep...

[View in documentation](patch_helper.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...00 ``` """  import json import subprocess  import transformers   LABEL = "for patch"  # Replace with your label ...

[View in documentation](patch_helper.py_docs.md)

