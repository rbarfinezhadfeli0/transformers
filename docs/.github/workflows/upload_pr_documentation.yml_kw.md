# Keywords: upload_pr_documentation.yml

**File**: `.github/workflows/upload_pr_documentation.yml`
**Keywords extracted**: 5

---

## Keyword Index

### `comment_bot_token`

Occurrences: 1

Context: ... hf_token: ${{ secrets.HF_DOC_BUILD_PUSH }}       comment_bot_token: ${{ secrets.COMMENT_BOT_TOKEN }}...

[View in documentation](upload_pr_documentation.yml_docs.md)

### `hf_token`

Occurrences: 1

Context: ...    package_name: transformers     secrets:       hf_token: ${{ secrets.HF_DOC_BUILD_PUSH }}       comment_b...

[View in documentation](upload_pr_documentation.yml_docs.md)

### `package_name`

Occurrences: 1

Context: .../upload_pr_documentation.yml@main     with:       package_name: transformers     secrets:       hf_token: ${{ se...

[View in documentation](upload_pr_documentation.yml_docs.md)

### `upload_pr_documentation`

Occurrences: 1

Context: ...  uses: huggingface/doc-builder/.github/workflows/upload_pr_documentation.yml@main     with:       package_name: transforme...

[View in documentation](upload_pr_documentation.yml_docs.md)

### `workflow_run`

Occurrences: 1

Context: ...name: Upload PR Documentation  on:   workflow_run:     workflows: ["Build PR Documentation"]     ty...

[View in documentation](upload_pr_documentation.yml_docs.md)

