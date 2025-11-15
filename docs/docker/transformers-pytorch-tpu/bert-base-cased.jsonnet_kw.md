# Keywords: bert-base-cased.jsonnet

**File**: `docker/transformers-pytorch-tpu/bert-base-cased.jsonnet`
**Keywords extracted**: 4

---

## Keyword Index

### `BaseTest`

Occurrences: 1

Context: ...s/volumes.libsonnet";  local bertBaseCased = base.BaseTest {   frameworkPrefix: "hf",   modelName: "bert-bas...

[View in documentation](bert-base-cased.jsonnet_docs.md)

### `PersistentVolumeSpec`

Occurrences: 1

Context: ...tpus.v3_8,    volumeMap+: {     datasets: volumes.PersistentVolumeSpec {       name: "huggingface-cluster-disk",       m...

[View in documentation](bert-base-cased.jsonnet_docs.md)

### `test_exit_code`

Occurrences: 2

Context: ...rs/examples/pytorch/test_xla_examples.py -v       test_exit_code=$?       echo "\nFinished running commands.\n"   ...

[View in documentation](bert-base-cased.jsonnet_docs.md)

### `test_xla_examples`

Occurrences: 1

Context: ...python -m pytest -s transformers/examples/pytorch/test_xla_examples.py -v       test_exit_code=$?       echo "\nFinis...

[View in documentation](bert-base-cased.jsonnet_docs.md)

