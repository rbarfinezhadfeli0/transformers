# Keywords: build-ci-docker-images.yml

**File**: `.github/workflows/build-ci-docker-images.yml`
**Keywords extracted**: 8

---

## Keyword Index

### `DockerHub`

Occurrences: 1

Context: ...ctions/checkout@v4       -         name: Login to DockerHub         uses: docker/login-action@v3         with...

[View in documentation](build-ci-docker-images.yml_docs.md)

### `event_name`

Occurrences: 4

Context: ...e, '[push-ci-image]') && '!cancelled()' || github.event_name == 'schedule' }}      strategy:       matrix:    ...

[View in documentation](build-ci-docker-images.yml_docs.md)

### `head_commit`

Occurrences: 7

Context: ...: ubuntu-22.04      if: ${{ contains(github.event.head_commit.message, '[build-ci-image]') || contains(github.e...

[View in documentation](build-ci-docker-images.yml_docs.md)

### `image_postfix`

Occurrences: 1

Context: ...tory_dispatch:   workflow_call:     inputs:       image_postfix:         required: true         type: string   sc...

[View in documentation](build-ci-docker-images.yml_docs.md)

### `repository_dispatch`

Occurrences: 1

Context: ...image # for now let's only build on this branch   repository_dispatch:   workflow_call:     inputs:       image_postfix...

[View in documentation](build-ci-docker-images.yml_docs.md)

### `slack_channel`

Occurrences: 1

Context: ...b/actions/post-slack@main         with:           slack_channel: "#transformers-ci-circleci-images"           tit...

[View in documentation](build-ci-docker-images.yml_docs.md)

### `slack_token`

Occurrences: 1

Context: ...ed.           status: ${{ job.status }}           slack_token: ${{ secrets.SLACK_CIFEEDBACK_BOT_TOKEN }} ...

[View in documentation](build-ci-docker-images.yml_docs.md)

### `workflow_call`

Occurrences: 1

Context: ...nly build on this branch   repository_dispatch:   workflow_call:     inputs:       image_postfix:         require...

[View in documentation](build-ci-docker-images.yml_docs.md)

