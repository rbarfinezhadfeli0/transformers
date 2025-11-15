# Keywords: build_pr_documentation.yml

**File**: `.github/workflows/build_pr_documentation.yml`
**Keywords extracted**: 6

---

## Keyword Index

### `build_pr_documentation`

Occurrences: 1

Context: ...  uses: huggingface/doc-builder/.github/workflows/build_pr_documentation.yml@main     with:       commit_sha: ${{ github.e...

[View in documentation](build_pr_documentation.yml_docs.md)

### `commit_sha`

Occurrences: 1

Context: ...s/build_pr_documentation.yml@main     with:       commit_sha: ${{ github.event.pull_request.head.sha }}       ...

[View in documentation](build_pr_documentation.yml_docs.md)

### `head_ref`

Occurrences: 1

Context: ...rency:   group: ${{ github.workflow }}-${{ github.head_ref || github.run_id }}   cancel-in-progress: true  j...

[View in documentation](build_pr_documentation.yml_docs.md)

### `pr_number`

Occurrences: 1

Context: ...: ${{ github.event.pull_request.head.sha }}       pr_number: ${{ github.event.number }}       package: transf...

[View in documentation](build_pr_documentation.yml_docs.md)

### `pull_request`

Occurrences: 2

Context: ...name: Build PR Documentation  on:   pull_request:  concurrency:   group: ${{ github.workflow }}-${...

[View in documentation](build_pr_documentation.yml_docs.md)

### `run_id`

Occurrences: 1

Context: ... github.workflow }}-${{ github.head_ref || github.run_id }}   cancel-in-progress: true  jobs:   build:    ...

[View in documentation](build_pr_documentation.yml_docs.md)

