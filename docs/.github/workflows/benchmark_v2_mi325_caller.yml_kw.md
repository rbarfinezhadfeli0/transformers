# Keywords: benchmark_v2_mi325_caller.yml

**File**: `.github/workflows/benchmark_v2_mi325_caller.yml`
**Keywords extracted**: 6

---

## Keyword Index

### `benchmark_repo_id`

Occurrences: 1

Context: ...b.sha }}       run_id: ${{ github.run_id }}       benchmark_repo_id: hf-internal-testing/transformers-daily-benchmark...

[View in documentation](benchmark_v2_mi325_caller.yml_docs.md)

### `commit_sha`

Occurrences: 1

Context: ...-v /mnt/cache/.cache/huggingface:/mnt/cache       commit_sha: ${{ github.sha }}       run_id: ${{ github.run_i...

[View in documentation](benchmark_v2_mi325_caller.yml_docs.md)

### `container_image`

Occurrences: 1

Context: ...l     with:       runner: amd-mi325-ci-1gpu       container_image: huggingface/transformers-pytorch-amd-gpu       c...

[View in documentation](benchmark_v2_mi325_caller.yml_docs.md)

### `container_options`

Occurrences: 1

Context: ...e: huggingface/transformers-pytorch-amd-gpu       container_options: --device /dev/kfd --device /dev/dri --env ROCR_V...

[View in documentation](benchmark_v2_mi325_caller.yml_docs.md)

### `run_id`

Occurrences: 2

Context: ...t/cache       commit_sha: ${{ github.sha }}       run_id: ${{ github.run_id }}       benchmark_repo_id: hf...

[View in documentation](benchmark_v2_mi325_caller.yml_docs.md)

### `workflow_dispatch`

Occurrences: 1

Context: ...ark v2 Scheduled Runner - MI325 Single-GPU  on:   workflow_dispatch:  jobs:   benchmark-v2-default:     name: Benchma...

[View in documentation](benchmark_v2_mi325_caller.yml_docs.md)

