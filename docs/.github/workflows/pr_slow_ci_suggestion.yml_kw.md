# Keywords: pr_slow_ci_suggestion.yml

**File**: `.github/workflows/pr_slow_ci_suggestion.yml`
**Keywords extracted**: 14

---

## Keyword Index

### `comment_id`

Occurrences: 1

Context: ...         repo: context.repo.repo,                 comment_id: comment.id               });             }      ...

[View in documentation](pr_slow_ci_suggestion.yml_docs.md)

### `created_at`

Occurrences: 5

Context: ...mments                 .sort((a, b) => new Date(b.created_at) - new Date(a.created_at))[0];                   ...

[View in documentation](pr_slow_ci_suggestion.yml_docs.md)

### `get_jobs`

Occurrences: 2

Context: ..., get-pr-info]     outputs:       jobs: ${{ steps.get_jobs.outputs.jobs_to_run }}     steps:       # This ch...

[View in documentation](pr_slow_ci_suggestion.yml_docs.md)

### `get_pr_run_slow_jobs`

Occurrences: 1

Context: ...d: get_jobs         run: |           python utils/get_pr_run_slow_jobs.py | tee output.txt           echo "jobs_to_run: ...

[View in documentation](pr_slow_ci_suggestion.yml_docs.md)

### `issue_number`

Occurrences: 2

Context: ...           repo: context.repo.repo,               issue_number: prNumber             });                        ...

[View in documentation](pr_slow_ci_suggestion.yml_docs.md)

### `jobs_to_run`

Occurrences: 3

Context: ...  outputs:       jobs: ${{ steps.get_jobs.outputs.jobs_to_run }}     steps:       # This checkout to the main b...

[View in documentation](pr_slow_ci_suggestion.yml_docs.md)

### `pr_files`

Occurrences: 2

Context: ...ls.listFiles`, which is fine.       - name: Write pr_files file         run: |           cat > pr_files.txt ...

[View in documentation](pr_slow_ci_suggestion.yml_docs.md)

### `pr_number`

Occurrences: 1

Context: ....github/workflows/get-pr-info.yml     with:       pr_number: ${{ needs.get-pr-number.outputs.PR_NUMBER }}    ...

[View in documentation](pr_slow_ci_suggestion.yml_docs.md)

### `pull_request_target`

Occurrences: 1

Context: ...name: PR slow CI - Suggestion on:   pull_request_target:     types: [opened, synchronize, reopened]  jobs...

[View in documentation](pr_slow_ci_suggestion.yml_docs.md)

### `repo_content`

Occurrences: 1

Context: ...       - name: Get repository content         id: repo_content         uses: actions/github-script@v6         wi...

[View in documentation](pr_slow_ci_suggestion.yml_docs.md)

### `send_comment`

Occurrences: 1

Context: ...run=$(tail -n 1 output.txt)" >> $GITHUB_OUTPUT    send_comment:     # Will delete the previous comment and send ...

[View in documentation](pr_slow_ci_suggestion.yml_docs.md)

### `tests_dir`

Occurrences: 3

Context: ... = require('node:fs');              const { data: tests_dir } = await github.rest.repos.getContent({         ...

[View in documentation](pr_slow_ci_suggestion.yml_docs.md)

### `tests_models_dir`

Occurrences: 3

Context: ...A }}',             });              const { data: tests_models_dir } = await github.rest.repos.getContent({         ...

[View in documentation](pr_slow_ci_suggestion.yml_docs.md)

### `tests_quantization_dir`

Occurrences: 3

Context: ...A }}',             });              const { data: tests_quantization_dir } = await github.rest.repos.getContent({         ...

[View in documentation](pr_slow_ci_suggestion.yml_docs.md)

