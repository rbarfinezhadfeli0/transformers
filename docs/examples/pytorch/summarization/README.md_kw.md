# Keywords: README.md

**File**: `examples/pytorch/summarization/README.md`
**Keywords extracted**: 26

---

## Keyword Index

### `BartForConditionalGeneration`

Occurrences: 1

Context: ...legacy/seq2seq).  ### Supported Architectures  - `BartForConditionalGeneration` - `FSMTForConditionalGeneration` (translation on...

[View in documentation](README.md_docs.md)

### `DailyMail`

Occurrences: 1

Context: ...nt: `--source_prefix "summarize: "`.  We used CNN/DailyMail dataset in this example as `google-t5/t5-small` w...

[View in documentation](README.md_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...<!--- Copyright 2020 The HuggingFace Team. All rights reserved.  Licensed under the Ap...

[View in documentation](README.md_docs.md)

### `PegasusForConditionalGeneration`

Occurrences: 1

Context: ...artForConditionalGeneration` - `MarianMTModel` - `PegasusForConditionalGeneration` - `T5ForConditionalGeneration` - `MT5ForConditio...

[View in documentation](README.md_docs.md)

### `cnn_dailymail`

Occurrences: 4

Context: ...  --do_train \     --do_eval \     --dataset_name cnn_dailymail \     --dataset_config "3.0.0" \     --source_pre...

[View in documentation](README.md_docs.md)

### `dataset_config`

Occurrences: 4

Context: ...o_eval \     --dataset_name cnn_dailymail \     --dataset_config "3.0.0" \     --source_prefix "summarize: " \    ...

[View in documentation](README.md_docs.md)

### `dataset_name`

Occurrences: 5

Context: ...t5-small \     --do_train \     --do_eval \     --dataset_name cnn_dailymail \     --dataset_config "3.0.0" \   ...

[View in documentation](README.md_docs.md)

### `do_eval`

Occurrences: 2

Context: ..._path google-t5/t5-small \     --do_train \     --do_eval \     --dataset_name cnn_dailymail \     --datase...

[View in documentation](README.md_docs.md)

### `do_train`

Occurrences: 2

Context: ...  --model_name_or_path google-t5/t5-small \     --do_train \     --do_eval \     --dataset_name cnn_dailymai...

[View in documentation](README.md_docs.md)

### `finetune_trainer`

Occurrences: 1

Context: ...rojects/blob/main/bertabs/README.md. For the old `finetune_trainer.py` and related utils, see [`examples/legacy/seq2...

[View in documentation](README.md_docs.md)

### `loading_datasets`

Occurrences: 1

Context: ... please see: https://huggingface.co/docs/datasets/loading_datasets#json-files and you also will find examples of the...

[View in documentation](README.md_docs.md)

### `model_name_or_path`

Occurrences: 4

Context: ...task: ```bash python run_summarization.py \     --model_name_or_path google-t5/t5-small \     --do_train \     --do_ev...

[View in documentation](README.md_docs.md)

### `output_dir`

Occurrences: 4

Context: ....0.0" \     --source_prefix "summarize: " \     --output_dir /tmp/tst-summarization \     --per_device_train_b...

[View in documentation](README.md_docs.md)

### `path_to_csv_or_jsonlines_file`

Occurrences: 2

Context: ...    --do_train \     --do_eval \     --train_file path_to_csv_or_jsonlines_file \     --validation_file path_to_csv_or_jsonlines_...

[View in documentation](README.md_docs.md)

### `per_device_eval_batch_size`

Occurrences: 2

Context: ...ion \     --per_device_train_batch_size=4 \     --per_device_eval_batch_size=4 \     --predict_with_generate ```  Only T5 mode...

[View in documentation](README.md_docs.md)

### `per_device_train_batch_size`

Occurrences: 2

Context: ...\     --output_dir /tmp/tst-summarization \     --per_device_train_batch_size=4 \     --per_device_eval_batch_size=4 \     --pr...

[View in documentation](README.md_docs.md)

### `predict_with_generate`

Occurrences: 2

Context: ...ze=4 \     --per_device_eval_batch_size=4 \     --predict_with_generate ```  Only T5 models `google-t5/t5-small`, `google...

[View in documentation](README.md_docs.md)

### `run_summarization`

Occurrences: 4

Context: ...onalGeneration` - `MT5ForConditionalGeneration`  `run_summarization.py` is a lightweight example of how to download a...

[View in documentation](README.md_docs.md)

### `run_summarization_no_trainer`

Occurrences: 4

Context: ... \ ```  ## With Accelerate  Based on the script [`run_summarization_no_trainer.py`](https://github.com/huggingface/transformers/...

[View in documentation](README.md_docs.md)

### `source_prefix`

Occurrences: 5

Context: ..._dailymail \     --dataset_config "3.0.0" \     --source_prefix "summarize: " \     --output_dir /tmp/tst-summari...

[View in documentation](README.md_docs.md)

### `summary_column`

Occurrences: 4

Context: ...ile`, `--validation_file`, `--text_column` and `--summary_column` to match your setup:  ```bash python run_summari...

[View in documentation](README.md_docs.md)

### `summary_column_name`

Occurrences: 1

Context: ...xt_column text_column_name \     --summary_column summary_column_name \ ```  For example if the columns were:  ```csv i...

[View in documentation](README.md_docs.md)

### `text_column`

Occurrences: 4

Context: ...arguments `--train_file`, `--validation_file`, `--text_column` and `--summary_column` to match your setup:  ```...

[View in documentation](README.md_docs.md)

### `text_column_name`

Occurrences: 1

Context: ...of the columns to use:  ```bash     --text_column text_column_name \     --summary_column summary_column_name \ ``` ...

[View in documentation](README.md_docs.md)

### `train_file`

Occurrences: 2

Context: ..., after adjusting the values for the arguments `--train_file`, `--validation_file`, `--text_column` and `--sum...

[View in documentation](README.md_docs.md)

### `validation_file`

Occurrences: 2

Context: ...g the values for the arguments `--train_file`, `--validation_file`, `--text_column` and `--summary_column` to match...

[View in documentation](README.md_docs.md)

