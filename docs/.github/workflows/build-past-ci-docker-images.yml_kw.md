# Keywords: build-past-ci-docker-images.yml

**File**: `.github/workflows/build-past-ci-docker-images.yml`
**Keywords extracted**: 8

---

## Keyword Index

### `DockerHub`

Occurrences: 2

Context: ...puts.base_image }}       -         name: Login to DockerHub         uses: docker/login-action@v2         with...

[View in documentation](build-past-ci-docker-images.yml_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...lse  jobs:   past-pytorch-docker:     name: "Past PyTorch Docker"     strategy:       fail-fast: false     ...

[View in documentation](build-past-ci-docker-images.yml_docs.md)

### `TensorFlow`

Occurrences: 1

Context: ...}}-gpu    past-tensorflow-docker:     name: "Past TensorFlow Docker"     strategy:       fail-fast: false     ...

[View in documentation](build-past-ci-docker-images.yml_docs.md)

### `base_image`

Occurrences: 12

Context: ... matrix.version }}         run: |           echo "base_image=$(python3 -c 'import os; from utils.past_ci_versi...

[View in documentation](build-past-ci-docker-images.yml_docs.md)

### `build_past_ci_docker_image`

Occurrences: 1

Context: ...ages (Past CI)  on:   push:     branches:       - build_past_ci_docker_image*  concurrency:   group: docker-images-builds   ca...

[View in documentation](build-past-ci-docker-images.yml_docs.md)

### `framework_version`

Occurrences: 4

Context: ...      name: Get Base Image         env:           framework_version: ${{ matrix.version }}         run: |           e...

[View in documentation](build-past-ci-docker-images.yml_docs.md)

### `past_ci_versions`

Occurrences: 2

Context: ...o "base_image=$(python3 -c 'import os; from utils.past_ci_versions import past_versions_testing; base_image = past_v...

[View in documentation](build-past-ci-docker-images.yml_docs.md)

### `past_versions_testing`

Occurrences: 4

Context: ...-c 'import os; from utils.past_ci_versions import past_versions_testing; base_image = past_versions_testing["pytorch"][os...

[View in documentation](build-past-ci-docker-images.yml_docs.md)

