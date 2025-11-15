# Keywords: benchmark_v2_a10_caller.yml

**File**: `.github/workflows/benchmark_v2_a10_caller.yml`
**Keywords extracted**: 6

---

## Keyword Index

### `benchmark_repo_id`

Occurrences: 1

Context: ...b.sha }}       run_id: ${{ github.run_id }}       benchmark_repo_id: hf-internal-testing/transformers-daily-benchmark...

[View in documentation](benchmark_v2_a10_caller.yml_docs.md)

### `commit_sha`

Occurrences: 1

Context: ...l --privileged --ipc host --shm-size "16gb"       commit_sha: ${{ github.sha }}       run_id: ${{ github.run_i...

[View in documentation](benchmark_v2_a10_caller.yml_docs.md)

### `container_image`

Occurrences: 1

Context: ...runner: aws-g5-4xlarge-cache-use1-public-80       container_image: huggingface/transformers-all-latest-gpu       co...

[View in documentation](benchmark_v2_a10_caller.yml_docs.md)

### `container_options`

Occurrences: 1

Context: ...ge: huggingface/transformers-all-latest-gpu       container_options: --gpus all --privileged --ipc host --shm-size "1...

[View in documentation](benchmark_v2_a10_caller.yml_docs.md)

### `run_id`

Occurrences: 2

Context: ... "16gb"       commit_sha: ${{ github.sha }}       run_id: ${{ github.run_id }}       benchmark_repo_id: hf...

[View in documentation](benchmark_v2_a10_caller.yml_docs.md)

### `workflow_dispatch`

Occurrences: 1

Context: ...hmark v2 Scheduled Runner - A10 Single-GPU  on:   workflow_dispatch:  jobs:   benchmark-v2-default:     name: Benchma...

[View in documentation](benchmark_v2_a10_caller.yml_docs.md)

