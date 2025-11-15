# Keywords: build-docker-images.yml

**File**: `.github/workflows/build-docker-images.yml`
**Keywords extracted**: 12

---

## Keyword Index

### `DeepSpeed`

Occurrences: 2

Context: ...rch-deepspeed-docker:     name: "Latest PyTorch + DeepSpeed"     runs-on:       group: aws-general-8-plus    ...

[View in documentation](build-docker-images.yml_docs.md)

### `DockerHub`

Occurrences: 8

Context: ...ctions/checkout@v4       -         name: Login to DockerHub         uses: docker/login-action@v3         with...

[View in documentation](build-docker-images.yml_docs.md)

### `PyTorch`

Occurrences: 5

Context: ...: false  jobs:   latest-docker:     name: "Latest PyTorch [dev]"     runs-on:       group: aws-general-8-pl...

[View in documentation](build-docker-images.yml_docs.md)

### `build_ci_docker_image`

Occurrences: 1

Context: ...es (scheduled)  on:   push:     branches:       - build_ci_docker_image*   repository_dispatch:   workflow_dispatch:   wo...

[View in documentation](build-docker-images.yml_docs.md)

### `final_path`

Occurrences: 5

Context: ...ggingface/transformers-pytorch-amd-gpu"           final_path="/mnt/image-cache/transformers-pytorch-amd-gpu.ta...

[View in documentation](build-docker-images.yml_docs.md)

### `image_postfix`

Occurrences: 7

Context: ...flow_dispatch:   workflow_call:     inputs:       image_postfix:         required: true         type: string   sc...

[View in documentation](build-docker-images.yml_docs.md)

### `repository_dispatch`

Occurrences: 1

Context: ...h:     branches:       - build_ci_docker_image*   repository_dispatch:   workflow_dispatch:   workflow_call:     inputs...

[View in documentation](build-docker-images.yml_docs.md)

### `slack_channel`

Occurrences: 7

Context: ...b/actions/post-slack@main         with:           slack_channel: ${{ secrets.CI_SLACK_CHANNEL_DOCKER }}          ...

[View in documentation](build-docker-images.yml_docs.md)

### `slack_token`

Occurrences: 7

Context: ...ild           status: ${{ job.status }}           slack_token: ${{ secrets.SLACK_CIFEEDBACK_BOT_TOKEN }}    fla...

[View in documentation](build-docker-images.yml_docs.md)

### `tmp_path`

Occurrences: 4

Context: ...cache/transformers-pytorch-amd-gpu.tar"           tmp_path="${final_path}.tmp"            echo "Pulling imag...

[View in documentation](build-docker-images.yml_docs.md)

### `workflow_call`

Occurrences: 1

Context: ...ge*   repository_dispatch:   workflow_dispatch:   workflow_call:     inputs:       image_postfix:         require...

[View in documentation](build-docker-images.yml_docs.md)

### `workflow_dispatch`

Occurrences: 1

Context: ...- build_ci_docker_image*   repository_dispatch:   workflow_dispatch:   workflow_call:     inputs:       image_postfix...

[View in documentation](build-docker-images.yml_docs.md)

