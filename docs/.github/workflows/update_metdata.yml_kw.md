# Keywords: update_metdata.yml

**File**: `.github/workflows/update_metdata.yml`
**Keywords extracted**: 4

---

## Keyword Index

### `build_and_package`

Occurrences: 1

Context: ...in       - update_transformers_metadata*  jobs:   build_and_package:     runs-on: ubuntu-22.04     defaults:       ru...

[View in documentation](update_metdata.yml_docs.md)

### `commit_sha`

Occurrences: 1

Context: ...ata.py --token ${{ secrets.LYSANDRE_HF_TOKEN }} --commit_sha ${{ github.sha }} ...

[View in documentation](update_metdata.yml_docs.md)

### `update_metadata`

Occurrences: 1

Context: ...te metadata         run: |           python utils/update_metadata.py --token ${{ secrets.LYSANDRE_HF_TOKEN }} --com...

[View in documentation](update_metdata.yml_docs.md)

### `update_transformers_metadata`

Occurrences: 1

Context: ...a  on:   push:     branches:       - main       - update_transformers_metadata*  jobs:   build_and_package:     runs-on: ubuntu-...

[View in documentation](update_metdata.yml_docs.md)

