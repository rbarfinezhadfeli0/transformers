# Keywords: doctests.yml

**File**: `.github/workflows/doctests.yml`
**Keywords extracted**: 13

---

## Keyword Index

### `call_doctest_job`

Occurrences: 2

Context: ...lits ${{ env.NUM_SLICES }})" >> $GITHUB_OUTPUT    call_doctest_job:     name: "Call doctest jobs"     needs: setup  ...

[View in documentation](doctests.yml_docs.md)

### `doc_test_results`

Occurrences: 2

Context: .../upload-artifact@v4         with:           name: doc_test_results           path: doc_test_results ...

[View in documentation](doctests.yml_docs.md)

### `doctest_job`

Occurrences: 2

Context: ...:       max-parallel: 1  # 1 split at a time (in `doctest_job.yml`, we set `8` to run 8 jobs at the same time) ...

[View in documentation](doctests.yml_docs.md)

### `job_splits`

Occurrences: 5

Context: ....cache/huggingface:/mnt/cache/     outputs:       job_splits: ${{ steps.set-matrix.outputs.job_splits }}      ...

[View in documentation](doctests.yml_docs.md)

### `notification_service_doc_tests`

Occurrences: 1

Context: ...     pip install slack_sdk           python utils/notification_service_doc_tests.py        - name: "Upload results"         if: ${...

[View in documentation](doctests.yml_docs.md)

### `num_splits`

Occurrences: 2

Context: ... utils/split_doctest_jobs.py --only_return_keys --num_splits ${{ env.NUM_SLICES }}        - id: set-matrix    ...

[View in documentation](doctests.yml_docs.md)

### `only_return_keys`

Occurrences: 2

Context: ...y           python3 utils/split_doctest_jobs.py --only_return_keys --num_splits ${{ env.NUM_SLICES }}        - id: s...

[View in documentation](doctests.yml_docs.md)

### `repository_dispatch`

Occurrences: 1

Context: ... on:   push:     branches:       - run_doctest*   repository_dispatch:   schedule:     - cron: "17 2 * * *"  env:   NUM...

[View in documentation](doctests.yml_docs.md)

### `run_doctest`

Occurrences: 1

Context: ...name: Doctests  on:   push:     branches:       - run_doctest*   repository_dispatch:   schedule:     - cron: "...

[View in documentation](doctests.yml_docs.md)

### `send_results`

Occurrences: 1

Context: ...son(matrix.split_keys) }}     secrets: inherit    send_results:     name: Send results to webhook     runs-on: u...

[View in documentation](doctests.yml_docs.md)

### `slack_sdk`

Occurrences: 1

Context: ...AILY_DOCS }}         run: |           pip install slack_sdk           python utils/notification_service_doc_t...

[View in documentation](doctests.yml_docs.md)

### `split_doctest_jobs`

Occurrences: 4

Context: ...ansformers         run: |           python3 utils/split_doctest_jobs.py           python3 utils/split_doctest_jobs.py ...

[View in documentation](doctests.yml_docs.md)

### `split_keys`

Occurrences: 7

Context: ... ${{ steps.set-matrix.outputs.job_splits }}       split_keys: ${{ steps.set-matrix.outputs.split_keys }}     s...

[View in documentation](doctests.yml_docs.md)

