# Keywords: README.md

**File**: `tests/sagemaker/README.md`
**Keywords extracted**: 21

---

## Keyword Index

### `PyTorch`

Occurrences: 4

Context: ...ests we need to adjust the `requirements.txt` for PyTorch. We adjust the branch to the new RC-tag.  ``` git...

[View in documentation](README.md_docs.md)

### `SageMaker`

Occurrences: 8

Context: ...o run these tests you need credentials for the HF SageMaker AWS Account. You can ask @philschmid or @n1t0 to ...

[View in documentation](README.md_docs.md)

### `account_id`

Occurrences: 2

Context: ...transformers 4.5.0` and `datasets 1.6.0`. ```yaml account_id: &ACCOUNT_ID <set-$ACCOUNT_ID-in-environment> reg...

[View in documentation](README.md_docs.md)

### `base_framework`

Occurrences: 2

Context: ...ent> region: &REGION <set-$REGION-in-environment> base_framework: &BASE_FRAMEWORK pytorch framework: &FRAMEWORK !j...

[View in documentation](README.md_docs.md)

### `cuda_version`

Occurrences: 2

Context: ... tag_python_version: &TAG_PYTHON_VERSION py36     cuda_version: &CUDA_VERSION cu110     os_version: &OS_VERSION ...

[View in documentation](README.md_docs.md)

### `datasets_version`

Occurrences: 3

Context: ... adjust either the `transformers_version` or the `datasets_version` or both. Example for upgrading to `transformers ...

[View in documentation](README.md_docs.md)

### `device_type`

Occurrences: 2

Context: ...age_size_baseline: &IMAGE_SIZE_BASELINE 15000     device_type: &DEVICE_TYPE gpu     python_version: &DOCKER_PYT...

[View in documentation](README.md_docs.md)

### `docker_file`

Occurrences: 2

Context: ... '-',       *CUDA_VERSION, '-', *OS_VERSION ]     docker_file: !join [ docker/, *SHORT_VERSION, /, *DOCKER_PYTH...

[View in documentation](README.md_docs.md)

### `eval_accuracy`

Occurrences: 4

Context: ...eMaker createTrainingJob | 1     | train_runtime, eval_accuracy & eval_loss | | pytorch-transformers-test-2-ddp  ...

[View in documentation](README.md_docs.md)

### `eval_loss`

Occurrences: 4

Context: ...iningJob | 1     | train_runtime, eval_accuracy & eval_loss | | pytorch-transformers-test-2-ddp     | test be...

[View in documentation](README.md_docs.md)

### `image_size_baseline`

Occurrences: 2

Context: ...: &HUGGINGFACE_PYTORCH_GPU_TRAINING_PY3 false     image_size_baseline: &IMAGE_SIZE_BASELINE 15000     device_type: &DEV...

[View in documentation](README.md_docs.md)

### `image_type`

Occurrences: 2

Context: ...:   training_repository: &TRAINING_REPOSITORY     image_type: &TRAINING_IMAGE_TYPE training     root: !join [ ...

[View in documentation](README.md_docs.md)

### `os_version`

Occurrences: 2

Context: ...ON py36     cuda_version: &CUDA_VERSION cu110     os_version: &OS_VERSION ubuntu18.04     transformers_version...

[View in documentation](README.md_docs.md)

### `python_version`

Occurrences: 2

Context: ...ELINE 15000     device_type: &DEVICE_TYPE gpu     python_version: &DOCKER_PYTHON_VERSION py3     tag_python_versio...

[View in documentation](README.md_docs.md)

### `repository_info`

Occurrences: 2

Context: ...&VERSION 1.6.0 short_version: &SHORT_VERSION 1.6  repository_info:   training_repository: &TRAINING_REPOSITORY     ...

[View in documentation](README.md_docs.md)

### `repository_name`

Occurrences: 2

Context: ... *BASE_FRAMEWORK, "/", *TRAINING_IMAGE_TYPE ]     repository_name: &REPOSITORY_NAME !join ["pr", "-", "huggingface"...

[View in documentation](README.md_docs.md)

### `short_version`

Occurrences: 3

Context: ...gface_", *BASE_FRAMEWORK] version: &VERSION 1.6.0 short_version: &SHORT_VERSION 1.6  repository_info:   training_...

[View in documentation](README.md_docs.md)

### `tag_python_version`

Occurrences: 2

Context: ...   python_version: &DOCKER_PYTHON_VERSION py3     tag_python_version: &TAG_PYTHON_VERSION py36     cuda_version: &CUDA...

[View in documentation](README.md_docs.md)

### `train_runtime`

Occurrences: 4

Context: ...          | SageMaker createTrainingJob | 1     | train_runtime, eval_accuracy & eval_loss | | pytorch-transforme...

[View in documentation](README.md_docs.md)

### `training_repository`

Occurrences: 2

Context: ...t_version: &SHORT_VERSION 1.6  repository_info:   training_repository: &TRAINING_REPOSITORY     image_type: &TRAINING_I...

[View in documentation](README.md_docs.md)

### `transformers_version`

Occurrences: 3

Context: ...he `buildspec.yaml` we need to adjust either the `transformers_version` or the `datasets_version` or both. Example for u...

[View in documentation](README.md_docs.md)

