# Keywords: README.md

**File**: `examples/pytorch/image-classification/README.md`
**Keywords extracted**: 43

---

## Keyword Index

### `AutoModelForImageClassification`

Occurrences: 2

Context: ...ase how to fine-tune any model supported by the [`AutoModelForImageClassification` API](https://huggingface.co/docs/transformers/ma...

[View in documentation](README.md_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...<!--- Copyright 2021 The HuggingFace Team. All rights reserved.  Licensed under the Ap...

[View in documentation](README.md_docs.md)

### `ImageFolder`

Occurrences: 3

Context: ...o_eval ```  Internally, the script will use the [`ImageFolder`](https://huggingface.co/docs/datasets/v2.0.0/en/...

[View in documentation](README.md_docs.md)

### `PyTorch`

Occurrences: 5

Context: ...cs/transformers/main/en/model_doc/swin)...) using PyTorch. They can be used to fine-tune models on both [da...

[View in documentation](README.md_docs.md)

### `ResNet`

Occurrences: 1

Context: ...o/docs/transformers/main/en/model_doc/convnext), [ResNet](https://huggingface.co/docs/transformers/main/en...

[View in documentation](README.md_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...cs/transformers/main_classes/trainer#transformers.TrainingArguments) of the `TrainingArguments`, which can be passed ...

[View in documentation](README.md_docs.md)

### `beans_outputs`

Occurrences: 1

Context: ...y \     --dataset_name beans \     --output_dir ./beans_outputs/ \     --remove_unused_columns False \     --labe...

[View in documentation](README.md_docs.md)

### `data_dir`

Occurrences: 1

Context: ...ocal folder dataset = load_dataset("imagefolder", data_dir="path_to_your_folder")  # example 2: local files ...

[View in documentation](README.md_docs.md)

### `data_files`

Occurrences: 3

Context: ... rar, zstd) dataset = load_dataset("imagefolder", data_files="path_to_zip_file")  # example 3: remote files (s...

[View in documentation](README.md_docs.md)

### `dataset_name`

Occurrences: 4

Context: ...``bash python run_image_classification.py \     --dataset_name beans \     --output_dir ./beans_outputs/ \     -...

[View in documentation](README.md_docs.md)

### `do_eval`

Occurrences: 2

Context: ...label_column_name labels \     --do_train \     --do_eval \     --push_to_hub \     --push_to_hub_model_id ...

[View in documentation](README.md_docs.md)

### `do_train`

Occurrences: 2

Context: ...ns False \     --label_column_name labels \     --do_train \     --do_eval \     --push_to_hub \     --push_...

[View in documentation](README.md_docs.md)

### `eval_strategy`

Occurrences: 1

Context: ...g_strategy steps \     --logging_steps 10 \     --eval_strategy epoch \     --save_strategy epoch \     --load_be...

[View in documentation](README.md_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 1

Context: ...mber of labels in the dataset, you can specify `--ignore_mismatched_sizes` to adapt it.  ### Using your own data  To use yo...

[View in documentation](README.md_docs.md)

### `image_classification_inference_widget`

Occurrences: 1

Context: ...ets/huggingface/documentation-images/resolve/main/image_classification_inference_widget.png" height="400" />  Try out the inference widge...

[View in documentation](README.md_docs.md)

### `image_column_name`

Occurrences: 1

Context: ...e launch run_image_classification_no_trainer.py --image_column_name img ```  This command is the same and will work f...

[View in documentation](README.md_docs.md)

### `image_process`

Occurrences: 2

Context: ...`](https://huggingface.co/docs/datasets/v2.0.0/en/image_process#imagefolder) feature which will automatically tur...

[View in documentation](README.md_docs.md)

### `label_column_name`

Occurrences: 1

Context: ...puts/ \     --remove_unused_columns False \     --label_column_name labels \     --do_train \     --do_eval \     --p...

[View in documentation](README.md_docs.md)

### `learning_rate`

Occurrences: 1

Context: ...    --push_to_hub_model_id vit-base-beans \     --learning_rate 2e-5 \     --num_train_epochs 5 \     --per_devic...

[View in documentation](README.md_docs.md)

### `load_best_model_at_end`

Occurrences: 1

Context: ...trategy epoch \     --save_strategy epoch \     --load_best_model_at_end True \     --save_total_limit 3 \     --seed 1337...

[View in documentation](README.md_docs.md)

### `load_dataset`

Occurrences: 5

Context: ...do the following:  ```python from datasets import load_dataset  # example 1: local folder dataset = load_dataset...

[View in documentation](README.md_docs.md)

### `logging_steps`

Occurrences: 1

Context: ...tch_size 8 \     --logging_strategy steps \     --logging_steps 10 \     --eval_strategy epoch \     --save_strat...

[View in documentation](README.md_docs.md)

### `logging_strategy`

Occurrences: 1

Context: ...ze 8 \     --per_device_eval_batch_size 8 \     --logging_strategy steps \     --logging_steps 10 \     --eval_strat...

[View in documentation](README.md_docs.md)

### `main_classes`

Occurrences: 2

Context: ...ner API](https://huggingface.co/docs/transformers/main_classes/trainer) to automatically take care of the traini...

[View in documentation](README.md_docs.md)

### `model_doc`

Occurrences: 5

Context: ...(https://huggingface.co/docs/transformers/main/en/model_doc/auto#transformers.AutoModelForImageClassification...

[View in documentation](README.md_docs.md)

### `model_name_or_path`

Occurrences: 1

Context: ...lace the model and dataset by simply setting the `model_name_or_path` and `dataset_name` arguments respectively, with ...

[View in documentation](README.md_docs.md)

### `name_of_your_dataset`

Occurrences: 2

Context: ... login command in a terminal dataset.push_to_hub("name_of_your_dataset")  # if you want to push to a private repo, simpl...

[View in documentation](README.md_docs.md)

### `num_train_epochs`

Occurrences: 1

Context: ...vit-base-beans \     --learning_rate 2e-5 \     --num_train_epochs 5 \     --per_device_train_batch_size 8 \     --p...

[View in documentation](README.md_docs.md)

### `output_dir`

Occurrences: 2

Context: ...ssification.py \     --dataset_name beans \     --output_dir ./beans_outputs/ \     --remove_unused_columns Fa...

[View in documentation](README.md_docs.md)

### `path_to_your_folder`

Occurrences: 1

Context: ...r dataset = load_dataset("imagefolder", data_dir="path_to_your_folder")  # example 2: local files (supported formats ar...

[View in documentation](README.md_docs.md)

### `path_to_zip_file`

Occurrences: 1

Context: ...dataset = load_dataset("imagefolder", data_files="path_to_zip_file")  # example 3: remote files (supported formats a...

[View in documentation](README.md_docs.md)

### `per_device_eval_batch_size`

Occurrences: 1

Context: ...s 5 \     --per_device_train_batch_size 8 \     --per_device_eval_batch_size 8 \     --logging_strategy steps \     --logging_...

[View in documentation](README.md_docs.md)

### `per_device_train_batch_size`

Occurrences: 1

Context: ...ning_rate 2e-5 \     --num_train_epochs 5 \     --per_device_train_batch_size 8 \     --per_device_eval_batch_size 8 \     --lo...

[View in documentation](README.md_docs.md)

### `push_to_hub`

Occurrences: 4

Context: ...e labels \     --do_train \     --do_eval \     --push_to_hub \     --push_to_hub_model_id vit-base-beans \    ...

[View in documentation](README.md_docs.md)

### `push_to_hub_model_id`

Occurrences: 2

Context: ...train \     --do_eval \     --push_to_hub \     --push_to_hub_model_id vit-base-beans \     --learning_rate 2e-5 \     -...

[View in documentation](README.md_docs.md)

### `remove_unused_columns`

Occurrences: 2

Context: ...beans \     --output_dir ./beans_outputs/ \     --remove_unused_columns False \     --label_column_name labels \     --do...

[View in documentation](README.md_docs.md)

### `run_image_classification`

Occurrences: 6

Context: ...# PyTorch version, Trainer  Based on the script [`run_image_classification.py`](https://github.com/huggingface/transformers/...

[View in documentation](README.md_docs.md)

### `run_image_classification_no_trainer`

Occurrences: 3

Context: ...yTorch version, no Trainer  Based on the script [`run_image_classification_no_trainer.py`](https://github.com/huggingface/transformers/...

[View in documentation](README.md_docs.md)

### `save_strategy`

Occurrences: 1

Context: ...ging_steps 10 \     --eval_strategy epoch \     --save_strategy epoch \     --load_best_model_at_end True \     -...

[View in documentation](README.md_docs.md)

### `save_total_limit`

Occurrences: 1

Context: ...epoch \     --load_best_model_at_end True \     --save_total_limit 3 \     --seed 1337 ```  👀 See the results here: ...

[View in documentation](README.md_docs.md)

### `train_dir`

Occurrences: 2

Context: ...: - you can either provide your own folders as `--train_dir` and/or `--validation_dir` arguments - you can up...

[View in documentation](README.md_docs.md)

### `train_val_split`

Occurrences: 1

Context: ... sets   - To control the split amount, use the `--train_val_split` flag.   - To provide your own validation split i...

[View in documentation](README.md_docs.md)

### `validation_dir`

Occurrences: 2

Context: ...ovide your own folders as `--train_dir` and/or `--validation_dir` arguments - you can upload your dataset to the h...

[View in documentation](README.md_docs.md)

