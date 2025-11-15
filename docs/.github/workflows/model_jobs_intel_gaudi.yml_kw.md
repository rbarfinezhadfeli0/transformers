# Keywords: model_jobs_intel_gaudi.yml

**File**: `.github/workflows/model_jobs_intel_gaudi.yml`
**Keywords extracted**: 10

---

## Keyword Index

### `failures_short`

Occurrences: 1

Context: ...name_prefix }}_${{ matrix.folders }}_test_reports/failures_short.txt        - name: Run test         shell: bash  ...

[View in documentation](model_jobs_intel_gaudi.yml_docs.md)

### `folder_slices`

Occurrences: 4

Context: ...odel jobs  on:   workflow_call:     inputs:       folder_slices:         required: true         type: string     ...

[View in documentation](model_jobs_intel_gaudi.yml_docs.md)

### `machine_type`

Occurrences: 18

Context: ...        required: true         type: string       machine_type:         required: true         type: string     ...

[View in documentation](model_jobs_intel_gaudi.yml_docs.md)

### `matrix_folders`

Occurrences: 8

Context: ...           echo "${{ matrix.folders }}"           matrix_folders=${{ matrix.folders }}           matrix_folders=${...

[View in documentation](model_jobs_intel_gaudi.yml_docs.md)

### `print_env`

Occurrences: 1

Context: ...   - name: Environment         run: python3 utils/print_env.py        - name: Show installed libraries and th...

[View in documentation](model_jobs_intel_gaudi.yml_docs.md)

### `report_name_prefix`

Occurrences: 9

Context: ...        required: true         type: string       report_name_prefix:         required: false         default: run_mod...

[View in documentation](model_jobs_intel_gaudi.yml_docs.md)

### `run_models_gpu`

Occurrences: 2

Context: ..._prefix:         required: false         default: run_models_gpu         type: string  env:   RUN_SLOW: yes   PT_H...

[View in documentation](model_jobs_intel_gaudi.yml_docs.md)

### `slice_id`

Occurrences: 3

Context: ...        required: true         type: string       slice_id:         required: true         type: number     ...

[View in documentation](model_jobs_intel_gaudi.yml_docs.md)

### `sys_nice`

Occurrences: 1

Context: ...   --env HABANA_VISIBLE_MODULES         --cap-add=sys_nice         --shm-size=64G     steps:       - name: E...

[View in documentation](model_jobs_intel_gaudi.yml_docs.md)

### `workflow_call`

Occurrences: 1

Context: ...name: model jobs  on:   workflow_call:     inputs:       folder_slices:         require...

[View in documentation](model_jobs_intel_gaudi.yml_docs.md)

