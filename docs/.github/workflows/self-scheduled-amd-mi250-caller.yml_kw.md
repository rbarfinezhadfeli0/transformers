# Keywords: self-scheduled-amd-mi250-caller.yml

**File**: `.github/workflows/self-scheduled-amd-mi250-caller.yml`
**Keywords extracted**: 12

---

## Keyword Index

### `DeepSpeed`

Occurrences: 1

Context: ...i     secrets: inherit    deepspeed-ci:     name: DeepSpeed CI     uses: huggingface/hf-workflows/.github/wor...

[View in documentation](self-scheduled-amd-mi250-caller.yml_docs.md)

### `ci_event`

Occurrences: 4

Context: ...r: huggingface/transformers-pytorch-amd-gpu       ci_event: Scheduled CI (AMD) - mi250       report_repo_id:...

[View in documentation](self-scheduled-amd-mi250-caller.yml_docs.md)

### `report_repo_id`

Occurrences: 4

Context: ...       ci_event: Scheduled CI (AMD) - mi250       report_repo_id: optimum-amd/transformers_daily_ci     secrets: i...

[View in documentation](self-scheduled-amd-mi250-caller.yml_docs.md)

### `run_amd_scheduled_ci_caller`

Occurrences: 1

Context: ... types: [completed]   push:     branches:       - run_amd_scheduled_ci_caller*  jobs:   model-ci:     name: Model CI     uses: ...

[View in documentation](self-scheduled-amd-mi250-caller.yml_docs.md)

### `run_examples_gpu`

Occurrences: 1

Context: ...s_amd_ci_scheduled.yaml@main     with:       job: run_examples_gpu       slack_report_channel: "#transformers-ci-dai...

[View in documentation](self-scheduled-amd-mi250-caller.yml_docs.md)

### `run_models_gpu`

Occurrences: 1

Context: ...s_amd_ci_scheduled.yaml@main     with:       job: run_models_gpu       slack_report_channel: "#transformers-ci-dai...

[View in documentation](self-scheduled-amd-mi250-caller.yml_docs.md)

### `run_pipelines_torch_gpu`

Occurrences: 1

Context: ...s_amd_ci_scheduled.yaml@main     with:       job: run_pipelines_torch_gpu       slack_report_channel: "#transformers-ci-dai...

[View in documentation](self-scheduled-amd-mi250-caller.yml_docs.md)

### `run_torch_cuda_extensions_gpu`

Occurrences: 1

Context: ...s_amd_ci_scheduled.yaml@main     with:       job: run_torch_cuda_extensions_gpu       slack_report_channel: "#transformers-ci-dai...

[View in documentation](self-scheduled-amd-mi250-caller.yml_docs.md)

### `slack_report_channel`

Occurrences: 4

Context: ...ml@main     with:       job: run_models_gpu       slack_report_channel: "#transformers-ci-daily-amd"       runner: mi250...

[View in documentation](self-scheduled-amd-mi250-caller.yml_docs.md)

### `transformers_amd_ci_scheduled`

Occurrences: 4

Context: ... uses: huggingface/hf-workflows/.github/workflows/transformers_amd_ci_scheduled.yaml@main     with:       job: run_models_gpu    ...

[View in documentation](self-scheduled-amd-mi250-caller.yml_docs.md)

### `transformers_daily_ci`

Occurrences: 4

Context: ...I (AMD) - mi250       report_repo_id: optimum-amd/transformers_daily_ci     secrets: inherit    torch-pipeline:     name:...

[View in documentation](self-scheduled-amd-mi250-caller.yml_docs.md)

### `workflow_run`

Occurrences: 1

Context: ...ted runner (AMD mi250 scheduled CI caller)  on:   workflow_run:     workflows: ["Self-hosted runner (AMD schedul...

[View in documentation](self-scheduled-amd-mi250-caller.yml_docs.md)

