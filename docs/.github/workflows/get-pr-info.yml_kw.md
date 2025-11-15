# Keywords: get-pr-info.yml

**File**: `.github/workflows/get-pr-info.yml`
**Keywords extracted**: 25

---

## Keyword Index

### `GitHub`

Occurrences: 3

Context: ...the merge commit for the pull request (created by GitHub) in the base repository"         value: ${{ jobs....

[View in documentation](get-pr-info.yml_docs.md)

### `base_ref`

Occurrences: 2

Context: ...f }}       PR_BASE_REF: ${{ steps.pr_info.outputs.base_ref }}       PR_HEAD_SHA: ${{ steps.pr_info.outputs.h...

[View in documentation](get-pr-info.yml_docs.md)

### `base_repo_full_name`

Occurrences: 2

Context: ...PR_BASE_REPO_FULL_NAME: ${{ steps.pr_info.outputs.base_repo_full_name }}       PR_HEAD_REPO_OWNER: ${{ steps.pr_info.ou...

[View in documentation](get-pr-info.yml_docs.md)

### `base_repo_name`

Occurrences: 2

Context: ...     PR_BASE_REPO_NAME: ${{ steps.pr_info.outputs.base_repo_name }}       PR_HEAD_REF: ${{ steps.pr_info.outputs.h...

[View in documentation](get-pr-info.yml_docs.md)

### `base_repo_owner`

Occurrences: 2

Context: ...    PR_BASE_REPO_OWNER: ${{ steps.pr_info.outputs.base_repo_owner }}       PR_HEAD_REPO_NAME: ${{ steps.pr_info.out...

[View in documentation](get-pr-info.yml_docs.md)

### `base_sha`

Occurrences: 2

Context: ...a }}       PR_BASE_SHA: ${{ steps.pr_info.outputs.base_sha }}       PR_MERGE_COMMIT_BASE_SHA: ${{ steps.pr_i...

[View in documentation](get-pr-info.yml_docs.md)

### `full_name`

Occurrences: 2

Context: ...ore.setOutput('head_repo_full_name', pr.head.repo.full_name);             core.setOutput('base_repo_full_name...

[View in documentation](get-pr-info.yml_docs.md)

### `get_timestamps`

Occurrences: 3

Context: ...date }}       PR_HEAD_COMMIT_TIMESTAMP: ${{ steps.get_timestamps.outputs.head_commit_timestamp }}       PR_MERGE_C...

[View in documentation](get-pr-info.yml_docs.md)

### `head_commit`

Occurrences: 6

Context: ...ber }}             });              const { data: head_commit }  = await github.rest.repos.getCommit({         ...

[View in documentation](get-pr-info.yml_docs.md)

### `head_commit_date`

Occurrences: 6

Context: ...   PR_HEAD_COMMIT_DATE: ${{ steps.pr_info.outputs.head_commit_date }}       PR_MERGE_COMMIT_DATE: ${{ steps.pr_info....

[View in documentation](get-pr-info.yml_docs.md)

### `head_commit_timestamp`

Occurrences: 5

Context: ...OMMIT_TIMESTAMP: ${{ steps.get_timestamps.outputs.head_commit_timestamp }}       PR_MERGE_COMMIT_TIMESTAMP: ${{ steps.get...

[View in documentation](get-pr-info.yml_docs.md)

### `head_ref`

Occurrences: 2

Context: ...e }}       PR_HEAD_REF: ${{ steps.pr_info.outputs.head_ref }}       PR_BASE_REF: ${{ steps.pr_info.outputs.b...

[View in documentation](get-pr-info.yml_docs.md)

### `head_repo_full_name`

Occurrences: 2

Context: ...PR_HEAD_REPO_FULL_NAME: ${{ steps.pr_info.outputs.head_repo_full_name }}       PR_BASE_REPO_FULL_NAME: ${{ steps.pr_inf...

[View in documentation](get-pr-info.yml_docs.md)

### `head_repo_name`

Occurrences: 2

Context: ...     PR_HEAD_REPO_NAME: ${{ steps.pr_info.outputs.head_repo_name }}       PR_BASE_REPO_NAME: ${{ steps.pr_info.out...

[View in documentation](get-pr-info.yml_docs.md)

### `head_repo_owner`

Occurrences: 2

Context: ...    PR_HEAD_REPO_OWNER: ${{ steps.pr_info.outputs.head_repo_owner }}       PR_BASE_REPO_OWNER: ${{ steps.pr_info.ou...

[View in documentation](get-pr-info.yml_docs.md)

### `head_sha`

Occurrences: 2

Context: ...f }}       PR_HEAD_SHA: ${{ steps.pr_info.outputs.head_sha }}       PR_BASE_SHA: ${{ steps.pr_info.outputs.b...

[View in documentation](get-pr-info.yml_docs.md)

### `merge_commit`

Occurrences: 7

Context: ...ad.ref             });              const { data: merge_commit }  = await github.rest.repos.getCommit({         ...

[View in documentation](get-pr-info.yml_docs.md)

### `merge_commit_base_sha`

Occurrences: 2

Context: ..._MERGE_COMMIT_BASE_SHA: ${{ steps.pr_info.outputs.merge_commit_base_sha }}       PR_MERGE_COMMIT_SHA: ${{ steps.pr_info.o...

[View in documentation](get-pr-info.yml_docs.md)

### `merge_commit_date`

Occurrences: 6

Context: ...  PR_MERGE_COMMIT_DATE: ${{ steps.pr_info.outputs.merge_commit_date }}       PR_HEAD_COMMIT_TIMESTAMP: ${{ steps.get_...

[View in documentation](get-pr-info.yml_docs.md)

### `merge_commit_sha`

Occurrences: 4

Context: ...   PR_MERGE_COMMIT_SHA: ${{ steps.pr_info.outputs.merge_commit_sha }}       PR_HEAD_COMMIT_DATE: ${{ steps.pr_info.o...

[View in documentation](get-pr-info.yml_docs.md)

### `merge_commit_timestamp`

Occurrences: 5

Context: ...OMMIT_TIMESTAMP: ${{ steps.get_timestamps.outputs.merge_commit_timestamp }}       PR: ${{ steps.pr_info.outputs.pr }}     ...

[View in documentation](get-pr-info.yml_docs.md)

### `pr_info`

Occurrences: 20

Context: ... outputs:       PR_HEAD_REPO_FULL_NAME: ${{ steps.pr_info.outputs.head_repo_full_name }}       PR_BASE_REPO...

[View in documentation](get-pr-info.yml_docs.md)

### `pr_number`

Occurrences: 4

Context: ...commit SHA on:   workflow_call:     inputs:       pr_number:         required: true         type: string     ...

[View in documentation](get-pr-info.yml_docs.md)

### `pull_number`

Occurrences: 2

Context: ...           repo: context.repo.repo,               pull_number: ${{ inputs.pr_number }}             });         ...

[View in documentation](get-pr-info.yml_docs.md)

### `workflow_call`

Occurrences: 1

Context: ...name: Get PR commit SHA on:   workflow_call:     inputs:       pr_number:         required: t...

[View in documentation](get-pr-info.yml_docs.md)

