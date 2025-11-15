# Keywords: new_model_pr_merged_notification.yml

**File**: `.github/workflows/new_model_pr_merged_notification.yml`
**Keywords extracted**: 6

---

## Keyword Index

### `diff_with_last_commit`

Occurrences: 1

Context: ...s import get_new_model; new_model = get_new_model(diff_with_last_commit=True); print(new_model)' | tee output.txt        ...

[View in documentation](new_model_pr_merged_notification.yml_docs.md)

### `get_new_model`

Occurrences: 2

Context: ...   python -c 'from utils.pr_slow_ci_models import get_new_model; new_model = get_new_model(diff_with_last_commit=...

[View in documentation](new_model_pr_merged_notification.yml_docs.md)

### `new_model`

Occurrences: 2

Context: ...rom utils.pr_slow_ci_models import get_new_model; new_model = get_new_model(diff_with_last_commit=True); prin...

[View in documentation](new_model_pr_merged_notification.yml_docs.md)

### `notify_new_model`

Occurrences: 1

Context: ...- 'src/transformers/models/*/modeling_*'  jobs:   notify_new_model:     name: Notify new model     runs-on: ubuntu-2...

[View in documentation](new_model_pr_merged_notification.yml_docs.md)

### `plain_text`

Occurrences: 1

Context: ...           "text": {                     "type": "plain_text",                     "text": "New model!",      ...

[View in documentation](new_model_pr_merged_notification.yml_docs.md)

### `pr_slow_ci_models`

Occurrences: 1

Context: ...install gitpython           python -c 'from utils.pr_slow_ci_models import get_new_model; new_model = get_new_model(d...

[View in documentation](new_model_pr_merged_notification.yml_docs.md)

