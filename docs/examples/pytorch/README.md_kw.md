# Keywords: README.md

**File**: `examples/pytorch/README.md`
**Keywords extracted**: 64

---

## Keyword Index

### `HuggingFace`

Occurrences: 2

Context: ...<!--- Copyright 2020 The HuggingFace Team. All rights reserved. Licensed under the Apa...

[View in documentation](README.md_docs.md)

### `ImageNet`

Occurrences: 1

Context: .../tree/main/examples/pytorch/image-pretraining) | [ImageNet-1k](https://huggingface.co/datasets/imagenet-1k) ...

[View in documentation](README.md_docs.md)

### `NeptuneCallback`

Occurrences: 5

Context: ...```  Next, in your model training script, import `NeptuneCallback`:  ```python from transformers.integrations impor...

[View in documentation](README.md_docs.md)

### `PyTorch`

Occurrences: 5

Context: ...ained examples of use of 🤗 Transformers using the PyTorch backend, organized by ML task.  ## The Big Table ...

[View in documentation](README.md_docs.md)

### `TensorBoard`

Occurrences: 1

Context: ... code. The following are currently supported:  * [TensorBoard](https://www.tensorflow.org/tensorboard) * [Weigh...

[View in documentation](README.md_docs.md)

### `TrainingArguments`

Occurrences: 7

Context: ...eckpoint in the value of `output_dir` passed via `TrainingArguments`. 2. If `resume_from_checkpoint` is a path to a s...

[View in documentation](README.md_docs.md)

### `WikiText`

Occurrences: 1

Context: .../tree/main/examples/pytorch/language-modeling) | [WikiText-2](https://huggingface.co/datasets/wikitext) | ✅ ...

[View in documentation](README.md_docs.md)

### `all_arguments_of_the_script`

Occurrences: 2

Context: ...ode number_of_gpu_you_have path_to_script.py \ 	--all_arguments_of_the_script ```  As an example, here is how you would fine-tu...

[View in documentation](README.md_docs.md)

### `args_to_script`

Occurrences: 1

Context: ...th  ```bash accelerate launch path_to_script.py --args_to_script ```  ## Logging & Experiment tracking  You can ea...

[View in documentation](README.md_docs.md)

### `audio_classification`

Occurrences: 1

Context: ...m/github/huggingface/notebooks/blob/main/examples/audio_classification.ipynb) | [**`image-pretraining`**](https://github...

[View in documentation](README.md_docs.md)

### `base_namespace`

Occurrences: 1

Context: ...PC"],  # tags help you manage runs in Neptune     base_namespace="callback",  # the default is "finetuning"     lo...

[View in documentation](README.md_docs.md)

### `capture_hardware_metrics`

Occurrences: 1

Context: ... # other options are "last", "same", and None     capture_hardware_metrics = False,  # additional keyword arguments for a Ne...

[View in documentation](README.md_docs.md)

### `comet_ml`

Occurrences: 4

Context: ...ai/integrations/huggingface).  ### Comet  To use `comet_ml`, install the Python package with:  ```bash pip i...

[View in documentation](README.md_docs.md)

### `common_voice`

Occurrences: 1

Context: ... | [Common Voice](https://huggingface.co/datasets/common_voice) | ✅ | - |✅ | [![Open In Colab](https://colab.res...

[View in documentation](README.md_docs.md)

### `do_eval`

Occurrences: 2

Context: ...g \     --task_name mnli \     --do_train \     --do_eval \     --max_seq_length 128 \     --per_device_tra...

[View in documentation](README.md_docs.md)

### `do_train`

Occurrences: 2

Context: ...whole-word-masking \     --task_name mnli \     --do_train \     --do_eval \     --max_seq_length 128 \     ...

[View in documentation](README.md_docs.md)

### `ds_first_steps`

Occurrences: 1

Context: ...ps://clear.ml/docs/latest/docs/getting_started/ds/ds_first_steps) * [DVCLive](https://dvc.org/doc/dvclive/ml-frame...

[View in documentation](README.md_docs.md)

### `env_vars`

Occurrences: 1

Context: ...iables](https://clear.ml/docs/latest/docs/configs/env_vars). ...

[View in documentation](README.md_docs.md)

### `eval_steps`

Occurrences: 1

Context: ...-distilbert-mrpc",     eval_strategy="steps",     eval_steps=20,     report_to="neptune", )  trainer = Trainer...

[View in documentation](README.md_docs.md)

### `eval_strategy`

Occurrences: 1

Context: ...uments(     "quick-training-distilbert-mrpc",     eval_strategy="steps",     eval_steps=20,     report_to="neptun...

[View in documentation](README.md_docs.md)

### `getting_started`

Occurrences: 1

Context: ...ce) * [ClearML](https://clear.ml/docs/latest/docs/getting_started/ds/ds_first_steps) * [DVCLive](https://dvc.org/do...

[View in documentation](README.md_docs.md)

### `hub_model_id`

Occurrences: 3

Context: ....  To specify a given repository name, use the `--hub_model_id` argument. You will need to specify the whole rep...

[View in documentation](README.md_docs.md)

### `hub_token`

Occurrences: 1

Context: ... pass along your authentication token with the `--hub_token` argument. - the `output_dir` you pick will eithe...

[View in documentation](README.md_docs.md)

### `image_classification`

Occurrences: 1

Context: ...m/github/huggingface/notebooks/blob/main/examples/image_classification.ipynb) | [**`semantic-segmentation`**](https://gi...

[View in documentation](README.md_docs.md)

### `language_modeling`

Occurrences: 1

Context: ...m/github/huggingface/notebooks/blob/main/examples/language_modeling.ipynb) | [**`multiple-choice`**](https://github.c...

[View in documentation](README.md_docs.md)

### `learning_rate`

Occurrences: 2

Context: ...128 \     --per_device_train_batch_size 8 \     --learning_rate 2e-5 \     --num_train_epochs 3.0 \     --output_...

[View in documentation](README.md_docs.md)

### `log_checkpoints`

Occurrences: 1

Context: ...ce="callback",  # the default is "finetuning"     log_checkpoints = "best",  # other options are "last", "same", an...

[View in documentation](README.md_docs.md)

### `main_classes`

Occurrences: 1

Context: ...[Trainer API](https://huggingface.co/transformers/main_classes/trainer.html). To launch one of them on _n_ GPUs,...

[View in documentation](README.md_docs.md)

### `max_eval_samples`

Occurrences: 1

Context: ...ification/run_ner.py \ --max_train_samples 50 \ --max_eval_samples 50 \ --max_predict_samples 50 \ [...] ```  Most e...

[View in documentation](README.md_docs.md)

### `max_predict_samples`

Occurrences: 1

Context: ...-max_train_samples 50 \ --max_eval_samples 50 \ --max_predict_samples 50 \ [...] ```  Most example scripts should have ...

[View in documentation](README.md_docs.md)

### `max_seq_length`

Occurrences: 2

Context: ...ame mnli \     --do_train \     --do_eval \     --max_seq_length 128 \     --per_device_train_batch_size 8 \     -...

[View in documentation](README.md_docs.md)

### `max_train_samples`

Occurrences: 1

Context: ...mples/pytorch/token-classification/run_ner.py \ --max_train_samples 50 \ --max_eval_samples 50 \ --max_predict_sample...

[View in documentation](README.md_docs.md)

### `mnli_output`

Occurrences: 2

Context: ...   --num_train_epochs 3.0 \     --output_dir /tmp/mnli_output/ ```  If you have a GPU with mixed precision capa...

[View in documentation](README.md_docs.md)

### `model_name_or_path`

Occurrences: 2

Context: ...er_node 8 text-classification/run_glue.py \     --model_name_or_path google-bert/bert-large-uncased-whole-word-masking...

[View in documentation](README.md_docs.md)

### `multi_lingual_speech_recognition`

Occurrences: 1

Context: ...m/github/huggingface/notebooks/blob/main/examples/multi_lingual_speech_recognition.ipynb) | [**`audio-classification`**](https://git...

[View in documentation](README.md_docs.md)

### `multiple_choice`

Occurrences: 1

Context: ...m/github/huggingface/notebooks/blob/main/examples/multiple_choice.ipynb) | [**`question-answering`**](https://githu...

[View in documentation](README.md_docs.md)

### `neptune_callback`

Occurrences: 3

Context: ...ng options, create a Neptune callback:  ```python neptune_callback = NeptuneCallback() ```  To add more detail to th...

[View in documentation](README.md_docs.md)

### `nproc_per_node`

Occurrences: 2

Context: ... the following command:  ```bash torchrun \     --nproc_per_node number_of_gpu_you_have path_to_script.py \ 	--all...

[View in documentation](README.md_docs.md)

### `num_cores`

Occurrences: 3

Context: ...TPU cores without any boilerplate. Just pass a `--num_cores` flag to this script, then your regular training ...

[View in documentation](README.md_docs.md)

### `num_tpu_you_have`

Occurrences: 1

Context: ...buted`):  ```bash python xla_spawn.py --num_cores num_tpu_you_have \     path_to_script.py \ 	--all_arguments_of_the...

[View in documentation](README.md_docs.md)

### `num_train_epochs`

Occurrences: 2

Context: ...n_batch_size 8 \     --learning_rate 2e-5 \     --num_train_epochs 3.0 \     --output_dir /tmp/mnli_output/ ```  If ...

[View in documentation](README.md_docs.md)

### `number_of_gpu_you_have`

Occurrences: 1

Context: ...command:  ```bash torchrun \     --nproc_per_node number_of_gpu_you_have path_to_script.py \ 	--all_arguments_of_the_scrip...

[View in documentation](README.md_docs.md)

### `object_detection`

Occurrences: 1

Context: ...e/notebooks/blob/main/transformers_doc/en/pytorch/object_detection.ipynb) | [**`instance-segmentation`**](https://gi...

[View in documentation](README.md_docs.md)

### `output_dir`

Occurrences: 5

Context: ...ill look for the last checkpoint in the value of `output_dir` passed via `TrainingArguments`. 2. If `resume_fr...

[View in documentation](README.md_docs.md)

### `path_to_a_specific_checkpoint`

Occurrences: 1

Context: ...int like this:  1. Pass `--resume_from_checkpoint path_to_a_specific_checkpoint` to resume training from that checkpoint folder. ...

[View in documentation](README.md_docs.md)

### `path_to_script`

Occurrences: 3

Context: ...run \     --nproc_per_node number_of_gpu_you_have path_to_script.py \ 	--all_arguments_of_the_script ```  As an ex...

[View in documentation](README.md_docs.md)

### `per_device_train_batch_size`

Occurrences: 2

Context: ...     --do_eval \     --max_seq_length 128 \     --per_device_train_batch_size 8 \     --learning_rate 2e-5 \     --num_train_ep...

[View in documentation](README.md_docs.md)

### `push_to_hub`

Occurrences: 1

Context: ...ub](https://huggingface.co/models) by adding a `--push_to_hub` argument. It will then create a repository with ...

[View in documentation](README.md_docs.md)

### `question_answering`

Occurrences: 1

Context: ...m/github/huggingface/notebooks/blob/main/examples/question_answering.ipynb) | [**`summarization`**](https://github.com...

[View in documentation](README.md_docs.md)

### `report_to`

Occurrences: 6

Context: ... enable logging to W&B, include `"wandb"` in the `report_to` of your `TrainingArguments` or script. Or just p...

[View in documentation](README.md_docs.md)

### `report_to_all`

Occurrences: 1

Context: ...ainingArguments` or script. Or just pass along `--report_to_all` if you have `wandb` installed.  Whenever you use...

[View in documentation](README.md_docs.md)

### `resume_from_checkpoint`

Occurrences: 4

Context: ...from a previous checkpoint like this:  1. Pass `--resume_from_checkpoint path_to_a_specific_checkpoint` to resume training...

[View in documentation](README.md_docs.md)

### `run_glue`

Occurrences: 4

Context: ...) on the text classification MNLI task using the `run_glue` script, with 8 GPUs:  ```bash torchrun \     --n...

[View in documentation](README.md_docs.md)

### `run_name`

Occurrences: 1

Context: ...| Organize runs by project |  Set run names with `run_name` argument present in scripts or as part of `Train...

[View in documentation](README.md_docs.md)

### `run_ner`

Occurrences: 2

Context: ...ch: ```bash examples/pytorch/token-classification/run_ner.py \ --max_train_samples 50 \ --max_eval_samples ...

[View in documentation](README.md_docs.md)

### `semantic_segmentation`

Occurrences: 1

Context: ...m/github/huggingface/notebooks/blob/main/examples/semantic_segmentation.ipynb) | [**`object-detection`**](https://github....

[View in documentation](README.md_docs.md)

### `speech_recognition`

Occurrences: 1

Context: ...m/github/huggingface/notebooks/blob/main/examples/speech_recognition.ipynb) | [**`multi-lingual speech-recognition`**]...

[View in documentation](README.md_docs.md)

### `task_name`

Occurrences: 2

Context: ...ert/bert-large-uncased-whole-word-masking \     --task_name mnli \     --do_train \     --do_eval \     --max...

[View in documentation](README.md_docs.md)

### `text_classification`

Occurrences: 1

Context: ...m/github/huggingface/notebooks/blob/main/examples/text_classification.ipynb) | [**`text-generation`**](https://github.c...

[View in documentation](README.md_docs.md)

### `timit_asr`

Occurrences: 1

Context: ...nition) | [TIMIT](https://huggingface.co/datasets/timit_asr) | ✅ | - |✅ | [![Open In Colab](https://colab.res...

[View in documentation](README.md_docs.md)

### `token_classification`

Occurrences: 1

Context: ...m/github/huggingface/notebooks/blob/main/examples/token_classification.ipynb) | [**`translation`**](https://github.com/h...

[View in documentation](README.md_docs.md)

### `training_args`

Occurrences: 4

Context: ...e `report_to` argument to `"neptune"`:  ```python training_args = TrainingArguments(     "quick-training-distilbe...

[View in documentation](README.md_docs.md)

### `transformers_doc`

Occurrences: 1

Context: ...google.com/github/huggingface/notebooks/blob/main/transformers_doc/en/pytorch/object_detection.ipynb) | [**`instance...

[View in documentation](README.md_docs.md)

### `xla_spawn`

Occurrences: 4

Context: ..., we provide a very simple launcher script named [xla_spawn.py](https://github.com/huggingface/transformers/t...

[View in documentation](README.md_docs.md)

