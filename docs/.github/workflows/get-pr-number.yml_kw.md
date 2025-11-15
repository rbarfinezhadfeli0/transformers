# Keywords: get-pr-number.yml

**File**: `.github/workflows/get-pr-number.yml`
**Keywords extracted**: 8

---

## Keyword Index

### `event_number`

Occurrences: 2

Context: ...{{ github.event.pull_request != null }}           event_number: ${{ github.event.number }}         run: |       ...

[View in documentation](get-pr-number.yml_docs.md)

### `is_pull_request`

Occurrences: 2

Context: ...${{ github.event.pull_request.number }}           is_pull_request: ${{ github.event.pull_request != null }}        ...

[View in documentation](get-pr-number.yml_docs.md)

### `is_pull_request_issue`

Occurrences: 2

Context: ...umber: ${{ github.event.issue.number }}           is_pull_request_issue: ${{ github.event.issue.pull_request != null }}  ...

[View in documentation](get-pr-number.yml_docs.md)

### `issue_number`

Occurrences: 3

Context: ...number         shell: bash         env:           issue_number: ${{ github.event.issue.number }}           is_pu...

[View in documentation](get-pr-number.yml_docs.md)

### `pr_number`

Occurrences: 3

Context: ...hub.event.issue.pull_request != null }}           pr_number: ${{ github.event.pull_request.number }}         ...

[View in documentation](get-pr-number.yml_docs.md)

### `pull_request`

Occurrences: 3

Context: ...    is_pull_request_issue: ${{ github.event.issue.pull_request != null }}           pr_number: ${{ github.event....

[View in documentation](get-pr-number.yml_docs.md)

### `set_pr_number`

Occurrences: 2

Context: ...PR number     outputs:       PR_NUMBER: ${{ steps.set_pr_number.outputs.PR_NUMBER }}     steps:       - name: Get...

[View in documentation](get-pr-number.yml_docs.md)

### `workflow_call`

Occurrences: 1

Context: ...name: Get PR number on:   workflow_call:     outputs:       PR_NUMBER:         descriptio...

[View in documentation](get-pr-number.yml_docs.md)

