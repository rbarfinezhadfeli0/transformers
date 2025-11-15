# Keywords: self-nightly-caller.yml

**File**: `.github/workflows/self-nightly-caller.yml`
**Keywords extracted**: 15

---

## Keyword Index

### `build_nightly_torch_ci_images`

Occurrences: 2

Context: ...un_id: ""     other_workflow_run_id: ""   jobs:   build_nightly_torch_ci_images:     name: Build CI Docker Images with nightly to...

[View in documentation](self-nightly-caller.yml_docs.md)

### `ci_event`

Occurrences: 1

Context: ...e/transformers-all-latest-torch-nightly-gpu       ci_event: Nightly CI       runner_type: "a10"       report...

[View in documentation](self-nightly-caller.yml_docs.md)

### `commit_sha`

Occurrences: 1

Context: ...ng/transformers_daily_ci_with_torch_nightly       commit_sha: ${{ github.event.workflow_run.head_sha || github...

[View in documentation](self-nightly-caller.yml_docs.md)

### `head_sha`

Occurrences: 1

Context: ...y       commit_sha: ${{ github.event.workflow_run.head_sha || github.sha }}     secrets: inherit ...

[View in documentation](self-nightly-caller.yml_docs.md)

### `other_workflow_run_id`

Occurrences: 4

Context: ...are against env:     prev_workflow_run_id: ""     other_workflow_run_id: ""   jobs:   build_nightly_torch_ci_images:     ...

[View in documentation](self-nightly-caller.yml_docs.md)

### `prev_workflow_run_id`

Occurrences: 4

Context: ... target workflow runs to compare against env:     prev_workflow_run_id: ""     other_workflow_run_id: ""   jobs:   build...

[View in documentation](self-nightly-caller.yml_docs.md)

### `report_repo_id`

Occurrences: 1

Context: ..._event: Nightly CI       runner_type: "a10"       report_repo_id: hf-internal-testing/transformers_daily_ci_with_t...

[View in documentation](self-nightly-caller.yml_docs.md)

### `repository_dispatch`

Occurrences: 1

Context: ...name: Nvidia CI with nightly torch  on:   repository_dispatch:   # triggered when the daily scheduled Nvidia CI...

[View in documentation](self-nightly-caller.yml_docs.md)

### `run_ci_with_nightly_torch`

Occurrences: 1

Context: ... types: [completed]   push:     branches:       - run_ci_with_nightly_torch*  # Used for `push` to easily modify the target w...

[View in documentation](self-nightly-caller.yml_docs.md)

### `run_models_gpu`

Occurrences: 1

Context: ...workflows/self-scheduled.yml     with:       job: run_models_gpu       slack_report_channel: "#transformers-ci-pas...

[View in documentation](self-nightly-caller.yml_docs.md)

### `runner_type`

Occurrences: 1

Context: ...orch-nightly-gpu       ci_event: Nightly CI       runner_type: "a10"       report_repo_id: hf-internal-testing/...

[View in documentation](self-nightly-caller.yml_docs.md)

### `setup_values`

Occurrences: 5

Context: ...    - name: Setup         run: |           mkdir "setup_values"           echo "${{ inputs.prev_workflow_run_id ...

[View in documentation](self-nightly-caller.yml_docs.md)

### `slack_report_channel`

Occurrences: 1

Context: ...led.yml     with:       job: run_models_gpu       slack_report_channel: "#transformers-ci-past-future"       docker: hug...

[View in documentation](self-nightly-caller.yml_docs.md)

### `transformers_daily_ci_with_torch_nightly`

Occurrences: 1

Context: ...: "a10"       report_repo_id: hf-internal-testing/transformers_daily_ci_with_torch_nightly       commit_sha: ${{ github.event.workflow_run.h...

[View in documentation](self-nightly-caller.yml_docs.md)

### `workflow_run`

Occurrences: 2

Context: ...is way, we can compare the results more easily.   workflow_run:     workflows: ["Nvidia CI"]     branches: ["mai...

[View in documentation](self-nightly-caller.yml_docs.md)

