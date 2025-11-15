# Keywords: slack-report.yml

**File**: `.github/workflows/slack-report.yml`
**Keywords extracted**: 22

---

## Keyword Index

### `ci_event`

Occurrences: 2

Context: ...        required: true         type: string       ci_event:         required: true         type: string     ...

[View in documentation](slack-report.yml_docs.md)

### `ci_results_`

Occurrences: 2

Context: .../upload-artifact@v4         with:           name: ci_results_${{ inputs.job }}           path: ci_results_${{ i...

[View in documentation](slack-report.yml_docs.md)

### `commit_sha`

Occurrences: 3

Context: ...        required: true         type: string       commit_sha:         required: false         type: string   e...

[View in documentation](slack-report.yml_docs.md)

### `event_name`

Occurrences: 2

Context: ... use the specified ref           ref: ${{ (github.event_name == 'issue_comment' || github.event_name == 'pull_...

[View in documentation](slack-report.yml_docs.md)

### `folder_slices`

Occurrences: 5

Context: ...        required: true         type: string       folder_slices:         required: true         type: string     ...

[View in documentation](slack-report.yml_docs.md)

### `head_commit`

Occurrences: 1

Context: ...run` events.           CI_TITLE: ${{ github.event.head_commit.message }}           CI_SHA: ${{ inputs.commit_sh...

[View in documentation](slack-report.yml_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...tpy string).         run: |           pip install huggingface_hub           pip install slack_sdk           pip sho...

[View in documentation](slack-report.yml_docs.md)

### `issue_comment`

Occurrences: 2

Context: ...kout to the `main` branch for untrusted triggers (issue_comment, pull_request_target), otherwise use the specifie...

[View in documentation](slack-report.yml_docs.md)

### `models_bert`

Occurrences: 1

Context: ...service.py` to change         # `models/bert` to `models_bert` is required, as the artifact names use `_` inste...

[View in documentation](slack-report.yml_docs.md)

### `notification_service`

Occurrences: 3

Context: ...outputs.matrix` as the argument. A processing in `notification_service.py` to change         # `models/bert` to `models_...

[View in documentation](slack-report.yml_docs.md)

### `other_workflow_run_id`

Occurrences: 2

Context: ..._ENV           fi            if [ -f setup_values/other_workflow_run_id.txt ]; then             echo "OTHER_WORKFLOW_RUN_...

[View in documentation](slack-report.yml_docs.md)

### `prev_workflow_run_id`

Occurrences: 2

Context: ...ues         run: |           if [ -f setup_values/prev_workflow_run_id.txt ]; then             echo "PREV_WORKFLOW_RUN_I...

[View in documentation](slack-report.yml_docs.md)

### `pull_request_target`

Occurrences: 2

Context: ...in` branch for untrusted triggers (issue_comment, pull_request_target), otherwise use the specified ref           ref: ...

[View in documentation](slack-report.yml_docs.md)

### `quantization_matrix`

Occurrences: 5

Context: ...        required: true         type: string       quantization_matrix:         required: true         type: string     ...

[View in documentation](slack-report.yml_docs.md)

### `report_repo_id`

Occurrences: 2

Context: ...        required: true         type: string       report_repo_id:         required: true         type: string     ...

[View in documentation](slack-report.yml_docs.md)

### `send_results`

Occurrences: 1

Context: ....TRANSFORMERS_CI_RESULTS_UPLOAD_TOKEN }}  jobs:   send_results:     name: Send results to webhook     runs-on: u...

[View in documentation](slack-report.yml_docs.md)

### `setup_status`

Occurrences: 5

Context: ...        required: true         type: string       setup_status:         required: true         type: string     ...

[View in documentation](slack-report.yml_docs.md)

### `setup_values`

Occurrences: 4

Context: ...ome setup values         run: |           if [ -f setup_values/prev_workflow_run_id.txt ]; then             echo...

[View in documentation](slack-report.yml_docs.md)

### `slack_report_channel`

Occurrences: 2

Context: ...        required: true         type: string       slack_report_channel:         required: true         type: string     ...

[View in documentation](slack-report.yml_docs.md)

### `slack_sdk`

Occurrences: 2

Context: ...pip install huggingface_hub           pip install slack_sdk           pip show slack_sdk           if [ "$qua...

[View in documentation](slack-report.yml_docs.md)

### `workflow_call`

Occurrences: 1

Context: ...name: CI slack report  on:   workflow_call:     inputs:       job:         required: true   ...

[View in documentation](slack-report.yml_docs.md)

### `workflow_run`

Occurrences: 1

Context: ...This `CI_TITLE` would be empty for `schedule` or `workflow_run` events.           CI_TITLE: ${{ github.event.hea...

[View in documentation](slack-report.yml_docs.md)

