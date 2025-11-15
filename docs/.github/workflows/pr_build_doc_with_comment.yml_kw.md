# Keywords: pr_build_doc_with_comment.yml

**File**: `.github/workflows/pr_build_doc_with_comment.yml`
**Keywords extracted**: 16

---

## Keyword Index

### `ArthurZucker`

Occurrences: 1

Context: ...tate == 'open' && contains(fromJSON('["ydshieh", "ArthurZucker", "zucchini-nlp", "molbap", "gante", "LysandreJik...

[View in documentation](pr_build_doc_with_comment.yml_docs.md)

### `GitHub`

Occurrences: 3

Context: ... application/vnd.github+json" \             -H "X-GitHub-Api-Version: 2022-11-28" \             repos/${{ ...

[View in documentation](pr_build_doc_with_comment.yml_docs.md)

### `LysandreJik`

Occurrences: 1

Context: ...rthurZucker", "zucchini-nlp", "molbap", "gante", "LysandreJik", "Cyrilvallez", "Rocketknight1", "SunMarc", "eus...

[View in documentation](pr_build_doc_with_comment.yml_docs.md)

### `MekkCyber`

Occurrences: 1

Context: ...ilvallez", "Rocketknight1", "SunMarc", "eustlb", "MekkCyber", "vasqu", "ivarflakstad", "stevhliu", "ebezzam",...

[View in documentation](pr_build_doc_with_comment.yml_docs.md)

### `SunMarc`

Occurrences: 1

Context: ..., "LysandreJik", "Cyrilvallez", "Rocketknight1", "SunMarc", "eustlb", "MekkCyber", "vasqu", "ivarflakstad",...

[View in documentation](pr_build_doc_with_comment.yml_docs.md)

### `build_pr_documentation`

Occurrences: 1

Context: ...  uses: huggingface/doc-builder/.github/workflows/build_pr_documentation.yml@main     with:       commit_sha: ${{ needs.ge...

[View in documentation](pr_build_doc_with_comment.yml_docs.md)

### `commit_sha`

Occurrences: 1

Context: ...s/build_pr_documentation.yml@main     with:       commit_sha: ${{ needs.get-pr-info.outputs.PR_HEAD_SHA }}    ...

[View in documentation](pr_build_doc_with_comment.yml_docs.md)

### `create_run`

Occurrences: 7

Context: ...un! Abort!";             exit -1;           fi    create_run:     name: Create run     needs: [get-pr-number, ...

[View in documentation](pr_build_doc_with_comment.yml_docs.md)

### `created_at`

Occurrences: 1

Context: ...env:       COMMENT_DATE: ${{ github.event.comment.created_at }}       PR_MERGE_COMMIT_DATE: ${{ needs.get-pr-i...

[View in documentation](pr_build_doc_with_comment.yml_docs.md)

### `issue_comment`

Occurrences: 1

Context: ...name: PR - build doc via comment on:   issue_comment:     types:       - created     branches-ignore: ...

[View in documentation](pr_build_doc_with_comment.yml_docs.md)

### `pr_number`

Occurrences: 2

Context: ....github/workflows/get-pr-info.yml     with:       pr_number: ${{ needs.get-pr-number.outputs.PR_NUMBER }}    ...

[View in documentation](pr_build_doc_with_comment.yml_docs.md)

### `reply_to_comment`

Occurrences: 1

Context: ...oc building job" -f "context=custom-doc-build"    reply_to_comment:     name: Reply to the comment     if: ${{ needs...

[View in documentation](pr_build_doc_with_comment.yml_docs.md)

### `run_id`

Occurrences: 3

Context: .../${{ github.repository }}/actions/runs/${{ github.run_id }}         run: |           gh api \             ...

[View in documentation](pr_build_doc_with_comment.yml_docs.md)

### `target_url`

Occurrences: 2

Context: ...-pr-info.outputs.PR_HEAD_SHA }} \             -f "target_url=$GITHUB_RUN_URL" -f "state=pending" -f "descripti...

[View in documentation](pr_build_doc_with_comment.yml_docs.md)

### `update_run_status`

Occurrences: 2

Context: ... workflow. The status has to be updated later in `update_run_status`.           # See https://docs.github.com/en/rest...

[View in documentation](pr_build_doc_with_comment.yml_docs.md)

### `verity_pr_commit`

Occurrences: 1

Context: ...: ${{ needs.get-pr-number.outputs.PR_NUMBER }}    verity_pr_commit:     name: Verity PR commit corresponds to a spec...

[View in documentation](pr_build_doc_with_comment.yml_docs.md)

