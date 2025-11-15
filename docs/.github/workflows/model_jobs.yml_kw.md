# Keywords: model_jobs.yml

**File**: `.github/workflows/model_jobs.yml`
**Keywords extracted**: 22

---

## Keyword Index

### `captured_info`

Occurrences: 1

Context: ...eport_name_prefix}_${matrix_folders}_test_reports/captured_info.txt"        - name: Copy test_outputs.txt        ...

[View in documentation](model_jobs.yml_docs.md)

### `collated_reports`

Occurrences: 1

Context: ...efix }}_${{ env.matrix_folders }}_test_reports    collated_reports:     name: Collated Reports     if: ${{ always() ...

[View in documentation](model_jobs.yml_docs.md)

### `commit_sha`

Occurrences: 5

Context: ...        required: true         type: string       commit_sha:         required: false         type: string    ...

[View in documentation](model_jobs.yml_docs.md)

### `failures_short`

Occurrences: 2

Context: ...essful, even if the report directory or the file `failures_short.txt` in it doesn't exist         continue-on-erro...

[View in documentation](model_jobs.yml_docs.md)

### `folder_slices`

Occurrences: 6

Context: ...odel jobs  on:   workflow_call:     inputs:       folder_slices:         required: true         type: string     ...

[View in documentation](model_jobs.yml_docs.md)

### `gpu_name`

Occurrences: 1

Context: ...eport_repo_id: ${{ inputs.report_repo_id }}       gpu_name: ${{ inputs.runner_type }}       machine_type: ${...

[View in documentation](model_jobs.yml_docs.md)

### `input_machine_type`

Occurrences: 5

Context: ...ormers         shell: bash         env:           input_machine_type: ${{ inputs.machine_type }}         run: |       ...

[View in documentation](model_jobs.yml_docs.md)

### `machine_type`

Occurrences: 27

Context: ...        required: true         type: string       machine_type:         required: true         type: string     ...

[View in documentation](model_jobs.yml_docs.md)

### `matrix_folders`

Occurrences: 18

Context: ...der_slices: ${{ inputs.folder_slices }}           matrix_folders: ${{ matrix.folders }}           slice_data: ${{ ...

[View in documentation](model_jobs.yml_docs.md)

### `matrix_folders_raw`

Occurrences: 3

Context: ...acter `/` is not allowed).         env:           matrix_folders_raw: ${{ matrix.folders }}         run: |           e...

[View in documentation](model_jobs.yml_docs.md)

### `models_bert`

Occurrences: 1

Context: ...ls/bert`, set an env. var. (`matrix_folders`) to `models_bert`, which will be used to         # set the artifac...

[View in documentation](model_jobs.yml_docs.md)

### `print_env`

Occurrences: 1

Context: ...ansformers         run: |           python3 utils/print_env.py        - name: Show installed libraries and th...

[View in documentation](model_jobs.yml_docs.md)

### `pytest_marker`

Occurrences: 4

Context: ...       required: false         type: string       pytest_marker:         required: false         type: string  en...

[View in documentation](model_jobs.yml_docs.md)

### `report_name_prefix`

Occurrences: 22

Context: ...       required: false         type: string       report_name_prefix:         required: false         default: run_mod...

[View in documentation](model_jobs.yml_docs.md)

### `report_repo_id`

Occurrences: 3

Context: ...       required: false         type: string       report_repo_id:         required: false         type: string    ...

[View in documentation](model_jobs.yml_docs.md)

### `run_models_gpu`

Occurrences: 5

Context: ..._prefix:         required: false         default: run_models_gpu         type: string       runner_type:         r...

[View in documentation](model_jobs.yml_docs.md)

### `runner_type`

Occurrences: 3

Context: ...efault: run_models_gpu         type: string       runner_type:         required: false         type: string    ...

[View in documentation](model_jobs.yml_docs.md)

### `set_machine_type`

Occurrences: 2

Context: ...cache/     outputs:       machine_type: ${{ steps.set_machine_type.outputs.machine_type }}     steps:       - name: ...

[View in documentation](model_jobs.yml_docs.md)

### `slice_data`

Occurrences: 2

Context: ...  matrix_folders: ${{ matrix.folders }}           slice_data: ${{ toJson(fromJson(inputs.folder_slices)[inputs...

[View in documentation](model_jobs.yml_docs.md)

### `slice_id`

Occurrences: 3

Context: ...        required: true         type: string       slice_id:         required: true         type: number     ...

[View in documentation](model_jobs.yml_docs.md)

### `test_outputs`

Occurrences: 4

Context: ...x}_${matrix_folders}_test_reports tests/${model}" test_outputs.txt           ls -la           # Extract the exit...

[View in documentation](model_jobs.yml_docs.md)

### `workflow_call`

Occurrences: 1

Context: ...name: model jobs  on:   workflow_call:     inputs:       folder_slices:         require...

[View in documentation](model_jobs.yml_docs.md)

