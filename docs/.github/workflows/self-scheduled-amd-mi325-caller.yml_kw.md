# Keywords: self-scheduled-amd-mi325-caller.yml

**File**: `.github/workflows/self-scheduled-amd-mi325-caller.yml`
**Keywords extracted**: 14

---

## Keyword Index

### `DeepSpeed`

Occurrences: 1

Context: ...s     secrets: inherit    deepspeed-ci:     name: DeepSpeed CI     uses: huggingface/hf-workflows/.github/wor...

[View in documentation](self-scheduled-amd-mi325-caller.yml_docs.md)

### `ci_event`

Occurrences: 4

Context: ...r: huggingface/transformers-pytorch-amd-gpu       ci_event: Scheduled CI (AMD) - mi325       report_repo_id:...

[View in documentation](self-scheduled-amd-mi325-caller.yml_docs.md)

### `env_file`

Occurrences: 4

Context: ..._repo_id: optimum-amd/transformers_daily_ci       env_file: /etc/podinfo/gha-gpu-isolation-settings     secr...

[View in documentation](self-scheduled-amd-mi325-caller.yml_docs.md)

### `report_repo_id`

Occurrences: 4

Context: ...       ci_event: Scheduled CI (AMD) - mi325       report_repo_id: optimum-amd/transformers_daily_ci       env_file...

[View in documentation](self-scheduled-amd-mi325-caller.yml_docs.md)

### `run_amd_scheduled_ci_caller`

Occurrences: 1

Context: ... types: [completed]   push:     branches:       - run_amd_scheduled_ci_caller*  jobs:   model-ci:     name: Model CI     uses: ...

[View in documentation](self-scheduled-amd-mi325-caller.yml_docs.md)

### `run_examples_gpu`

Occurrences: 1

Context: ...uled_arc_scale_set.yaml@main     with:       job: run_examples_gpu       slack_report_channel: "#amd-hf-ci"       ru...

[View in documentation](self-scheduled-amd-mi325-caller.yml_docs.md)

### `run_models_gpu`

Occurrences: 1

Context: ...uled_arc_scale_set.yaml@main     with:       job: run_models_gpu       slack_report_channel: "#amd-hf-ci"       ru...

[View in documentation](self-scheduled-amd-mi325-caller.yml_docs.md)

### `run_pipelines_torch_gpu`

Occurrences: 1

Context: ...uled_arc_scale_set.yaml@main     with:       job: run_pipelines_torch_gpu       slack_report_channel: "#amd-hf-ci"       ru...

[View in documentation](self-scheduled-amd-mi325-caller.yml_docs.md)

### `run_torch_cuda_extensions_gpu`

Occurrences: 1

Context: ...uled_arc_scale_set.yaml@main     with:       job: run_torch_cuda_extensions_gpu       slack_report_channel: "#amd-hf-ci"       ru...

[View in documentation](self-scheduled-amd-mi325-caller.yml_docs.md)

### `runner_group`

Occurrences: 4

Context: ...pu       slack_report_channel: "#amd-hf-ci"       runner_group: amd-mi325       docker: huggingface/transformers...

[View in documentation](self-scheduled-amd-mi325-caller.yml_docs.md)

### `slack_report_channel`

Occurrences: 4

Context: ...ml@main     with:       job: run_models_gpu       slack_report_channel: "#amd-hf-ci"       runner_group: amd-mi325      ...

[View in documentation](self-scheduled-amd-mi325-caller.yml_docs.md)

### `transformers_amd_ci_scheduled_arc_scale_set`

Occurrences: 5

Context: ...l i.e. huggingface/hf-workflows/.github/workflows/transformers_amd_ci_scheduled_arc_scale_set.yaml # For example, 1gpu scale set: amd-mi325-ci-...

[View in documentation](self-scheduled-amd-mi325-caller.yml_docs.md)

### `transformers_daily_ci`

Occurrences: 4

Context: ...I (AMD) - mi325       report_repo_id: optimum-amd/transformers_daily_ci       env_file: /etc/podinfo/gha-gpu-isolation-se...

[View in documentation](self-scheduled-amd-mi325-caller.yml_docs.md)

### `workflow_run`

Occurrences: 1

Context: ...         2gpu scale set: amd-mi325-ci-2gpu  on:   workflow_run:     workflows: ["Self-hosted runner (AMD schedul...

[View in documentation](self-scheduled-amd-mi325-caller.yml_docs.md)

