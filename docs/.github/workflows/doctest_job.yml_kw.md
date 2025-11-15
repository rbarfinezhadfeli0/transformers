# Keywords: doctest_job.yml

**File**: `.github/workflows/doctest_job.yml`
**Keywords extracted**: 9

---

## Keyword Index

### `doc_tests`

Occurrences: 4

Context: ...Json(inputs.job_splits)[matrix.split_keys]) }}" > doc_tests.txt           cat doc_tests.txt        - name: Se...

[View in documentation](doctest_job.yml_docs.md)

### `doc_tests_gpu_`

Occurrences: 3

Context: ...txt           python3 -m pytest -v --make-reports doc_tests_gpu_${{ env.split_keys }} --doctest-modules $(cat doc_...

[View in documentation](doctest_job.yml_docs.md)

### `doc_tests_gpu_test_reports_`

Occurrences: 2

Context: ...txt        - name: "Test suite reports artifacts: doc_tests_gpu_test_reports_${{ env.split_keys }}"         if: ${{ always() }}...

[View in documentation](doctest_job.yml_docs.md)

### `failures_short`

Occurrences: 1

Context: ...rmers/reports/doc_tests_gpu_${{ env.split_keys }}/failures_short.txt        - name: "Test suite reports artifacts:...

[View in documentation](doctest_job.yml_docs.md)

### `job_splits`

Occurrences: 2

Context: ...ctest job  on:   workflow_call:     inputs:       job_splits:         required: true         type: string     ...

[View in documentation](doctest_job.yml_docs.md)

### `print_env`

Occurrences: 1

Context: ...ansformers         run: |           python3 utils/print_env.py        - name: Show installed libraries and th...

[View in documentation](doctest_job.yml_docs.md)

### `run_doctests`

Occurrences: 1

Context: ...DS: 16   TF_FORCE_GPU_ALLOW_GROWTH: true  jobs:   run_doctests:     name: " "     strategy:       max-parallel: ...

[View in documentation](doctest_job.yml_docs.md)

### `split_keys`

Occurrences: 18

Context: ...        required: true         type: string       split_keys:         required: true         type: string  env...

[View in documentation](doctest_job.yml_docs.md)

### `workflow_call`

Occurrences: 1

Context: ...name: Doctest job  on:   workflow_call:     inputs:       job_splits:         required: ...

[View in documentation](doctest_job.yml_docs.md)

