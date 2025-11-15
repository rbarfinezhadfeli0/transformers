# Keywords: collated-reports.yml

**File**: `.github/workflows/collated-reports.yml`
**Keywords extracted**: 6

---

## Keyword Index

### `collated_reports`

Occurrences: 2

Context: ...     required: true         type: string  jobs:   collated_reports:     name: Collated reports     runs-on: ubuntu-2...

[View in documentation](collated-reports.yml_docs.md)

### `gpu_name`

Occurrences: 2

Context: ...        required: true         type: string       gpu_name:         description: Name of the GPU used for th...

[View in documentation](collated-reports.yml_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...OAD_TOKEN }}         run: |           pip install huggingface_hub           python3 utils/collated_reports.py      ...

[View in documentation](collated-reports.yml_docs.md)

### `machine_type`

Occurrences: 2

Context: ...        required: true         type: string       machine_type:         required: true         type: string     ...

[View in documentation](collated-reports.yml_docs.md)

### `report_repo_id`

Occurrences: 2

Context: ...        required: true         type: string       report_repo_id:         required: true         type: string     ...

[View in documentation](collated-reports.yml_docs.md)

### `workflow_call`

Occurrences: 1

Context: ...name: CI collated reports  on:   workflow_call:     inputs:       job:         required: true   ...

[View in documentation](collated-reports.yml_docs.md)

