# Keywords: benchmark_v2.yml

**File**: `.github/workflows/benchmark_v2.yml`
**Keywords extracted**: 12

---

## Keyword Index

### `PyTorch`

Occurrences: 1

Context: ... list           python3 -c "import torch; print(f'PyTorch version: {torch.__version__}')"           python3...

[View in documentation](benchmark_v2.yml_docs.md)

### `benchmark_repo_id`

Occurrences: 1

Context: ....run_id }}' \           --push-to-hub '${{ inputs.benchmark_repo_id}}' \           --token '${{ secrets.TRANSFORMERS_...

[View in documentation](benchmark_v2.yml_docs.md)

### `commit_sha`

Occurrences: 2

Context: ...eckout@v4         with:           ref: ${{ inputs.commit_sha || github.sha }}        - name: Install benchmark...

[View in documentation](benchmark_v2.yml_docs.md)

### `container_image`

Occurrences: 1

Context: ...schedule')     container:       image: ${{ inputs.container_image }}       options: ${{ inputs.container_options }}...

[View in documentation](benchmark_v2.yml_docs.md)

### `container_options`

Occurrences: 1

Context: ...puts.container_image }}       options: ${{ inputs.container_options }}     steps:       - name: Get repo         uses...

[View in documentation](benchmark_v2.yml_docs.md)

### `device_count`

Occurrences: 1

Context: ...ort torch; print(f'CUDA device count: {torch.cuda.device_count()}')" || true           nvidia-smi || true       ...

[View in documentation](benchmark_v2.yml_docs.md)

### `event_name`

Occurrences: 2

Context: ...-on: ${{ inputs.runner }}     if: |       (github.event_name == 'pull_request' && contains( github.event.pull_...

[View in documentation](benchmark_v2.yml_docs.md)

### `is_available`

Occurrences: 1

Context: ...import torch; print(f'CUDA available: {torch.cuda.is_available()}')"           python3 -c "import torch; print(f...

[View in documentation](benchmark_v2.yml_docs.md)

### `pull_request`

Occurrences: 2

Context: ....runner }}     if: |       (github.event_name == 'pull_request' && contains( github.event.pull_request.labels.*....

[View in documentation](benchmark_v2.yml_docs.md)

### `run_benchmarks`

Occurrences: 1

Context: ...      echo "Running benchmarks"           python3 run_benchmarks.py \           --commit-id '${{ inputs.commit_sha...

[View in documentation](benchmark_v2.yml_docs.md)

### `run_id`

Occurrences: 1

Context: ...| github.sha }}' \           --run-id '${{ inputs.run_id }}' \           --push-to-hub '${{ inputs.benchma...

[View in documentation](benchmark_v2.yml_docs.md)

### `workflow_dispatch`

Occurrences: 1

Context: ...name: Benchmark v2 Framework  on:   workflow_dispatch:  env:   HF_HOME: /mnt/cache   TRANSFORMERS_IS_CI...

[View in documentation](benchmark_v2.yml_docs.md)

