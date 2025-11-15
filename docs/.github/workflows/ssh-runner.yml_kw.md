# Keywords: ssh-runner.yml

**File**: `.github/workflows/ssh-runner.yml`
**Keywords extracted**: 11

---

## Keyword Index

### `commit_sha`

Occurrences: 2

Context: ...g-directory: /transformers         env:           commit_sha: ${{ github.sha }}         run: |           git f...

[View in documentation](ssh-runner.yml_docs.md)

### `default_slack_channel`

Occurrences: 2

Context: ...{1}', env.github_actor, 'SLACK_ID')] }}           default_slack_channel: ${{ secrets.SLACK_CIFEEDBACK_CHANNEL }}         ...

[View in documentation](ssh-runner.yml_docs.md)

### `docker_image`

Occurrences: 2

Context: ...unner to test (a10)'         required: true       docker_image:         description: 'Name of the Docker image' ...

[View in documentation](ssh-runner.yml_docs.md)

### `get_runner`

Occurrences: 3

Context: ...GROWTH: true   CUDA_VISIBLE_DEVICES: 0,1  jobs:   get_runner:     name: "Get runner to use"     runs-on: ubunt...

[View in documentation](ssh-runner.yml_docs.md)

### `github_actor`

Occurrences: 8

Context: ...  run: |           echo "$GITHUB_ACTOR"           github_actor=$GITHUB_ACTOR           github_actor=${github_act...

[View in documentation](ssh-runner.yml_docs.md)

### `num_gpus`

Occurrences: 2

Context: ...of the Docker image'         required: true       num_gpus:         description: 'Type of the number of gpus...

[View in documentation](ssh-runner.yml_docs.md)

### `runner_type`

Occurrences: 2

Context: ...nners  on:   workflow_dispatch:     inputs:       runner_type:         description: 'Type of runner to test (a1...

[View in documentation](ssh-runner.yml_docs.md)

### `set_runner`

Occurrences: 2

Context: ...ubuntu-22.04     outputs:       RUNNER: ${{ steps.set_runner.outputs.RUNNER }}     steps:       - name: Get ru...

[View in documentation](ssh-runner.yml_docs.md)

### `ssh_runner`

Occurrences: 1

Context: ...       echo "RUNNER=$RUNNER" >> $GITHUB_OUTPUT    ssh_runner:     name: "SSH"     needs: get_runner     runs-o...

[View in documentation](ssh-runner.yml_docs.md)

### `user_slack_id`

Occurrences: 3

Context: ...h step         shell: bash         env:           user_slack_id: ${{ secrets[format('{0}_{1}', env.github_actor, ...

[View in documentation](ssh-runner.yml_docs.md)

### `workflow_dispatch`

Occurrences: 1

Context: ...name: SSH into our runners  on:   workflow_dispatch:     inputs:       runner_type:         descripti...

[View in documentation](ssh-runner.yml_docs.md)

