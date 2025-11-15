# Keywords: check_failed_tests.yml

**File**: `.github/workflows/check_failed_tests.yml`
**Keywords extracted**: 39

---

## Keyword Index

### `GitHub`

Occurrences: 2

Context: ...n`) of the `merge_commit` (dynamically created by GitHub). In this case, the goal is to       # see if a r...

[View in documentation](check_failed_tests.yml_docs.md)

### `check_bad_commit`

Occurrences: 1

Context: ... ${{ matrix.run_idx }}         run: python3 utils/check_bad_commit.py --start_commit "$START_SHA" --end_commit "$END...

[View in documentation](check_failed_tests.yml_docs.md)

### `check_failed_tests`

Occurrences: 1

Context: ...comment-ci.yml -> self-scheduled.yml -> this one (check_failed_tests.yml),       # and `self-comment-ci.yml` needs fur...

[View in documentation](check_failed_tests.yml_docs.md)

### `check_file`

Occurrences: 2

Context: ...large-cache     outputs:       process: ${{ steps.check_file.outputs.process }}     container:       image: ${...

[View in documentation](check_failed_tests.yml_docs.md)

### `check_new_failures`

Occurrences: 3

Context: ...ROWTH: true   CUDA_VISIBLE_DEVICES: 0,1   jobs:   check_new_failures:     name: "Find commits for new failing tests"  ...

[View in documentation](check_failed_tests.yml_docs.md)

### `ci_event`

Occurrences: 6

Context: ...        required: true         type: string       ci_event:         required: true         type: string     ...

[View in documentation](check_failed_tests.yml_docs.md)

### `ci_results_`

Occurrences: 8

Context: ...ownload-artifact@v4         with:           name: ci_results_${{ inputs.job }}           path: /transformers/ci...

[View in documentation](check_failed_tests.yml_docs.md)

### `commit_sha`

Occurrences: 13

Context: ...        required: true         type: string       commit_sha:         required: false         type: string    ...

[View in documentation](check_failed_tests.yml_docs.md)

### `end_commit`

Occurrences: 1

Context: ...check_bad_commit.py --start_commit "$START_SHA" --end_commit "$END_SHA" --file "ci_results_${job}/new_failures...

[View in documentation](check_failed_tests.yml_docs.md)

### `get_last_daily_ci_run_commit`

Occurrences: 2

Context: ... -c 'import os; from get_previous_daily_ci import get_last_daily_ci_run_commit; commit=get_last_daily_ci_run_commit(token=os.env...

[View in documentation](check_failed_tests.yml_docs.md)

### `get_previous_daily_ci`

Occurrences: 1

Context: ...TOKEN="$ACCESS_TOKEN" python3 -c 'import os; from get_previous_daily_ci import get_last_daily_ci_run_commit; commit=get_l...

[View in documentation](check_failed_tests.yml_docs.md)

### `issue_comment`

Occurrences: 1

Context: ...       # However, for workflow runs triggered by `issue_comment` (for pull requests), we want to check against th...

[View in documentation](check_failed_tests.yml_docs.md)

### `job_to_test_map`

Occurrences: 2

Context: ...("utils"); from utils.notification_service import job_to_test_map; ci_event = os.environ["ci_event"]; job = os.envi...

[View in documentation](check_failed_tests.yml_docs.md)

### `merge_commit`

Occurrences: 4

Context: ...ber }}             });              const { data: merge_commit }  = await github.rest.repos.getCommit({         ...

[View in documentation](check_failed_tests.yml_docs.md)

### `merge_commit_base_sha`

Occurrences: 4

Context: ...}}',             });              core.setOutput('merge_commit_base_sha', merge_commit.parents[0].sha);        # Usually,...

[View in documentation](check_failed_tests.yml_docs.md)

### `new_failures`

Occurrences: 4

Context: ...      run: |           if [ -f "ci_results_${job}/new_failures.json" ]; then             echo "\`ci_results_${jo...

[View in documentation](check_failed_tests.yml_docs.md)

### `new_failures_with_bad_commit`

Occurrences: 5

Context: ...{job}/new_failures_with_bad_commit_${job}_1.json" new_failures_with_bad_commit.json        - name: Update clone         working-...

[View in documentation](check_failed_tests.yml_docs.md)

### `new_failures_with_bad_commit_`

Occurrences: 11

Context: ..._results_${job}/new_failures.json" --output_file "new_failures_with_bad_commit_${job}_${run_idx}.json"        - name: Show result...

[View in documentation](check_failed_tests.yml_docs.md)

### `notification_service`

Occurrences: 1

Context: ...; import os; sys.path.append("utils"); from utils.notification_service import job_to_test_map; ci_event = os.environ["ci...

[View in documentation](check_failed_tests.yml_docs.md)

### `output_file`

Occurrences: 1

Context: ...A" --file "ci_results_${job}/new_failures.json" --output_file "new_failures_with_bad_commit_${job}_${run_idx}.j...

[View in documentation](check_failed_tests.yml_docs.md)

### `plain_text`

Occurrences: 1

Context: ...           "text": {                     "type": "plain_text",                     "text": "${{ env.title }}" ...

[View in documentation](check_failed_tests.yml_docs.md)

### `pr_info`

Occurrences: 2

Context: ...mmit created by Github) if it is a PR         id: pr_info         if: ${{ env.process == 'true' && inputs.p...

[View in documentation](check_failed_tests.yml_docs.md)

### `pr_number`

Occurrences: 5

Context: ...       required: false         type: string       pr_number:         required: false         type: string    ...

[View in documentation](check_failed_tests.yml_docs.md)

### `prev_workflow_run_id`

Occurrences: 2

Context: ... }}         run: |           if [ -f setup_values/prev_workflow_run_id.txt ]; then             echo "PREV_WORKFLOW_RUN_I...

[View in documentation](check_failed_tests.yml_docs.md)

### `print_env`

Occurrences: 1

Context: ... 'true' }}         run: |           python3 utils/print_env.py        - name: Install pytest-flakefinder     ...

[View in documentation](check_failed_tests.yml_docs.md)

### `process_bad_commit_report`

Occurrences: 1

Context: ...echo 'REPORT_TEXT<<EOF'             python3 utils/process_bad_commit_report.py             echo EOF           } >> "$GITHUB_E...

[View in documentation](check_failed_tests.yml_docs.md)

### `process_new_failures_with_commit_info`

Occurrences: 2

Context: ...e report of new failures"         value: ${{ jobs.process_new_failures_with_commit_info.outputs.report }}  env:   HF_HOME: /mnt/cache   T...

[View in documentation](check_failed_tests.yml_docs.md)

### `pull_number`

Occurrences: 1

Context: ...           repo: context.repo.repo,               pull_number: ${{ inputs.pr_number }}             });         ...

[View in documentation](check_failed_tests.yml_docs.md)

### `report_repo_id`

Occurrences: 2

Context: ...        required: true         type: string       report_repo_id:         required: true         type: string     ...

[View in documentation](check_failed_tests.yml_docs.md)

### `run_idx`

Occurrences: 11

Context: ...ailing tests"     strategy:       matrix:         run_idx: [1]     runs-on:       group: aws-g5-4xlarge-cac...

[View in documentation](check_failed_tests.yml_docs.md)

### `set_output`

Occurrences: 2

Context: ...xlarge-cache     outputs:       report: ${{ steps.set_output.outputs.report }}     container:       image: ${{...

[View in documentation](check_failed_tests.yml_docs.md)

### `setup_values`

Occurrences: 4

Context: ...ess == 'true' }}         with:           pattern: setup_values*           path: setup_values           merge-mul...

[View in documentation](check_failed_tests.yml_docs.md)

### `slack_report_channel`

Occurrences: 2

Context: ...        required: true         type: string       slack_report_channel:         required: true         type: string     ...

[View in documentation](check_failed_tests.yml_docs.md)

### `slack_sdk`

Occurrences: 1

Context: ...nputs.job }}         run: |           pip install slack_sdk           echo "title=$(python3 -c 'import sys; i...

[View in documentation](check_failed_tests.yml_docs.md)

### `start_commit`

Occurrences: 1

Context: ...         run: python3 utils/check_bad_commit.py --start_commit "$START_SHA" --end_commit "$END_SHA" --file "ci_r...

[View in documentation](check_failed_tests.yml_docs.md)

### `test_name`

Occurrences: 2

Context: ... os.environ["ci_event"]; job = os.environ["job"]; test_name = job_to_test_map[job]; title = f"New failed test...

[View in documentation](check_failed_tests.yml_docs.md)

### `workflow_call`

Occurrences: 1

Context: ...name: Process failed tests  on:   workflow_call:     inputs:       docker:         required: true...

[View in documentation](check_failed_tests.yml_docs.md)

### `workflow_id`

Occurrences: 1

Context: ...w.       # (This is why we don't need to specify `workflow_id` which would be fetched automatically in the pyth...

[View in documentation](check_failed_tests.yml_docs.md)

### `workflow_run_id`

Occurrences: 1

Context: ...st_daily_ci_run_commit(token=os.environ["TOKEN"], workflow_run_id=os.environ["PREV_WORKFLOW_RUN_ID"]); print(commit...

[View in documentation](check_failed_tests.yml_docs.md)

