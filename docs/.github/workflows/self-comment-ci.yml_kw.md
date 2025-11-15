# Keywords: self-comment-ci.yml

**File**: `.github/workflows/self-comment-ci.yml`
**Keywords extracted**: 45

---

## Keyword Index

### `ArthurZucker`

Occurrences: 1

Context: ...tate == 'open' && contains(fromJSON('["ydshieh", "ArthurZucker", "zucchini-nlp", "molbap", "gante", "LysandreJik...

[View in documentation](self-comment-ci.yml_docs.md)

### `GitHub`

Occurrences: 6

Context: ...name: PR comment GitHub CI  on:   issue_comment:     types:       - creat...

[View in documentation](self-comment-ci.yml_docs.md)

### `GitPython`

Occurrences: 1

Context: ...}}         run: |           python -m pip install GitPython           python utils/pr_slow_ci_models.py --mes...

[View in documentation](self-comment-ci.yml_docs.md)

### `LysandreJik`

Occurrences: 1

Context: ...rthurZucker", "zucchini-nlp", "molbap", "gante", "LysandreJik", "Cyrilvallez", "Rocketknight1", "SunMarc", "eus...

[View in documentation](self-comment-ci.yml_docs.md)

### `MekkCyber`

Occurrences: 1

Context: ...ilvallez", "Rocketknight1", "SunMarc", "eustlb", "MekkCyber", "vasqu", "ivarflakstad", "stevhliu", "ebezzam",...

[View in documentation](self-comment-ci.yml_docs.md)

### `SunMarc`

Occurrences: 1

Context: ..., "LysandreJik", "Cyrilvallez", "Rocketknight1", "SunMarc", "eustlb", "MekkCyber", "vasqu", "ivarflakstad",...

[View in documentation](self-comment-ci.yml_docs.md)

### `ci_event`

Occurrences: 2

Context: ...er: huggingface/transformers-all-latest-gpu       ci_event: PR Comment CI       report_repo_id: hf-internal-...

[View in documentation](self-comment-ci.yml_docs.md)

### `comment_body`

Occurrences: 2

Context: ...ific to this PR 🎉 !'             fi           } > comment_body.txt            gh api \             --method POST...

[View in documentation](self-comment-ci.yml_docs.md)

### `commit_sha`

Occurrences: 2

