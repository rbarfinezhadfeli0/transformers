# Keywords: build_documentation.yml

**File**: `.github/workflows/build_documentation.yml`
**Keywords extracted**: 9

---

## Keyword Index

### `build_main_documentation`

Occurrences: 2

Context: ...  uses: huggingface/doc-builder/.github/workflows/build_main_documentation.yml@main     with:       commit_sha: ${{ github.s...

[View in documentation](build_documentation.yml_docs.md)

### `build_other_lang`

Occurrences: 1

Context: ...   hf_token: ${{ secrets.HF_DOC_BUILD_PUSH }}     build_other_lang:     uses: huggingface/doc-builder/.github/workfl...

[View in documentation](build_documentation.yml_docs.md)

### `commit_sha`

Occurrences: 2

Context: ...build_main_documentation.yml@main     with:       commit_sha: ${{ github.sha }}       package: transformers   ...

[View in documentation](build_documentation.yml_docs.md)

### `custom_container`

Occurrences: 2

Context: ...older: transformers_doc       languages: en       custom_container: huggingface/transformers-doc-builder     secrets...

[View in documentation](build_documentation.yml_docs.md)

### `hf_token`

Occurrences: 2

Context: ...     token: ${{ secrets.HUGGINGFACE_PUSH }}       hf_token: ${{ secrets.HF_DOC_BUILD_PUSH }}     build_other...

[View in documentation](build_documentation.yml_docs.md)

### `notebook_folder`

Occurrences: 2

Context: ...{ github.sha }}       package: transformers       notebook_folder: transformers_doc       languages: en       custo...

[View in documentation](build_documentation.yml_docs.md)

### `transformers_doc`

Occurrences: 2

Context: ...     package: transformers       notebook_folder: transformers_doc       languages: en       custom_container: huggi...

[View in documentation](build_documentation.yml_docs.md)

### `use_templates`

Occurrences: 1

Context: ...n       - doc-builder*       - v*-release       - use_templates  jobs:    build:     uses: huggingface/doc-builde...

[View in documentation](build_documentation.yml_docs.md)

### `workflow_dispatch`

Occurrences: 1

Context: ...name: Build documentation  on:   workflow_dispatch:   push:     branches:       - main       - doc-b...

[View in documentation](build_documentation.yml_docs.md)

