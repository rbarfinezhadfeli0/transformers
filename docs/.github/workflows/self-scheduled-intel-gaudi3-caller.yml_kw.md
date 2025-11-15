# Keywords: self-scheduled-intel-gaudi3-caller.yml

**File**: `.github/workflows/self-scheduled-intel-gaudi3-caller.yml`
**Keywords extracted**: 12

---

## Keyword Index

### `DeepSpeed`

Occurrences: 1

Context: ...      secrets: inherit    deepspeed-ci:     name: DeepSpeed CI     uses: ./.github/workflows/self-scheduled-i...

[View in documentation](self-scheduled-intel-gaudi3-caller.yml_docs.md)

### `ci_event`

Occurrences: 5

Context: ...udi.yml     with:       job: run_models_gpu       ci_event: Scheduled CI (Intel) - Gaudi3       runner_scale...

[View in documentation](self-scheduled-intel-gaudi3-caller.yml_docs.md)

### `report_repo_id`

Occurrences: 5

Context: ...nnel: "#transformers-ci-daily-intel-gaudi3"       report_repo_id: optimum-intel/transformers_daily_ci_intel_gaudi3...

[View in documentation](self-scheduled-intel-gaudi3-caller.yml_docs.md)

### `repository_dispatch`

Occurrences: 1

Context: ... runner (Intel Gaudi3 scheduled CI caller)  on:   repository_dispatch:   workflow_dispatch:   schedule:     - cron: "17...

[View in documentation](self-scheduled-intel-gaudi3-caller.yml_docs.md)

### `run_examples_gpu`

Occurrences: 1

Context: ...lf-scheduled-intel-gaudi.yml     with:       job: run_examples_gpu       ci_event: Scheduled CI (Intel) - Gaudi3    ...

[View in documentation](self-scheduled-intel-gaudi3-caller.yml_docs.md)

### `run_models_gpu`

Occurrences: 1

Context: ...lf-scheduled-intel-gaudi.yml     with:       job: run_models_gpu       ci_event: Scheduled CI (Intel) - Gaudi3    ...

[View in documentation](self-scheduled-intel-gaudi3-caller.yml_docs.md)

### `run_pipelines_torch_gpu`

Occurrences: 1

Context: ...lf-scheduled-intel-gaudi.yml     with:       job: run_pipelines_torch_gpu       ci_event: Scheduled CI (Intel) - Gaudi3    ...

[View in documentation](self-scheduled-intel-gaudi3-caller.yml_docs.md)

### `run_torch_cuda_extensions_gpu`

Occurrences: 1

Context: ...lf-scheduled-intel-gaudi.yml     with:       job: run_torch_cuda_extensions_gpu       ci_event: Scheduled CI (Intel) - Gaudi3    ...

[View in documentation](self-scheduled-intel-gaudi3-caller.yml_docs.md)

### `run_trainer_and_fsdp_gpu`

Occurrences: 1

Context: ...lf-scheduled-intel-gaudi.yml     with:       job: run_trainer_and_fsdp_gpu       ci_event: Scheduled CI (Intel) - Gaudi3    ...

[View in documentation](self-scheduled-intel-gaudi3-caller.yml_docs.md)

### `runner_scale_set`

Occurrences: 5

Context: ...    ci_event: Scheduled CI (Intel) - Gaudi3       runner_scale_set: itac-bm-emr-gaudi3-dell       slack_report_chann...

[View in documentation](self-scheduled-intel-gaudi3-caller.yml_docs.md)

### `slack_report_channel`

Occurrences: 5

Context: ...  runner_scale_set: itac-bm-emr-gaudi3-dell       slack_report_channel: "#transformers-ci-daily-intel-gaudi3"       repo...

[View in documentation](self-scheduled-intel-gaudi3-caller.yml_docs.md)

### `workflow_dispatch`

Occurrences: 1

Context: ...cheduled CI caller)  on:   repository_dispatch:   workflow_dispatch:   schedule:     - cron: "17 2 * * *"  jobs:   mo...

[View in documentation](self-scheduled-intel-gaudi3-caller.yml_docs.md)