Context: ..._id: hf-internal-testing/transformers_pr_ci       commit_sha: ${{ needs.check-timestamps.outputs.PR_MERGE_SHA ...

[View in documentation](self-comment-ci.yml_docs.md)

### `create_run`

Occurrences: 6

Context: ...unning the specified jobs: $(echo -e "$BODY")"    create_run:     name: Create run     needs: [check-timestamp...

[View in documentation](self-comment-ci.yml_docs.md)

### `created_at`

Occurrences: 1

Context: ...           COMMENT_DATE: ${{ github.event.comment.created_at }}           PR_MERGE_COMMIT_TIMESTAMP: ${{ needs...

[View in documentation](self-comment-ci.yml_docs.md)

### `filter_and_format_report`

Occurrences: 3

Context: ...json           import os                      def filter_and_format_report(data):             """             Filter out ent...

[View in documentation](self-comment-ci.yml_docs.md)

### `formatted_model`

Occurrences: 3

Context: ... if quant_report_str else {}                      formatted_model = filter_and_format_report(model_report)         ...

[View in documentation](self-comment-ci.yml_docs.md)

### `formatted_quant`

Occurrences: 3

Context: ... filter_and_format_report(model_report)           formatted_quant = filter_and_format_report(quant_report)         ...

[View in documentation](self-comment-ci.yml_docs.md)

### `github_repository`

Occurrences: 10

Context: ...ry }}/actions/runs/${{ github.run_id }}           github_repository: ${{ github.repository }}           pr_number: ${...

[View in documentation](self-comment-ci.yml_docs.md)

### `issue_comment`

Occurrences: 1

Context: ...name: PR comment GitHub CI  on:   issue_comment:     types:       - created     branches-ignore: ...

[View in documentation](self-comment-ci.yml_docs.md)

### `job_link`

Occurrences: 3

Context: ...         if idx == 0:                             job_link = failures[idx]['job_link']                      ...

[View in documentation](self-comment-ci.yml_docs.md)

### `merge_commit`

Occurrences: 1

Context: ...GE_COMMIT_SHA }}     steps:       - name: Verify `merge_commit` timestamp is older than the issue comment timest...

[View in documentation](self-comment-ci.yml_docs.md)

### `model_ci`

Occurrences: 5

Context: ...            # Write to files           with open('model_ci.txt', 'w') as f:               f.write(formatted_...

[View in documentation](self-comment-ci.yml_docs.md)

### `model_ci_result`

Occurrences: 3

Context: ...eeds.get-pr-number.outputs.PR_NUMBER }}           model_ci_result: ${{ needs.model-ci.result }}           quantizat...

[View in documentation](self-comment-ci.yml_docs.md)

### `model_lines`

Occurrences: 5

Context: ...el, model_result in data.items():                 model_lines = []                 for device, failures in mode...

[View in documentation](self-comment-ci.yml_docs.md)

### `model_report`

Occurrences: 2

Context: ...on.get('QUANT_REPORT', '{}')                      model_report = json.loads(model_report_str) if model_report_st...

[View in documentation](self-comment-ci.yml_docs.md)

### `model_report_str`

Occurrences: 3

Context: ...              # Load and filter reports           model_report_str = os.environ.get('MODEL_REPORT', '{}')           ...

[View in documentation](self-comment-ci.yml_docs.md)

### `model_result`

Occurrences: 2

Context: ...   lines = []                          for model, model_result in data.items():                 model_lines = []...

[View in documentation](self-comment-ci.yml_docs.md)

### `models_to_run`

Occurrences: 3

Context: ...-timestamps]     outputs:       models: ${{ steps.models_to_run.outputs.models }}       quantizations: ${{ steps....

[View in documentation](self-comment-ci.yml_docs.md)

### `pr_head_sha`

Occurrences: 4

Context: ...ub_repository: ${{ github.repository }}           pr_head_sha: ${{ needs.check-timestamps.outputs.PR_HEAD_SHA }...

[View in documentation](self-comment-ci.yml_docs.md)

### `pr_number`

Occurrences: 9

Context: ....github/workflows/get-pr-info.yml     with:       pr_number: ${{ needs.get-pr-number.outputs.PR_NUMBER }}    ...

[View in documentation](self-comment-ci.yml_docs.md)

### `pr_slow_ci_models`

Occurrences: 2

Context: ...n -m pip install GitPython           python utils/pr_slow_ci_models.py --message "$PR_COMMENT" | tee output.txt      ...

[View in documentation](self-comment-ci.yml_docs.md)

### `quant_report`

Occurrences: 2

Context: ...report_str) if model_report_str else {}           quant_report = json.loads(quant_report_str) if quant_report_st...

[View in documentation](self-comment-ci.yml_docs.md)

### `quant_report_str`

Occurrences: 3

Context: ... = os.environ.get('MODEL_REPORT', '{}')           quant_report_str = os.environ.get('QUANT_REPORT', '{}')           ...

[View in documentation](self-comment-ci.yml_docs.md)

### `quantization_ci`

Occurrences: 5

Context: ...    f.write('\n')                      with open('quantization_ci.txt', 'w') as f:               f.write(formatted_...

[View in documentation](self-comment-ci.yml_docs.md)

### `quantization_ci_result`

Occurrences: 3

Context: ...ci_result: ${{ needs.model-ci.result }}           quantization_ci_result: ${{ needs.quantization-ci.result }}         run:...

[View in documentation](self-comment-ci.yml_docs.md)

### `reply_to_comment`

Occurrences: 2

Context: ... [the workflow run]($GITHUB_RUN_URL) aborted!"    reply_to_comment:     name: Reply to the comment     if: ${{ needs...

[View in documentation](self-comment-ci.yml_docs.md)

### `report_error_earlier`

Occurrences: 1

Context: ... tests (for example, security check is failing)   report_error_earlier:     name: Report error earlier     if: ${{ alway...

[View in documentation](self-comment-ci.yml_docs.md)

### `report_repo_id`

Occurrences: 2

Context: ...ll-latest-gpu       ci_event: PR Comment CI       report_repo_id: hf-internal-testing/transformers_pr_ci       com...

[View in documentation](self-comment-ci.yml_docs.md)

### `run_id`

Occurrences: 4

Context: .../${{ github.repository }}/actions/runs/${{ github.run_id }}           github_repository: ${{ github.reposi...

[View in documentation](self-comment-ci.yml_docs.md)

### `run_models_gpu`

Occurrences: 1

Context: ...amps, get-tests, create_run]     with:       job: run_models_gpu       slack_report_channel: "#transformers-ci-pr"...

[View in documentation](self-comment-ci.yml_docs.md)

### `run_quantization_torch_gpu`

Occurrences: 1

Context: ...amps, get-tests, create_run]     with:       job: run_quantization_torch_gpu       slack_report_channel: "#transformers-ci-pr"...

[View in documentation](self-comment-ci.yml_docs.md)

### `run_slow`

Occurrences: 2

Context: ... slow') || startsWith(github.event.comment.body, 'run_slow') }}   cancel-in-progress: true permissions: read...

[View in documentation](self-comment-ci.yml_docs.md)

### `slack_report_channel`

Occurrences: 2

Context: ...te_run]     with:       job: run_models_gpu       slack_report_channel: "#transformers-ci-pr"       docker: huggingface/...

[View in documentation](self-comment-ci.yml_docs.md)

### `target_url`

Occurrences: 2

Context: ...itory}/statuses/${pr_head_sha}" \             -f "target_url=$GITHUB_RUN_URL" -f "state=pending" -f "descripti...

[View in documentation](self-comment-ci.yml_docs.md)

### `test_name`

Occurrences: 2

Context: ...tests to model lines                     for idx, test_name in enumerate(test_names):                        ...

[View in documentation](self-comment-ci.yml_docs.md)

### `test_names`

Occurrences: 2

Context: ...d extract just the test names                     test_names = [                         failure['test']      ...

[View in documentation](self-comment-ci.yml_docs.md)

### `transformers_pr_ci`

Occurrences: 2

Context: ...ment CI       report_repo_id: hf-internal-testing/transformers_pr_ci       commit_sha: ${{ needs.check-timestamps.outp...

[View in documentation](self-comment-ci.yml_docs.md)

### `update_run_status`

Occurrences: 1

Context: ... workflow. The status has to be updated later in `update_run_status`.           # See https://docs.github.com/en/rest...

[View in documentation](self-comment-ci.yml_docs.md)

