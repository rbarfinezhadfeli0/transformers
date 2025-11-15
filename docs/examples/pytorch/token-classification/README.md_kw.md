# Keywords: README.md

**File**: `examples/pytorch/token-classification/README.md`
**Keywords extracted**: 22

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...<!--- Copyright 2020 The HuggingFace Team. All rights reserved.  Licensed under the Ap...

[View in documentation](README.md_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...nder the License. -->  # Token classification  ## PyTorch version  Fine-tuning the library models for token...

[View in documentation](README.md_docs.md)

### `chunk_tags`

Occurrences: 1

Context: ...he following format of the data -  ```bash {     "chunk_tags": [11, 12, 12, 21, 13, 11, 11, 21, 13, 11, 12, 13...

[View in documentation](README.md_docs.md)

### `dataset_name`

Occurrences: 3

Context: ..._name_or_path google-bert/bert-base-uncased \   --dataset_name conll2003 \   --output_dir /tmp/test-ner \   --do...

[View in documentation](README.md_docs.md)

### `do_eval`

Occurrences: 2

Context: ...  --output_dir /tmp/test-ner \   --do_train \   --do_eval ```  or just can just run the bash script `run.sh...

[View in documentation](README.md_docs.md)

### `do_train`

Occurrences: 2

Context: ...me conll2003 \   --output_dir /tmp/test-ner \   --do_train \   --do_eval ```  or just can just run the bash ...

[View in documentation](README.md_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 1

Context: ...mber of labels in the dataset, you can specify `--ignore_mismatched_sizes` to adapt it.  ## Old version of the script  You ...

[View in documentation](README.md_docs.md)

### `learning_rate`

Occurrences: 2

Context: ...th 128 \   --per_device_train_batch_size 32 \   --learning_rate 2e-5 \   --num_train_epochs 3 \   --output_dir /t...

[View in documentation](README.md_docs.md)

### `max_length`

Occurrences: 2

Context: ...t_name conll2003 \   --task_name $TASK_NAME \   --max_length 128 \   --per_device_train_batch_size 32 \   --le...

[View in documentation](README.md_docs.md)

### `model_name_or_path`

Occurrences: 4

Context: ...T on CoNLL-2003:  ```bash python run_ner.py \   --model_name_or_path google-bert/bert-base-uncased \   --dataset_name ...

[View in documentation](README.md_docs.md)

### `ner_tags`

Occurrences: 1

Context: ..., 12, 21, 22, 22, 13, 11, 0],     "id": "0",     "ner_tags": [0, 3, 4, 0, 0, 0, 0, 0, 0, 7, 0, 0, 0, 0, 0, 7...

[View in documentation](README.md_docs.md)

### `num_train_epochs`

Occurrences: 2

Context: ...rain_batch_size 32 \   --learning_rate 2e-5 \   --num_train_epochs 3 \   --output_dir /tmp/$TASK_NAME/ ```  You can ...

[View in documentation](README.md_docs.md)

### `output_dir`

Occurrences: 4

Context: ...t-base-uncased \   --dataset_name conll2003 \   --output_dir /tmp/test-ner \   --do_train \   --do_eval ```  o...

[View in documentation](README.md_docs.md)

### `path_to_train_file`

Occurrences: 1

Context: ...th google-bert/bert-base-uncased \   --train_file path_to_train_file \   --validation_file path_to_validation_file \  ...

[View in documentation](README.md_docs.md)

### `path_to_validation_file`

Occurrences: 1

Context: ...ain_file path_to_train_file \   --validation_file path_to_validation_file \   --output_dir /tmp/test-ner \   --do_train \  ...

[View in documentation](README.md_docs.md)

### `per_device_train_batch_size`

Occurrences: 2

Context: ...--task_name $TASK_NAME \   --max_length 128 \   --per_device_train_batch_size 32 \   --learning_rate 2e-5 \   --num_train_epoch...

[View in documentation](README.md_docs.md)

### `pos_tags`

Occurrences: 1

Context: ..., 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],     "pos_tags": [12, 22, 22, 38, 15, 22, 28, 38, 15, 16, 21, 35...

[View in documentation](README.md_docs.md)

### `run_ner`

Occurrences: 5

Context: ...) or phrase extraction (CHUNKS). The main script `run_ner.py` leverages the 🤗 Datasets library and the Trai...

[View in documentation](README.md_docs.md)

### `run_ner_no_trainer`

Occurrences: 4

Context: ...Pytorch version, no Trainer  Based on the script [run_ner_no_trainer.py](https://github.com/huggingface/transformers/b...

[View in documentation](README.md_docs.md)

### `task_name`

Occurrences: 2

Context: ...ert-base-cased \   --dataset_name conll2003 \   --task_name $TASK_NAME \   --max_length 128 \   --per_device_...

[View in documentation](README.md_docs.md)

### `train_file`

Occurrences: 1

Context: ..._name_or_path google-bert/bert-base-uncased \   --train_file path_to_train_file \   --validation_file path_to_...

[View in documentation](README.md_docs.md)

### `validation_file`

Occurrences: 1

Context: ...uncased \   --train_file path_to_train_file \   --validation_file path_to_validation_file \   --output_dir /tmp/tes...

[View in documentation](README.md_docs.md)

