# Keywords: push-important-models.yml

**File**: `.github/workflows/push-important-models.yml`
**Keywords extracted**: 25

---

## Keyword Index

### `any_changed`

Occurrences: 2

Context: ...eredFiles.join(' '));             core.setOutput('any_changed', filteredFiles.length > 0 ? 'true' : 'false');  ...

[View in documentation](push-important-models.yml_docs.md)

### `cache_utils`

Occurrences: 1

Context: ...    'modeling_attn_mask_utils.py',               'cache_utils.py',               'masking_utils.py',           ...

[View in documentation](push-important-models.yml_docs.md)

### `changed_files`

Occurrences: 4

Context: ...      );                          core.setOutput('changed_files', filteredFiles.join(' '));             core.setO...

[View in documentation](push-important-models.yml_docs.md)

### `changed_files_str`

Occurrences: 3

Context: ...he changed files from the previous step           changed_files_str = os.environ.get('CHANGED_FILES', '')           c...

[View in documentation](push-important-models.yml_docs.md)

### `ci_event`

Occurrences: 1

Context: ...face/transformers-all-latest-gpu:flash-attn       ci_event: push       report_repo_id: hf-internal-testing/t...

[View in documentation](push-important-models.yml_docs.md)

### `commit_sha`

Occurrences: 1

Context: ...d: hf-internal-testing/transformers_ci_push       commit_sha: ${{ github.sha }}       subdirs: ${{ needs.get_m...

[View in documentation](push-important-models.yml_docs.md)

### `get_modified_models`

Occurrences: 5

Context: ...A10)  on:   push:     branches: [ main ]  jobs:   get_modified_models:     name: "Get all modified files"     runs-on: ...

[View in documentation](push-important-models.yml_docs.md)

### `important_files`

Occurrences: 1

Context: ...# Import the important models list           from important_files import IMPORTANT_MODELS                      prin...

[View in documentation](push-important-models.yml_docs.md)

### `masking_utils`

Occurrences: 1

Context: ...',               'cache_utils.py',               'masking_utils.py',               'pytorch_utils.py'           ]...

[View in documentation](push-important-models.yml_docs.md)

### `matrix_json`

Occurrences: 3

Context: ...                    if result_list:               matrix_json = json.dumps(result_list)               print(f"m...

[View in documentation](push-important-models.yml_docs.md)

### `model_dir`

Occurrences: 4

Context: ...  if '/' in remaining_path:                       model_dir = remaining_path.split('/')[0]                   ...

[View in documentation](push-important-models.yml_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...odeling_flash_attention_utils.py',               'modeling_attn_mask_utils.py',               'cache_utils.py',             ...

[View in documentation](push-important-models.yml_docs.md)

### `modeling_flash_attention_utils`

Occurrences: 1

Context: ...        'modeling_rope_utils.py',                'modeling_flash_attention_utils.py',               'modeling_attn_mask_utils.py',...

[View in documentation](push-important-models.yml_docs.md)

### `modeling_rope_utils`

Occurrences: 1

Context: ...              'modeling_utils.py',               'modeling_rope_utils.py',                'modeling_flash_attention_uti...

[View in documentation](push-important-models.yml_docs.md)

### `modeling_utils`

Occurrences: 1

Context: ...      transformers_utils_files = [               'modeling_utils.py',               'modeling_rope_utils.py',     ...

[View in documentation](push-important-models.yml_docs.md)

### `python_files`

Occurrences: 3

Context: ...          # Filter to only Python files           python_files = [f for f in changed_files if f.endswith('.py')]...

[View in documentation](push-important-models.yml_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...               'masking_utils.py',               'pytorch_utils.py'           ]                      # Single loo...

[View in documentation](push-important-models.yml_docs.md)

### `remaining_path`

Occurrences: 3

Context: ...th('src/transformers/models/'):                   remaining_path = file[len('src/transformers/models/'):]         ...

[View in documentation](push-important-models.yml_docs.md)

### `report_repo_id`

Occurrences: 1

Context: ...-latest-gpu:flash-attn       ci_event: push       report_repo_id: hf-internal-testing/transformers_ci_push       c...

[View in documentation](push-important-models.yml_docs.md)

### `result_list`

Occurrences: 4

Context: ...onvert to sorted list and create matrix           result_list = sorted(list(result_models))           print(f"F...

[View in documentation](push-important-models.yml_docs.md)

### `result_models`

Occurrences: 4

Context: ...es changed: {python_files}")                      result_models = set()                      # Specific files tha...

[View in documentation](push-important-models.yml_docs.md)

### `run_models_gpu`

Occurrences: 1

Context: ...odels.outputs.matrix != '[]'     with:       job: run_models_gpu       slack_report_channel: "#transformers-ci-pus...

[View in documentation](push-important-models.yml_docs.md)

### `slack_report_channel`

Occurrences: 1

Context: ...!= '[]'     with:       job: run_models_gpu       slack_report_channel: "#transformers-ci-push"       docker: huggingfac...

[View in documentation](push-important-models.yml_docs.md)

### `transformers_ci_push`

Occurrences: 1

Context: ...t: push       report_repo_id: hf-internal-testing/transformers_ci_push       commit_sha: ${{ github.sha }}       subdirs...

[View in documentation](push-important-models.yml_docs.md)

### `transformers_utils_files`

Occurrences: 2

Context: ... Specific files that trigger all models           transformers_utils_files = [               'modeling_utils.py',           ...

[View in documentation](push-important-models.yml_docs.md)

