# Keywords: assign_reviewers.py

**File**: `.github/scripts/assign_reviewers.py`
**Keywords extracted**: 33

---

## Keyword Index

### `Counter`

Occurrences: 2

Context: ... json import os import re from collections import Counter from pathlib import Path  import github from gith...

[View in documentation](assign_reviewers.py_docs.md)

### `Github`

Occurrences: 2

Context: ...lib import Path  import github from github import Github   def pattern_to_regex(pattern):     if pattern.s...

[View in documentation](assign_reviewers.py_docs.md)

### `GithubException`

Occurrences: 1

Context: ...eate_review_request(top_owners)     except github.GithubException as e:         print(f"Failed to request review fo...

[View in documentation](assign_reviewers.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 the HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](assign_reviewers.py_docs.md)

### `Path`

Occurrences: 2

Context: ...om collections import Counter from pathlib import Path  import github from github import Github   def pa...

[View in documentation](assign_reviewers.py_docs.md)

### `codeowners_for_review_action`

Occurrences: 1

Context: ...__).parent.absolute()     with open(script_dir / "codeowners_for_review_action") as f:         codeowners_lines = f.readlines() ...

[View in documentation](assign_reviewers.py_docs.md)

### `codeowners_lines`

Occurrences: 7

Context: ...   return pattern  def get_file_owners(file_path, codeowners_lines):     # Process lines in reverse (last matching p...

[View in documentation](assign_reviewers.py_docs.md)

### `collections`

Occurrences: 1

Context: ...he License.  import json import os import re from collections import Counter from pathlib import Path  import g...

[View in documentation](assign_reviewers.py_docs.md)

### `create_review_request`

Occurrences: 1

Context: ...r[0] for owner in top_owners]     try:         pr.create_review_request(top_owners)     except github.GithubException as ...

[View in documentation](assign_reviewers.py_docs.md)

### `existing_reviews`

Occurrences: 3

Context: ...s, skipping review request.")         return      existing_reviews = list(pr.get_reviews())     if existing_reviews:...

[View in documentation](assign_reviewers.py_docs.md)

### `file_path`

Occurrences: 2

Context: ...he string     return pattern  def get_file_owners(file_path, codeowners_lines):     # Process lines in revers...

[View in documentation](assign_reviewers.py_docs.md)

### `file_regex`

Occurrences: 2

Context: ...          # Check if file matches pattern         file_regex = pattern_to_regex(pattern)         if re.search(...

[View in documentation](assign_reviewers.py_docs.md)

### `get_file_owners`

Occurrences: 2

Context: ...r the start of the string     return pattern  def get_file_owners(file_path, codeowners_lines):     # Process lines...

[View in documentation](assign_reviewers.py_docs.md)

### `get_files`

Occurrences: 1

Context: ...    locs_per_owner = Counter()     for file in pr.get_files():         owners = get_file_owners(file.filename...

[View in documentation](assign_reviewers.py_docs.md)

### `get_pull`

Occurrences: 1

Context: ...r = event['pull_request']['number']     pr = repo.get_pull(pr_number)     pr_author = pr.user.login     if p...

[View in documentation](assign_reviewers.py_docs.md)

### `get_repo`

Occurrences: 1

Context: ...= Github(os.environ['GITHUB_TOKEN'])     repo = g.get_repo("huggingface/transformers")     with open(os.envi...

[View in documentation](assign_reviewers.py_docs.md)

### `get_review_requests`

Occurrences: 1

Context: ...return      users_requested, teams_requested = pr.get_review_requests()     users_requested = list(users_requested)    ...

[View in documentation](assign_reviewers.py_docs.md)

### `get_reviews`

Occurrences: 1

Context: ...")         return      existing_reviews = list(pr.get_reviews())     if existing_reviews:         print(f"Alrea...

[View in documentation](assign_reviewers.py_docs.md)

### `github`

Occurrences: 3

Context: ...s import Counter from pathlib import Path  import github from github import Github   def pattern_to_regex(...

[View in documentation](assign_reviewers.py_docs.md)

### `json`

Occurrences: 2

Context: ...ions and # limitations under the License.  import json import os import re from collections import Count...

[View in documentation](assign_reviewers.py_docs.md)

### `locs_per_owner`

Occurrences: 4

Context: ...equested: {users_requested}")         return      locs_per_owner = Counter()     for file in pr.get_files():      ...

[View in documentation](assign_reviewers.py_docs.md)

### `most_common`

Occurrences: 1

Context: ...(pr_author, None)     top_owners = locs_per_owner.most_common(2)     print("Top owners", top_owners)     top_ow...

[View in documentation](assign_reviewers.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...os import re from collections import Counter from pathlib import Path  import github from github import Git...

[View in documentation](assign_reviewers.py_docs.md)

### `pattern_to_regex`

Occurrences: 2

Context: ...th  import github from github import Github   def pattern_to_regex(pattern):     if pattern.startswith("/"):        ...

[View in documentation](assign_reviewers.py_docs.md)

### `pr_author`

Occurrences: 6

Context: ... happen, but just in case  def pr_author_is_in_hf(pr_author, codeowners_lines):     # Check if the PR author ...

[View in documentation](assign_reviewers.py_docs.md)

### `pr_author_is_in_hf`

Occurrences: 2

Context: ... []  # Should never happen, but just in case  def pr_author_is_in_hf(pr_author, codeowners_lines):     # Check if the ...

[View in documentation](assign_reviewers.py_docs.md)

### `pr_number`

Occurrences: 2

Context: ...e PR number is available in the event payload     pr_number = event['pull_request']['number']     pr = repo.g...

[View in documentation](assign_reviewers.py_docs.md)

### `pull_request`

Occurrences: 1

Context: ...lable in the event payload     pr_number = event['pull_request']['number']     pr = repo.get_pull(pr_number)    ...

[View in documentation](assign_reviewers.py_docs.md)

### `script_dir`

Occurrences: 2

Context: ...    return True     return False  def main():     script_dir = Path(__file__).parent.absolute()     with open(...

[View in documentation](assign_reviewers.py_docs.md)

### `start_anchor`

Occurrences: 3

Context: ...pattern):     if pattern.startswith("/"):         start_anchor = True         pattern = re.escape(pattern[1:])  ...

[View in documentation](assign_reviewers.py_docs.md)

### `teams_requested`

Occurrences: 1

Context: ..._reviews]}")         return      users_requested, teams_requested = pr.get_review_requests()     users_requested = ...

[View in documentation](assign_reviewers.py_docs.md)

### `top_owners`

Occurrences: 6

Context: ...esent     locs_per_owner.pop(pr_author, None)     top_owners = locs_per_owner.most_common(2)     print("Top ow...

[View in documentation](assign_reviewers.py_docs.md)

### `users_requested`

Occurrences: 5

Context: ...for r in existing_reviews]}")         return      users_requested, teams_requested = pr.get_review_requests()     u...

[View in documentation](assign_reviewers.py_docs.md)

