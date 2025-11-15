# Keywords: self-scheduled-flash-attn-caller.yml

**File**: `.github/workflows/self-scheduled-flash-attn-caller.yml`
**Keywords extracted**: 15

---

## Keyword Index

### `ci_event`

Occurrences: 1

Context: ...face/transformers-all-latest-gpu:flash-attn       ci_event: Daily CI       runner_type: "a10"       report_r...

[View in documentation](self-scheduled-flash-attn-caller.yml_docs.md)

### `commit_sha`

Occurrences: 1

Context: ...internal-testing/transformers_flash_attn_ci       commit_sha: ${{ github.sha }}       pytest_marker: "flash_at...

[View in documentation](self-scheduled-flash-attn-caller.yml_docs.md)

### `flash_attn_test`

Occurrences: 1

Context: ...mmit_sha: ${{ github.sha }}       pytest_marker: "flash_attn_test or flash_attn_3_test"     secrets: inherit ...

[View in documentation](self-scheduled-flash-attn-caller.yml_docs.md)

### `other_workflow_run_id`

Occurrences: 5

Context: ...        required: false         default: ""       other_workflow_run_id:         description: 'other workflow run id to c...

[View in documentation](self-scheduled-flash-attn-caller.yml_docs.md)

### `prev_workflow_run_id`

Occurrences: 5

Context: ...lash_attn*   workflow_dispatch:     inputs:       prev_workflow_run_id:         description: 'previous workflow run id t...

[View in documentation](self-scheduled-flash-attn-caller.yml_docs.md)

### `pytest_marker`

Occurrences: 1

Context: ...attn_ci       commit_sha: ${{ github.sha }}       pytest_marker: "flash_attn_test or flash_attn_3_test"     secre...

[View in documentation](self-scheduled-flash-attn-caller.yml_docs.md)

### `report_repo_id`

Occurrences: 1

Context: ...ci_event: Daily CI       runner_type: "a10"       report_repo_id: hf-internal-testing/transformers_flash_attn_ci  ...

[View in documentation](self-scheduled-flash-attn-caller.yml_docs.md)

### `repository_dispatch`

Occurrences: 1

Context: ...name: Nvidia CI - Flash Attn  on:   repository_dispatch:   schedule:     - cron: "17 2 * * *"   push:    ...

[View in documentation](self-scheduled-flash-attn-caller.yml_docs.md)

### `run_models_gpu`

Occurrences: 1

Context: ...workflows/self-scheduled.yml     with:       job: run_models_gpu       slack_report_channel: "#transformers-ci-fla...

[View in documentation](self-scheduled-flash-attn-caller.yml_docs.md)

### `run_nvidia_ci_flash_attn`

Occurrences: 1

Context: ... cron: "17 2 * * *"   push:     branches:       - run_nvidia_ci_flash_attn*   workflow_dispatch:     inputs:       prev_work...

[View in documentation](self-scheduled-flash-attn-caller.yml_docs.md)

### `runner_type`

Occurrences: 1

Context: ...est-gpu:flash-attn       ci_event: Daily CI       runner_type: "a10"       report_repo_id: hf-internal-testing/...

[View in documentation](self-scheduled-flash-attn-caller.yml_docs.md)

### `setup_values`

Occurrences: 5

Context: ...    - name: Setup         run: |           mkdir "setup_values"           echo "${{ inputs.prev_workflow_run_id ...

[View in documentation](self-scheduled-flash-attn-caller.yml_docs.md)

### `slack_report_channel`

Occurrences: 1

Context: ...led.yml     with:       job: run_models_gpu       slack_report_channel: "#transformers-ci-flash-attn"       docker: hugg...

[View in documentation](self-scheduled-flash-attn-caller.yml_docs.md)

### `transformers_flash_attn_ci`

Occurrences: 1

Context: ...: "a10"       report_repo_id: hf-internal-testing/transformers_flash_attn_ci       commit_sha: ${{ github.sha }}       pytest_...

[View in documentation](self-scheduled-flash-attn-caller.yml_docs.md)

### `workflow_dispatch`

Occurrences: 1

Context: ...    branches:       - run_nvidia_ci_flash_attn*   workflow_dispatch:     inputs:       prev_workflow_run_id:         ...

[View in documentation](self-scheduled-flash-attn-caller.yml_docs.md)

