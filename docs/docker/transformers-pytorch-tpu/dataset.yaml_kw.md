# Keywords: dataset.yaml

**File**: `docker/transformers-pytorch-tpu/dataset.yaml`
**Keywords extracted**: 4

---

## Keyword Index

### `PersistentVolume`

Occurrences: 2

Context: ...apiVersion: v1 kind: PersistentVolume metadata:   name: huggingface-cluster-disk spec: ...

[View in documentation](dataset.yaml_docs.md)

### `PersistentVolumeClaim`

Occurrences: 1

Context: ... ext4     readOnly: true --- apiVersion: v1 kind: PersistentVolumeClaim metadata:   name: huggingface-cluster-disk-claim ...

[View in documentation](dataset.yaml_docs.md)

### `ReadOnlyMany`

Occurrences: 2

Context: ...capacity:     storage: 500Gi   accessModes:     - ReadOnlyMany   claimRef:     namespace: default     name: hugg...

[View in documentation](dataset.yaml_docs.md)

### `StorageClass`

Occurrences: 2

Context: ...ageClassName so it matches the PersistentVolume's StorageClass.   # A nil storageClassName value uses the defaul...

[View in documentation](dataset.yaml_docs.md)

