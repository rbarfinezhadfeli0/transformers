# Keywords: README.md

**File**: `examples/pytorch/speech-pretraining/README.md`
**Keywords extracted**: 26

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...<!--- Copyright 2021 The HuggingFace Team. All rights reserved.  Licensed under the Ap...

[View in documentation](README.md_docs.md)

### `PreTraining`

Occurrences: 1

Context: ...nplaten/wav2vec2-pretrained-demo/reports/Wav2Vec2-PreTraining-Demo-Run--VmlldzoxMDk3MjAw?accessToken=oa05s1y57l...

[View in documentation](README.md_docs.md)

### `adam_epsilon`

Occurrences: 3

Context: ...\ 	--adam_beta1="0.9" \ 	--adam_beta2="0.98" \ 	--adam_epsilon="1e-06" \ 	--gradient_checkpointing \ 	--mask_tim...

[View in documentation](README.md_docs.md)

### `batch_size`

Occurrences: 4

Context: ... find good hyper-parameters for `learning_rate`, `batch_size`, `num_warmup_steps`, and the optimizer. A good m...

[View in documentation](README.md_docs.md)

### `dataset_config_names`

Occurrences: 4

Context: ...le of test runs with a smaller dataset, *i.e.* `--dataset_config_names clean clean`, `--dataset_split_names validation t...

[View in documentation](README.md_docs.md)

### `dataset_name`

Occurrences: 3

Context: ...aunch run_wav2vec2_pretraining_no_trainer.py \ 	--dataset_name="librispeech_asr" \ 	--dataset_config_names clean...

[View in documentation](README.md_docs.md)

### `dataset_split_names`

Occurrences: 4

Context: ..., *i.e.* `--dataset_config_names clean clean`, `--dataset_split_names validation test` to find good hyper-parameters fo...

[View in documentation](README.md_docs.md)

### `gradient_accumulation_steps`

Occurrences: 3

Context: ..._steps="20000" \ 	--num_warmup_steps="32000" \ 	--gradient_accumulation_steps="8" \ 	--learning_rate="0.005" \ 	--weight_decay=...

[View in documentation](README.md_docs.md)

### `gradient_checkpointing`

Occurrences: 3

Context: ...-adam_beta2="0.98" \ 	--adam_epsilon="1e-06" \ 	--gradient_checkpointing \ 	--mask_time_prob="0.65" \ 	--mask_time_length=...

[View in documentation](README.md_docs.md)

### `learning_rate`

Occurrences: 6

Context: ...lidation test` to find good hyper-parameters for `learning_rate`, `batch_size`, `num_warmup_steps`, and the optim...

[View in documentation](README.md_docs.md)

### `librispeech_asr`

Occurrences: 9

Context: ...l simply only on the validation and test data of [librispeech_asr](https://huggingface.co/datasets/librispeech_asr)...

[View in documentation](README.md_docs.md)

### `logging_steps`

Occurrences: 3

Context: ...ds="20.0" \ 	--min_duration_in_seconds="2.0" \ 	--logging_steps="1" \ 	--saving_steps="10000" \ 	--per_device_tra...

[View in documentation](README.md_docs.md)

### `mask_time_length`

Occurrences: 3

Context: ...ent_checkpointing \ 	--mask_time_prob="0.65" \ 	--mask_time_length="10" ```  The results of this run can be seen [he...

[View in documentation](README.md_docs.md)

### `mask_time_prob`

Occurrences: 3

Context: ..._epsilon="1e-06" \ 	--gradient_checkpointing \ 	--mask_time_prob="0.65" \ 	--mask_time_length="10" ```  The result...

[View in documentation](README.md_docs.md)

### `max_duration_in_seconds`

Occurrences: 4

Context: ...e, consider reducing `--batch_size` and/or the `--max_duration_in_seconds`.   ```bash accelerate launch run_wav2vec2_pretra...

[View in documentation](README.md_docs.md)

### `max_train_steps`

Occurrences: 3

Context: ...\ 	--output_dir="./wav2vec2-pretrained-demo" \ 	--max_train_steps="20000" \ 	--num_warmup_steps="32000" \ 	--gradie...

[View in documentation](README.md_docs.md)

### `min_duration_in_seconds`

Occurrences: 3

Context: ...y="0.01" \ 	--max_duration_in_seconds="20.0" \ 	--min_duration_in_seconds="2.0" \ 	--logging_steps="1" \ 	--saving_steps="1...

[View in documentation](README.md_docs.md)

### `model_doc`

Occurrences: 1

Context: ... a [Wav2Vec2](https://huggingface.co/transformers/model_doc/wav2vec2.html?highlight=wav2vec2) model from scra...

[View in documentation](README.md_docs.md)

### `model_name_or_path`

Occurrences: 3

Context: ...ean \ 	--dataset_split_names validation test \ 	--model_name_or_path="patrickvonplaten/wav2vec2-base-v2" \ 	--output_d...

[View in documentation](README.md_docs.md)

### `num_warmup_steps`

Occurrences: 4

Context: ...er-parameters for `learning_rate`, `batch_size`, `num_warmup_steps`, and the optimizer. A good metric to observe dur...

[View in documentation](README.md_docs.md)

### `output_dir`

Occurrences: 3

Context: ..._or_path="patrickvonplaten/wav2vec2-base-v2" \ 	--output_dir="./wav2vec2-pretrained-demo" \ 	--max_train_steps...

[View in documentation](README.md_docs.md)

### `per_device_eval_batch_size`

Occurrences: 3

Context: ..."10000" \ 	--per_device_train_batch_size="8" \ 	--per_device_eval_batch_size="8" \ 	--adam_beta1="0.9" \ 	--adam_beta2="0.98" ...

[View in documentation](README.md_docs.md)

### `per_device_train_batch_size`

Occurrences: 3

Context: ...-logging_steps="1" \ 	--saving_steps="10000" \ 	--per_device_train_batch_size="8" \ 	--per_device_eval_batch_size="8" \ 	--adam...

[View in documentation](README.md_docs.md)

### `preprocessing_only`

Occurrences: 1

Context: ... a first run in a **non-distributed** mode via `--preprocessing_only` so that  when running the model in **distributed...

[View in documentation](README.md_docs.md)

### `saving_steps`

Occurrences: 3

Context: ...tion_in_seconds="2.0" \ 	--logging_steps="1" \ 	--saving_steps="10000" \ 	--per_device_train_batch_size="8" \ 	-...

[View in documentation](README.md_docs.md)

### `weight_decay`

Occurrences: 3

Context: ...ulation_steps="8" \ 	--learning_rate="0.005" \ 	--weight_decay="0.01" \ 	--max_duration_in_seconds="20.0" \ 	--m...

[View in documentation](README.md_docs.md)

