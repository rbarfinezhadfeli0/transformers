# Keywords: download_from_gcp.sh

**File**: `src/transformers/models/t5/download_from_gcp.sh`
**Keywords extracted**: 9

---

## Keyword Index

### `config_file`

Occurrences: 1

Context: ..._checkpoint_path "${folder_to_store_downloads}" --config_file "config.json" --pytorch_dump_path "/path/to/store...

[View in documentation](download_from_gcp.sh_docs.md)

### `download_from_gcp`

Occurrences: 1

Context: ...!/usr/bin/env bash # Use this script as follows ./download_from_gcp.sh /path/to/folder/to/store/downloads folder_to_s...

[View in documentation](download_from_gcp.sh_docs.md)

### `folder_to_store_downloads`

Occurrences: 9

Context: ...ad_from_gcp.sh /path/to/folder/to/store/downloads folder_to_store_downloads=${1}  # Replace by gcp_path to T5 cloud bucket fo...

[View in documentation](download_from_gcp.sh_docs.md)

### `gcp_path`

Occurrences: 8

Context: ...oads folder_to_store_downloads=${1}  # Replace by gcp_path to T5 cloud bucket folder here # To download the ...

[View in documentation](download_from_gcp.sh_docs.md)

### `num_of_checks`

Occurrences: 5

Context: ..."  # Number of files the checkpoint is split into num_of_checks=16  # Create dir if not exist mkdir -p ${folder_t...

[View in documentation](download_from_gcp.sh_docs.md)

### `operative_config`

Occurrences: 1

Context: ...all meta information files gsutil cp "${gcp_path}/operative_config.gin" ${folder_to_store_downloads} gsutil cp "${gc...

[View in documentation](download_from_gcp.sh_docs.md)

### `pretrained_models`

Occurrences: 1

Context: ...eleased-model-checkpoints: gcp_path="gs://t5-data/pretrained_models/small"  # Number of files the checkpoint is split...

[View in documentation](download_from_gcp.sh_docs.md)

### `pytorch_dump_path`

Occurrences: 1

Context: ...o_store_downloads}" --config_file "config.json" --pytorch_dump_path "/path/to/store/pytorch/weights" ...

[View in documentation](download_from_gcp.sh_docs.md)

### `tf_checkpoint_path`

Occurrences: 1

Context: ...convert_t5_original_tf_checkpoint_to_pytorch.py --tf_checkpoint_path "${folder_to_store_downloads}" --config_file "con...

[View in documentation](download_from_gcp.sh_docs.md)

