# Keywords: self-nightly-past-ci-caller.yml

**File**: `.github/workflows/self-nightly-past-ci-caller.yml`
**Keywords extracted**: 6

---

## Keyword Index

### `TensorFlow`

Occurrences: 7

Context: ..._OUTPUT    run_past_ci_tensorflow_2-11:     name: TensorFlow 2.11     needs: get_number     if: needs.get_numb...

[View in documentation](self-nightly-past-ci-caller.yml_docs.md)

### `event_name`

Occurrences: 7

Context: ..._number == 3 && (cancelled() != true) && ((github.event_name == 'push') && startsWith(github.ref_name, 'run_pa...

[View in documentation](self-nightly-past-ci-caller.yml_docs.md)

### `get_number`

Occurrences: 17

Context: ...push:     branches:       - run_past_ci*  jobs:   get_number:     name: Get number     runs-on: ubuntu-22.04  ...

[View in documentation](self-nightly-past-ci-caller.yml_docs.md)

### `ref_name`

Occurrences: 7

Context: ...github.event_name == 'push') && startsWith(github.ref_name, 'run_past_ci'))     uses: ./.github/workflows/se...

[View in documentation](self-nightly-past-ci-caller.yml_docs.md)

### `run_number`

Occurrences: 13

Context: ...mber     runs-on: ubuntu-22.04     outputs:       run_number: ${{ steps.get_number.outputs.run_number }}     s...

[View in documentation](self-nightly-past-ci-caller.yml_docs.md)

### `run_past_ci`

Occurrences: 8

Context: ...on: "17 2,14 * * *"   push:     branches:       - run_past_ci*  jobs:   get_number:     name: Get number     ru...

[View in documentation](self-nightly-past-ci-caller.yml_docs.md)

