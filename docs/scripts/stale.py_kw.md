# Keywords: stale.py

**File**: `scripts/stale.py`
**Keywords extracted**: 15

---

## Keyword Index

### `Github`

Occurrences: 2

Context: ... import github.GithubException from github import Github   LABELS_TO_EXEMPT = [     "good first issue",   ...

[View in documentation](stale.py_docs.md)

### `GithubException`

Occurrences: 3

Context: ...rom datetime import datetime as dt  import github.GithubException from github import Github   LABELS_TO_EXEMPT = [ ...

[View in documentation](stale.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team, the AllenNLP library authors. All rights re...

[View in documentation](stale.py_docs.md)

### `create_comment`

Occurrences: 1

Context: ....number}")             try:                 issue.create_comment(                     "This issue has been automat...

[View in documentation](stale.py_docs.md)

### `created_at`

Occurrences: 3

Context: ...ts = sorted(issue.get_comments(), key=lambda i: i.created_at, reverse=True)         last_comment = comments[0]...

[View in documentation](stale.py_docs.md)

### `datetime`

Occurrences: 2

Context: .../github.com/allenai/allennlp. """  import os from datetime import datetime as dt  import github.GithubExcept...

[View in documentation](stale.py_docs.md)

### `get_comments`

Occurrences: 1

Context: ...  print(i, issue)         comments = sorted(issue.get_comments(), key=lambda i: i.created_at, reverse=True)     ...

[View in documentation](stale.py_docs.md)

### `get_issues`

Occurrences: 1

Context: ...huggingface/transformers")     open_issues = repo.get_issues(state="open")      for i, issue in enumerate(open...

[View in documentation](stale.py_docs.md)

### `get_labels`

Occurrences: 2

Context: ...me.lower() in LABELS_TO_EXEMPT for label in issue.get_labels())         ):             # print(f"Would close i...

[View in documentation](stale.py_docs.md)

### `get_repo`

Occurrences: 1

Context: ...= Github(os.environ["GITHUB_TOKEN"])     repo = g.get_repo("huggingface/transformers")     open_issues = rep...

[View in documentation](stale.py_docs.md)

### `github`

Occurrences: 7

Context: ...ken in part from the AllenNLP repository. https://github.com/allenai/allennlp. """  import os from datetim...

[View in documentation](stale.py_docs.md)

### `github.GithubException`

Occurrences: 3

Context: ...rt os from datetime import datetime as dt  import github.GithubException from github import Github   LABELS_TO_EXEMPT = [ ...

[View in documentation](stale.py_docs.md)

### `last_comment`

Occurrences: 3

Context: ...key=lambda i: i.created_at, reverse=True)         last_comment = comments[0] if len(comments) > 0 else None     ...

[View in documentation](stale.py_docs.md)

### `open_issues`

Occurrences: 2

Context: ...repo = g.get_repo("huggingface/transformers")     open_issues = repo.get_issues(state="open")      for i, issue...

[View in documentation](stale.py_docs.md)

### `updated_at`

Occurrences: 2

Context: ...ctions[bot]"             and (dt.utcnow() - issue.updated_at.replace(tzinfo=None)).days > 7             and (d...

[View in documentation](stale.py_docs.md)

