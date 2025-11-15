# Keywords: build-nightly-ci-docker-images.yml

**File**: `.github/workflows/build-nightly-ci-docker-images.yml`
**Keywords extracted**: 5

---

## Keyword Index

### `DeepSpeed`

Occurrences: 1

Context: ...ch-deepspeed-docker:     name: "Nightly PyTorch + DeepSpeed"     if: inputs.job == 'nightly-torch-deepspeed-d...

[View in documentation](build-nightly-ci-docker-images.yml_docs.md)

### `DockerHub`

Occurrences: 2

Context: ...ctions/checkout@v4       -         name: Login to DockerHub         uses: docker/login-action@v2         with...

[View in documentation](build-nightly-ci-docker-images.yml_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...est-with-torch-nightly-docker:     name: "Nightly PyTorch"     if: inputs.job == 'latest-with-torch-nightly...

[View in documentation](build-nightly-ci-docker-images.yml_docs.md)

### `build_nightly_ci_docker_image`

Occurrences: 1

Context: ...       type: string   push:     branches:       - build_nightly_ci_docker_image*  concurrency:   group: docker-images-builds   ca...

[View in documentation](build-nightly-ci-docker-images.yml_docs.md)

### `workflow_call`

Occurrences: 1

Context: ...name: Build docker images (Nightly CI)  on:   workflow_call:     inputs:       job:         required: true   ...

[View in documentation](build-nightly-ci-docker-images.yml_docs.md)

