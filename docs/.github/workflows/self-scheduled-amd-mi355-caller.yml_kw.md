# Keywords: self-scheduled-amd-mi355-caller.yml

**File**: `.github/workflows/self-scheduled-amd-mi355-caller.yml`
**Keywords extracted**: 12

---

## Keyword Index

### `DeepSpeed`

Occurrences: 1

Context: ...y     secrets: inherit    deepspeed-ci:     name: DeepSpeed CI     uses: huggingface/hf-workflows/.github/wor...

[View in documentation](self-scheduled-amd-mi355-caller.yml_docs.md)

### `ci_event`

Occurrences: 4

Context: ...r: huggingface/transformers-pytorch-amd-gpu       ci_event: Scheduled CI (AMD) - mi355       report_repo_id:...

[View in documentation](self-scheduled-amd-mi355-caller.yml_docs.md)

### `report_repo_id`

Occurrences: 4

Context: ...       ci_event: Scheduled CI (AMD) - mi355       report_repo_id: hf-transformers-bot/transformers-ci-dummy     se...

[View in documentation](self-scheduled-amd-mi355-caller.yml_docs.md)

### `run_amd_scheduled_ci_caller`

Occurrences: 1

Context: ... types: [completed]   push:     branches:       - run_amd_scheduled_ci_caller*  jobs:   model-ci:     name: Model CI     uses: ...

[View in documentation](self-scheduled-amd-mi355-caller.yml_docs.md)

### `run_examples_gpu`

Occurrences: 1

Context: ...uled_arc_scale_set.yaml@main     with:       job: run_examples_gpu       slack_report_channel: "#amd-hf-ci"       ru...

[View in documentation](self-scheduled-amd-mi355-caller.yml_docs.md)

### `run_models_gpu`

Occurrences: 1

Context: ...uled_arc_scale_set.yaml@main     with:       job: run_models_gpu       slack_report_channel: "#amd-hf-ci"       ru...

[View in documentation](self-scheduled-amd-mi355-caller.yml_docs.md)

### `run_pipelines_torch_gpu`

Occurrences: 1

Context: ...uled_arc_scale_set.yaml@main     with:       job: run_pipelines_torch_gpu       slack_report_channel: "#amd-hf-ci"       ru...

[View in documentation](self-scheduled-amd-mi355-caller.yml_docs.md)

### `run_torch_cuda_extensions_gpu`

Occurrences: 1

Context: ...ed_arc_scale_set.yaml@main     with:         job: run_torch_cuda_extensions_gpu       slack_report_channel: "#amd-hf-ci"       ru...

[View in documentation](self-scheduled-amd-mi355-caller.yml_docs.md)

### `runner_group`

Occurrences: 4

Context: ...pu       slack_report_channel: "#amd-hf-ci"       runner_group: hfc-amd-mi355       docker: huggingface/transfor...

[View in documentation](self-scheduled-amd-mi355-caller.yml_docs.md)

### `slack_report_channel`

Occurrences: 4

Context: ...ml@main     with:       job: run_models_gpu       slack_report_channel: "#amd-hf-ci"       runner_group: hfc-amd-mi355  ...

[View in documentation](self-scheduled-amd-mi355-caller.yml_docs.md)

### `transformers_amd_ci_scheduled_arc_scale_set`

Occurrences: 5

Context: ...l i.e. huggingface/hf-workflows/.github/workflows/transformers_amd_ci_scheduled_arc_scale_set.yaml # For example, 1gpu : amd-mi355-ci-1gpu #   ...

[View in documentation](self-scheduled-amd-mi355-caller.yml_docs.md)

### `workflow_run`

Occurrences: 1

Context: ...u #              2gpu : amd-mi355-ci-2gpu   on:   workflow_run:     workflows: ["Self-hosted runner (AMD schedul...

[View in documentation](self-scheduled-amd-mi355-caller.yml_docs.md)

