# Keywords: check_tiny_models.yml

**File**: `.github/workflows/check_tiny_models.yml`
**Keywords extracted**: 18

---

## Keyword Index

### `GitHub`

Occurrences: 1

Context: ...         path: tiny_local_models/reports        # GitHub-hosted runners have 2-core CPUs       - name: Run...

[View in documentation](check_tiny_models.yml_docs.md)

### `check_tiny_models`

Occurrences: 2

Context: ...ck Tiny Models  on:   push:     branches:       - check_tiny_models*   repository_dispatch:   schedule:     - cron: "...

[View in documentation](check_tiny_models.yml_docs.md)

### `create_dummy_models`

Occurrences: 1

Context: ...s (locally)         run: |           python utils/create_dummy_models.py tiny_local_models --all --num_workers 2       ...

[View in documentation](check_tiny_models.yml_docs.md)

### `is_pipeline_test`

Occurrences: 1

Context: ...rA --make-reports=tests_pipelines tests/models -m is_pipeline_test -k "test_pipeline_" | tee tests_output.txt       ...

[View in documentation](check_tiny_models.yml_docs.md)

### `num_workers`

Occurrences: 2

Context: .../create_dummy_models.py tiny_local_models --all --num_workers 2        - name: Local tiny model reports artifac...

[View in documentation](check_tiny_models.yml_docs.md)

### `repository_dispatch`

Occurrences: 1

Context: ... push:     branches:       - check_tiny_models*   repository_dispatch:   schedule:     - cron: "0 2 * * *"  env:   TOKE...

[View in documentation](check_tiny_models.yml_docs.md)

### `simple_failed_report`

Occurrences: 1

Context: ...ilure report         run: cat tiny_models/reports/simple_failed_report.txt        - name: Summary report         run: ca...

[View in documentation](check_tiny_models.yml_docs.md)

### `tensorflow_probability`

Occurrences: 1

Context: ...h,vision,timm,video,tf-cpu]           pip install tensorflow_probability           python -m pip install -U 'natten<0.15.0...

[View in documentation](check_tiny_models.yml_docs.md)

### `test_pipeline_`

Occurrences: 1

Context: ...ts_pipelines tests/models -m is_pipeline_test -k "test_pipeline_" | tee tests_output.txt        - name: Test suite...

[View in documentation](check_tiny_models.yml_docs.md)

### `tests_output`

Occurrences: 1

Context: ...els -m is_pipeline_test -k "test_pipeline_" | tee tests_output.txt        - name: Test suite reports artifacts  ...

[View in documentation](check_tiny_models.yml_docs.md)

### `tests_pipelines`

Occurrences: 2

Context: ...tart=0 -n 2 --dist=loadfile -s -rA --make-reports=tests_pipelines tests/models -m is_pipeline_test -k "test_pipelin...

[View in documentation](check_tiny_models.yml_docs.md)

### `tiny_local_model_creation_reports`

Occurrences: 2

Context: .../upload-artifact@v4         with:           name: tiny_local_model_creation_reports           path: tiny_local_models/reports        ...

[View in documentation](check_tiny_models.yml_docs.md)

### `tiny_local_models`

Occurrences: 3

Context: ...: |           python utils/create_dummy_models.py tiny_local_models --all --num_workers 2        - name: Local tiny m...

[View in documentation](check_tiny_models.yml_docs.md)

### `tiny_model_creation_report`

Occurrences: 1

Context: ... Full report         run: cat tiny_models/reports/tiny_model_creation_report.json        - name: Failure report         run: c...

[View in documentation](check_tiny_models.yml_docs.md)

### `tiny_model_creation_reports`

Occurrences: 1

Context: .../upload-artifact@v4         with:           name: tiny_model_creation_reports           path: tiny_models/reports ...

[View in documentation](check_tiny_models.yml_docs.md)

### `tiny_model_summary`

Occurrences: 1

Context: ...mmary report         run: cat tiny_models/reports/tiny_model_summary.json        - name: New tiny model creation repor...

[View in documentation](check_tiny_models.yml_docs.md)

### `tiny_models`

Occurrences: 4

Context: ...ers 2        - name: Full report         run: cat tiny_models/reports/tiny_model_creation_report.json        - ...

[View in documentation](check_tiny_models.yml_docs.md)

### `update_tiny_models`

Occurrences: 1

Context: ...itecture(s)         run: |           python utils/update_tiny_models.py --num_workers 2        - name: Full report    ...

[View in documentation](check_tiny_models.yml_docs.md)

