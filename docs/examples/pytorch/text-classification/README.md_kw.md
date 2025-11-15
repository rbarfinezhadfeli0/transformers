# Keywords: README.md

**File**: `examples/pytorch/text-classification/README.md`
**Keywords extracted**: 34

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...<!--- Copyright 2020 The HuggingFace Team. All rights reserved.  Licensed under the Ap...

[View in documentation](README.md_docs.md)

### `ModApte`

Occurrences: 1

Context: ...ers21578): ```bash dataset="reuters21578" subset="ModApte" python run_classification.py \     --model_name_...

[View in documentation](README.md_docs.md)

### `PyTorch`

Occurrences: 3

Context: ...seeded so you should obtain the same results with PyTorch 1.6.0 (and close results with different versions)...

[View in documentation](README.md_docs.md)

### `amazon_reviews_multi`

Occurrences: 3

Context: ... example fine-tunes BERT on the `en` subset of  [`amazon_reviews_multi`](https://huggingface.co/datasets/amazon_reviews_...

[View in documentation](README.md_docs.md)

### `dataset_config_name`

Occurrences: 2

Context: ...e-uncased \     --dataset_name ${dataset} \     --dataset_config_name ${subset} \     --shuffle_train_dataset \     --m...

[View in documentation](README.md_docs.md)

### `dataset_name`

Occurrences: 3

Context: ...el_name_or_path google-bert/bert-base-cased \   --dataset_name imdb  \   --do_train \   --do_predict \   --max_s...

[View in documentation](README.md_docs.md)

### `debug_xnli`

Occurrences: 1

Context: ....0 \   --max_seq_length 128 \   --output_dir /tmp/debug_xnli/ \   --save_steps -1 ```  Training with the previ...

[View in documentation](README.md_docs.md)

### `do_eval`

Occurrences: 4

Context: ...d \   --task_name $TASK_NAME \   --do_train \   --do_eval \   --max_seq_length 128 \   --per_device_train_b...

[View in documentation](README.md_docs.md)

### `do_predict`

Occurrences: 1

Context: ...sed \   --dataset_name imdb  \   --do_train \   --do_predict \   --max_seq_length 128 \   --per_device_train_b...

[View in documentation](README.md_docs.md)

### `do_train`

Occurrences: 5

Context: .../bert-base-cased \   --task_name $TASK_NAME \   --do_train \   --do_eval \   --max_seq_length 128 \   --per_...

