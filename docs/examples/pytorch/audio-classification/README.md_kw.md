# Keywords: README.md

**File**: `examples/pytorch/audio-classification/README.md`
**Keywords extracted**: 35

---

## Keyword Index

### `CommonLanguage`

Occurrences: 1

Context: ...2-base) for 🌎 **Language Identification** on the [CommonLanguage dataset](https://huggingface.co/datasets/anton-l/...

[View in documentation](README.md_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...<!--- Copyright 2021 The HuggingFace Team. All rights reserved.  Licensed under the Ap...

[View in documentation](README.md_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ne-tune `Wav2Vec2` for audio classification using PyTorch.  Speech recognition models that have been pretra...

[View in documentation](README.md_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...ng_rate 3e-5 \     --max_length_seconds 1 \     --attention_mask False \     --warmup_steps 0.1 \     --num_train_...

[View in documentation](README.md_docs.md)

### `audio_column_name`

Occurrences: 1

Context: ...base \     --dataset_name common_language \     --audio_column_name audio \     --label_column_name language \     --...

[View in documentation](README.md_docs.md)

### `common_language`

Occurrences: 3

Context: ... dataset](https://huggingface.co/datasets/anton-l/common_language).  ```bash python run_audio_classification.py \  ...

[View in documentation](README.md_docs.md)

### `dataloader_num_workers`

Occurrences: 2

Context: ...s 4 \     --per_device_eval_batch_size 32 \     --dataloader_num_workers 4 \     --logging_strategy steps \     --logging_...

[View in documentation](README.md_docs.md)

### `dataset_config_name`

Occurrences: 1

Context: ...wav2vec2-base \     --dataset_name superb \     --dataset_config_name ks \     --output_dir wav2vec2-base-ft-keyword-sp...

[View in documentation](README.md_docs.md)

### `dataset_name`

Occurrences: 2

Context: ...model_name_or_path facebook/wav2vec2-base \     --dataset_name superb \     --dataset_config_name ks \     --out...

[View in documentation](README.md_docs.md)

### `do_eval`

Occurrences: 2

Context: ...ove_unused_columns False \     --do_train \     --do_eval \     --fp16 \     --learning_rate 3e-5 \     --m...

[View in documentation](README.md_docs.md)

### `do_train`

Occurrences: 2

Context: ...tting \     --remove_unused_columns False \     --do_train \     --do_eval \     --fp16 \     --learning_rat...

[View in documentation](README.md_docs.md)

### `eval_strategy`

Occurrences: 2

Context: ...g_strategy steps \     --logging_steps 10 \     --eval_strategy epoch \     --save_strategy epoch \     --load_be...

[View in documentation](README.md_docs.md)

### `gradient_accumulation_steps`

Occurrences: 2

Context: ... 5 \     --per_device_train_batch_size 32 \     --gradient_accumulation_steps 4 \     --per_device_eval_batch_size 32 \     --d...

[View in documentation](README.md_docs.md)

### `hub_model_id`

Occurrences: 1

Context: ...dio_classification.py \     --push_to_hub \     --hub_model_id <username/model_id> \     ... ```  ### Examples  ...

[View in documentation](README.md_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 1

Context: ...mber of labels in the dataset, you can specify `--ignore_mismatched_sizes` to adapt it.  ## Multi-GPU  The following comman...

[View in documentation](README.md_docs.md)

### `label_column_name`

Occurrences: 1

Context: ..._language \     --audio_column_name audio \     --label_column_name language \     --output_dir wav2vec2-base-lang-id...

[View in documentation](README.md_docs.md)

### `learning_rate`

Occurrences: 2

Context: ...  --do_train \     --do_eval \     --fp16 \     --learning_rate 3e-5 \     --max_length_seconds 1 \     --attenti...

[View in documentation](README.md_docs.md)

### `load_best_model_at_end`

Occurrences: 2

Context: ...trategy epoch \     --save_strategy epoch \     --load_best_model_at_end True \     --metric_for_best_model accuracy \    ...

[View in documentation](README.md_docs.md)

### `logging_steps`

Occurrences: 2

Context: ..._workers 4 \     --logging_strategy steps \     --logging_steps 10 \     --eval_strategy epoch \     --save_strat...

[View in documentation](README.md_docs.md)

### `logging_strategy`

Occurrences: 2

Context: ..._size 32 \     --dataloader_num_workers 4 \     --logging_strategy steps \     --logging_steps 10 \     --eval_strat...

[View in documentation](README.md_docs.md)

### `max_length_seconds`

Occurrences: 2

Context: ...l \     --fp16 \     --learning_rate 3e-5 \     --max_length_seconds 1 \     --attention_mask False \     --warmup_ste...

[View in documentation](README.md_docs.md)

### `metric_for_best_model`

Occurrences: 2

Context: ...epoch \     --load_best_model_at_end True \     --metric_for_best_model accuracy \     --save_total_limit 3 \     --seed ...

[View in documentation](README.md_docs.md)

### `model_doc`

Occurrences: 3

Context: ...av2Vec2](https://huggingface.co/transformers/main/model_doc/wav2vec2.html), [HuBERT](https://huggingface.co/t...

[View in documentation](README.md_docs.md)

### `model_id`

Occurrences: 1

Context: ...     --push_to_hub \     --hub_model_id <username/model_id> \     ... ```  ### Examples  The following table...

[View in documentation](README.md_docs.md)

### `model_name_or_path`

Occurrences: 2

Context: ...``bash python run_audio_classification.py \     --model_name_or_path facebook/wav2vec2-base \     --dataset_name super...

[View in documentation](README.md_docs.md)

### `num_train_epochs`

Occurrences: 2

Context: ...ntion_mask False \     --warmup_steps 0.1 \     --num_train_epochs 5 \     --per_device_train_batch_size 32 \     --...

[View in documentation](README.md_docs.md)

### `output_dir`

Occurrences: 2

Context: ...ame superb \     --dataset_config_name ks \     --output_dir wav2vec2-base-ft-keyword-spotting \     --remove_...

[View in documentation](README.md_docs.md)

### `per_device_eval_batch_size`

Occurrences: 2

Context: ... 32 \     --gradient_accumulation_steps 4 \     --per_device_eval_batch_size 32 \     --dataloader_num_workers 4 \     --loggi...

[View in documentation](README.md_docs.md)

### `per_device_train_batch_size`

Occurrences: 2

Context: ...rmup_steps 0.1 \     --num_train_epochs 5 \     --per_device_train_batch_size 32 \     --gradient_accumulation_steps 4 \     --...

[View in documentation](README.md_docs.md)

### `push_to_hub`

Occurrences: 3

Context: ...\     --save_total_limit 3 \     --seed 0 \     --push_to_hub ```  On a single V100 GPU (16GB), this script sho...

[View in documentation](README.md_docs.md)

### `remove_unused_columns`

Occurrences: 2

Context: ...put_dir wav2vec2-base-ft-keyword-spotting \     --remove_unused_columns False \     --do_train \     --do_eval \     --fp...

[View in documentation](README.md_docs.md)

### `run_audio_classification`

Occurrences: 3

Context: ...superb#ks) of the SUPERB dataset.  ```bash python run_audio_classification.py \     --model_name_or_path facebook/wav2vec2-b...

[View in documentation](README.md_docs.md)

### `save_strategy`

Occurrences: 2

Context: ...ging_steps 10 \     --eval_strategy epoch \     --save_strategy epoch \     --load_best_model_at_end True \     -...

[View in documentation](README.md_docs.md)

### `save_total_limit`

Occurrences: 2

Context: ...ue \     --metric_for_best_model accuracy \     --save_total_limit 3 \     --seed 0 \     --push_to_hub ```  On a si...

[View in documentation](README.md_docs.md)

### `warmup_steps`

Occurrences: 2

Context: ...th_seconds 1 \     --attention_mask False \     --warmup_steps 0.1 \     --num_train_epochs 5 \     --per_device...

[View in documentation](README.md_docs.md)

