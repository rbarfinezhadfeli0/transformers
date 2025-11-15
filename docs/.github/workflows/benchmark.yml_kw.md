# Keywords: benchmark.yml

**File**: `.github/workflows/benchmark.yml`
**Keywords extracted**: 8

---

## Keyword Index

### `commit_id`

Occurrences: 3

Context: ..._EVENT_NAME" = "pull_request" ]; then             commit_id=$(echo "${{ github.event.pull_request.head.sha }}...

[View in documentation](benchmark.yml_docs.md)

### `commit_msg`

Occurrences: 2

Context: ...     commit_id=$GITHUB_SHA           fi           commit_msg=$(git show -s --format=%s | cut -c1-70)          ...

[View in documentation](benchmark.yml_docs.md)

### `event_name`

Occurrences: 2

Context: ...roup: ${{ matrix.group }}     if: |       (github.event_name == 'pull_request' && contains( github.event.pull_...

[View in documentation](benchmark.yml_docs.md)

### `head_ref`

Occurrences: 2

Context: ...rency:   group: ${{ github.workflow }}-${{ github.head_ref || github.run_id }}   cancel-in-progress: true  e...

[View in documentation](benchmark.yml_docs.md)

### `pull_request`

Occurrences: 5

Context: ...r (benchmark)  on:   push:     branches: [main]   pull_request:     types: [ opened, labeled, reopened, synchron...

[View in documentation](benchmark.yml_docs.md)

### `ref_name`

Occurrences: 1

Context: ...       BRANCH_NAME: ${{ github.head_ref || github.ref_name }} ...

[View in documentation](benchmark.yml_docs.md)

### `run_benchmarks`

Occurrences: 1

Context: ...t=%s | cut -c1-70)           python3 benchmark_v2/run_benchmarks.py -b 32 -s 128 -n 256 --level 2 --branch-name "$...

[View in documentation](benchmark.yml_docs.md)

### `run_id`

Occurrences: 1

Context: ... github.workflow }}-${{ github.head_ref || github.run_id }}   cancel-in-progress: true  env:   HF_HOME: /m...

[View in documentation](benchmark.yml_docs.md)

