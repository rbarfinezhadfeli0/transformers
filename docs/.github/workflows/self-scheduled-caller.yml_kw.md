# Keywords: self-scheduled-caller.yml

**File**: `.github/workflows/self-scheduled-caller.yml`
**Keywords extracted**: 20

---

## Keyword Index

### `DeepSpeed`

Occurrences: 1

Context: ...}     secrets: inherit    deepspeed-ci:     name: DeepSpeed CI     uses: ./.github/workflows/self-scheduled.y...

[View in documentation](self-scheduled-caller.yml_docs.md)

### `ci_event`

Occurrences: 7

Context: ...er: huggingface/transformers-all-latest-gpu       ci_event: Daily CI       runner_type: "a10"       report_r...

[View in documentation](self-scheduled-caller.yml_docs.md)

### `commit_sha`

Occurrences: 7

Context: ...: hf-internal-testing/transformers_daily_ci       commit_sha: ${{ github.sha }}     secrets: inherit    torch-...

[View in documentation](self-scheduled-caller.yml_docs.md)

### `other_workflow_run_id`

Occurrences: 7

Context: ...        required: false         default: ""       other_workflow_run_id:         description: 'other workflow run id to c...

[View in documentation](self-scheduled-caller.yml_docs.md)

### `prev_workflow_run_id`

Occurrences: 7

Context: ...nvidia_ci*   workflow_dispatch:     inputs:       prev_workflow_run_id:         description: 'previous workflow run id t...

[View in documentation](self-scheduled-caller.yml_docs.md)

### `report_repo_id`

Occurrences: 7

Context: ...ci_event: Daily CI       runner_type: "a10"       report_repo_id: hf-internal-testing/transformers_daily_ci       ...

[View in documentation](self-scheduled-caller.yml_docs.md)

### `repository_dispatch`

Occurrences: 1

Context: ...name: Nvidia CI  on:   repository_dispatch:   schedule:     - cron: "17 2 * * *"   push:    ...

[View in documentation](self-scheduled-caller.yml_docs.md)

### `run_examples_gpu`

Occurrences: 1

Context: ...workflows/self-scheduled.yml     with:       job: run_examples_gpu       slack_report_channel: "#transformers-ci-dai...

[View in documentation](self-scheduled-caller.yml_docs.md)

### `run_kernels_gpu`

Occurrences: 1

Context: ...workflows/self-scheduled.yml     with:       job: run_kernels_gpu       slack_report_channel: "#transformers-ci-dai...

[View in documentation](self-scheduled-caller.yml_docs.md)

### `run_models_gpu`

Occurrences: 1

Context: ...workflows/self-scheduled.yml     with:       job: run_models_gpu       slack_report_channel: "#transformers-ci-dai...

[View in documentation](self-scheduled-caller.yml_docs.md)

### `run_nvidia_ci`

Occurrences: 1

Context: ... cron: "17 2 * * *"   push:     branches:       - run_nvidia_ci*   workflow_dispatch:     inputs:       prev_work...

[View in documentation](self-scheduled-caller.yml_docs.md)

### `run_pipelines_torch_gpu`

Occurrences: 1

Context: ...workflows/self-scheduled.yml     with:       job: run_pipelines_torch_gpu       slack_report_channel: "#transformers-ci-dai...

[View in documentation](self-scheduled-caller.yml_docs.md)

### `run_quantization_torch_gpu`

Occurrences: 1

Context: ...workflows/self-scheduled.yml     with:       job: run_quantization_torch_gpu       slack_report_channel: "#transformers-ci-dai...

[View in documentation](self-scheduled-caller.yml_docs.md)

### `run_torch_cuda_extensions_gpu`

Occurrences: 1

Context: ...workflows/self-scheduled.yml     with:       job: run_torch_cuda_extensions_gpu       slack_report_channel: "#transformers-ci-dai...

[View in documentation](self-scheduled-caller.yml_docs.md)

### `run_trainer_and_fsdp_gpu`

Occurrences: 1

Context: ...workflows/self-scheduled.yml     with:       job: run_trainer_and_fsdp_gpu       slack_report_channel: "#transformers-ci-dai...

[View in documentation](self-scheduled-caller.yml_docs.md)

### `runner_type`

Occurrences: 2

Context: ...ers-all-latest-gpu       ci_event: Daily CI       runner_type: "a10"       report_repo_id: hf-internal-testing/...

[View in documentation](self-scheduled-caller.yml_docs.md)

### `setup_values`

Occurrences: 5

Context: ...orkflow_run_id }}         run: |           mkdir "setup_values"           echo "$prev_workflow_run_id" > "setup_...

[View in documentation](self-scheduled-caller.yml_docs.md)

### `slack_report_channel`

Occurrences: 7

Context: ...led.yml     with:       job: run_models_gpu       slack_report_channel: "#transformers-ci-daily-models"       docker: hu...

[View in documentation](self-scheduled-caller.yml_docs.md)

### `transformers_daily_ci`

Occurrences: 7

Context: ...: "a10"       report_repo_id: hf-internal-testing/transformers_daily_ci       commit_sha: ${{ github.sha }}     secrets: ...

[View in documentation](self-scheduled-caller.yml_docs.md)

### `workflow_dispatch`

Occurrences: 1

Context: ...*"   push:     branches:       - run_nvidia_ci*   workflow_dispatch:     inputs:       prev_workflow_run_id:         ...

[View in documentation](self-scheduled-caller.yml_docs.md)