[View in documentation](README.md_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 1

Context: ...mber of labels in the dataset, you can specify `--ignore_mismatched_sizes` to adapt it.  ## Text classification As an alter...

[View in documentation](README.md_docs.md)

### `label_column_name`

Occurrences: 2

Context: ...egory" \     --text_column_delimiter "\n" \     --label_column_name stars \     --do_train \     --do_eval \     --ma...

[View in documentation](README.md_docs.md)

### `learning_rate`

Occurrences: 7

Context: ...th 128 \   --per_device_train_batch_size 32 \   --learning_rate 2e-5 \   --num_train_epochs 3 \   --output_dir /t...

[View in documentation](README.md_docs.md)

### `max_length`

Occurrences: 2

Context: .../bert-base-cased \   --task_name $TASK_NAME \   --max_length 128 \   --per_device_train_batch_size 32 \   --le...

[View in documentation](README.md_docs.md)

### `max_seq_length`

Occurrences: 5

Context: ...ame $TASK_NAME \   --do_train \   --do_eval \   --max_seq_length 128 \   --per_device_train_batch_size 32 \   --le...

[View in documentation](README.md_docs.md)

### `metric_name`

Occurrences: 2

Context: ...e ${subset} \     --shuffle_train_dataset \     --metric_name accuracy \     --text_column_name "review_title,r...

[View in documentation](README.md_docs.md)

### `model_name_or_path`

Occurrences: 7

Context: ...h export TASK_NAME=mrpc  python run_glue.py \   --model_name_or_path google-bert/bert-base-cased \   --task_name $TASK...

[View in documentation](README.md_docs.md)

### `num_train_epochs`

Occurrences: 7

Context: ...rain_batch_size 32 \   --learning_rate 2e-5 \   --num_train_epochs 3 \   --output_dir /tmp/$TASK_NAME/ ```  where ta...

[View in documentation](README.md_docs.md)

### `output_dir`

Occurrences: 7

Context: ...learning_rate 2e-5 \   --num_train_epochs 3 \   --output_dir /tmp/$TASK_NAME/ ```  where task name can be one ...

[View in documentation](README.md_docs.md)

### `per_device_train_batch_size`

Occurrences: 7

Context: ...rain \   --do_eval \   --max_seq_length 128 \   --per_device_train_batch_size 32 \   --learning_rate 2e-5 \   --num_train_epoch...

[View in documentation](README.md_docs.md)

### `product_category`

Occurrences: 1

Context: ...     --text_column_name "review_title,review_body,product_category" \     --text_column_delimiter "\n" \     --label...

[View in documentation](README.md_docs.md)

### `remove_splits`

Occurrences: 1

Context: ...e ${subset} \     --shuffle_train_dataset \     --remove_splits "unused" \     --metric_name f1 \     --text_colu...

[View in documentation](README.md_docs.md)

### `review_body`

Occurrences: 2

Context: ...e accuracy \     --text_column_name "review_title,review_body,product_category" \     --text_column_delimiter "...

[View in documentation](README.md_docs.md)

### `review_title`

Occurrences: 1

Context: ... --metric_name accuracy \     --text_column_name "review_title,review_body,product_category" \     --text_column...

[View in documentation](README.md_docs.md)

### `run_classification`

Occurrences: 4

Context: ...cation As an alternative, we can use the script [`run_classification.py`](./run_classification.py) to fine-tune models...

[View in documentation](README.md_docs.md)

### `run_glue`

Occurrences: 5

Context: ...on examples  ## GLUE tasks  Based on the script [`run_glue.py`](https://github.com/huggingface/transformers/...

[View in documentation](README.md_docs.md)

### `run_glue_no_trainer`

Occurrences: 4

Context: ...yTorch version, no Trainer  Based on the script [`run_glue_no_trainer.py`](https://github.com/huggingface/transformers/...

[View in documentation](README.md_docs.md)

### `run_xnli`

Occurrences: 3

Context: ...problem using it.  ## XNLI  Based on the script [`run_xnli.py`](https://github.com/huggingface/transformers/...

[View in documentation](README.md_docs.md)

### `save_steps`

Occurrences: 1

Context: ...ength 128 \   --output_dir /tmp/debug_xnli/ \   --save_steps -1 ```  Training with the previously defined hype...

[View in documentation](README.md_docs.md)

### `shuffle_train_dataset`

Occurrences: 2

Context: ...et} \     --dataset_config_name ${subset} \     --shuffle_train_dataset \     --metric_name accuracy \     --text_column_...

[View in documentation](README.md_docs.md)

### `task_name`

Occurrences: 3

Context: ...el_name_or_path google-bert/bert-base-cased \   --task_name $TASK_NAME \   --do_train \   --do_eval \   --max...

[View in documentation](README.md_docs.md)

### `text_column_delimiter`

Occurrences: 1

Context: ...eview_title,review_body,product_category" \     --text_column_delimiter "\n" \     --label_column_name stars \     --do_t...

[View in documentation](README.md_docs.md)

### `text_column_name`

Occurrences: 2

Context: ...rain_dataset \     --metric_name accuracy \     --text_column_name "review_title,review_body,product_category" \    ...

[View in documentation](README.md_docs.md)

### `train_language`

Occurrences: 1

Context: ...t-base-multilingual-cased \   --language de \   --train_language en \   --do_train \   --do_eval \   --per_device_...

[View in documentation](README.md_docs.md)

