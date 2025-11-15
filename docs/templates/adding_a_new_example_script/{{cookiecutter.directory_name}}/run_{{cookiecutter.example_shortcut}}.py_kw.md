# Keywords: run_{{cookiecutter.example_shortcut}}.py

**File**: `templates/adding_a_new_example_script/{{cookiecutter.directory_name}}/run_{{cookiecutter.example_shortcut}}.py`
**Keywords extracted**: 178

---

## Keyword Index

### `Accelerator`

Occurrences: 2

Context: ... tqdm  import transformers from accelerate import Accelerator from transformers import (     CONFIG_MAPPING,   ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ...endif %}  def parse_args():     parser = argparse.ArgumentParser(description="Finetune a transformers model on a t...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `AutoConfig`

Occurrences: 8

Context: ...port (     CONFIG_MAPPING,     MODEL_MAPPING,     AutoConfig,     {{cookiecutter.model_class}},     AutoTokeni...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `AutoModelForSequenceClassification`

Occurrences: 2

Context: ...e=model_args.trust_remote_code,     )     model = AutoModelForSequenceClassification.from_pretrained(         model_args.model_name_or...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `AutoTokenizer`

Occurrences: 8

Context: ...AutoConfig,     {{cookiecutter.model_class}},     AutoTokenizer,     DataCollatorWithPadding,     HfArgumentParse...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `DataCollatorWithPadding`

Occurrences: 5

Context: ...ookiecutter.model_class}},     AutoTokenizer,     DataCollatorWithPadding,     HfArgumentParser,     Trainer,     TrainingA...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `DataFrame`

Occurrences: 2

Context: ...r custom dataset (from files, python dict, pandas DataFrame, etc) at     # https://huggingface.co/docs/datase...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `DataLoader`

Occurrences: 3

Context: ...dataset, load_metric from torch.utils.data import DataLoader from tqdm.auto import tqdm  import transformers f...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `DataLoaders`

Occurrences: 1

Context: ...he training set: {train_dataset[index]}.")      # DataLoaders creation:     if args.pad_to_max_length:         ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `DataTrainingArguments`

Occurrences: 2

Context: ...)         },     ) {% endif %}   @dataclass class DataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `Dataset`

Occurrences: 1

Context: ...les is not None:             # Select Sample from Dataset             train_dataset = train_dataset.select(...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `HfArgumentParser`

Occurrences: 2

Context: ...  AutoTokenizer,     DataCollatorWithPadding,     HfArgumentParser,     Trainer,     TrainingArguments,     default_...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 {{cookiecutter.authors}} and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...decay and the other not.     no_decay = ["bias", "LayerNorm.weight"]     optimizer_grouped_parameters = [    ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `ModelArguments`

Occurrences: 3

Context: ... conf in MODEL_CONFIG_CLASSES)   @dataclass class ModelArguments:     """     Arguments pertaining to which model/...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `Optional`

Occurrences: 18

Context: ...lasses import dataclass, field from typing import Optional, List  import datasets import torch from datasets...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...  AutoTokenizer,     DataCollatorWithPadding,     PreTrainedConfig,     SchedulerType,     default_data_collator,   ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `SchedulerType`

Occurrences: 2

Context: ...ataCollatorWithPadding,     PreTrainedConfig,     SchedulerType,     default_data_collator,     get_scheduler,   ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )      log_level = training_arg...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...thPadding,     HfArgumentParser,     Trainer,     TrainingArguments,     default_data_collator,     set_seed, ) from ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...lf.test_file is None         ):             raise ValueError("Need either a dataset name or a training/validat...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `__post_init__`

Occurrences: 1

Context: ...        "value if set."         },     )      def __post_init__(self):         if (             self.dataset_name...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `_mp_fn`

Occurrences: 1

Context: ...ode for saving predictions according to task  def _mp_fn(index):     # For xla_spawn (TPUs)     main()   i...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `accelerate`

Occurrences: 1

Context: ...m tqdm.auto import tqdm  import transformers from accelerate import Accelerator from transformers import (    ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `add_argument`

Occurrences: 23

Context: ... model on a text classification task")     parser.add_argument(         "--dataset_name",         type=str,     ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `add_batch`

Occurrences: 1

Context: ... outputs.logits.argmax(dim=-1)             metric.add_batch(                 predictions=accelerator.gather(p...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `another`

Occurrences: 2

Context: ...by this script. "             "You can do it from another script, save it, and load it from here, using --t...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...f cookiecutter.with_trainer == "False" %}  import argparse import logging import math import os import rando...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ..._dataset, shuffle=True, collate_fn=data_collator, batch_size=args.per_device_train_batch_size     )     eval_d...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `cache_dir`

Occurrences: 14

Context: ...or path if not the same as model_name"}     )     cache_dir: Optional[str] = field(         default=None, met...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `can_train_from_scratch`

Occurrences: 10

Context: ...logging.getLogger(__name__)   {%- if cookiecutter.can_train_from_scratch == "True" %} # You should update this to your par...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `class`

Occurrences: 3

Context: ...pe for conf in MODEL_CONFIG_CLASSES)   @dataclass class ModelArguments:     """     Arguments pertaining ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `collate_fn`

Occurrences: 2

Context: ... DataLoader(         train_dataset, shuffle=True, collate_fn=data_collator, batch_size=args.per_device_train_b...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `column_names`

Occurrences: 13

Context: ...the texts.     if training_args.do_train:         column_names = raw_datasets["train"].column_names     elif tra...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `completed_steps`

Occurrences: 3

Context: ...isable=not accelerator.is_local_main_process)     completed_steps = 0      for epoch in range(args.num_train_epochs...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `config_kwargs`

Occurrences: 3

Context: ...kiecutter.can_train_from_scratch == "True" %}     config_kwargs = {         "cache_dir": model_args.cache_dir,   ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `config_name`

Occurrences: 10

Context: ... the list: " + ", ".join(MODEL_TYPES)},     )     config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `constant_with_warmup`

Occurrences: 1

Context: ...cosine_with_restarts", "polynomial", "constant", "constant_with_warmup"],     )     parser.add_argument(         "--num_...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `cosine_with_restarts`

Occurrences: 1

Context: ...e to use.",         choices=["linear", "cosine", "cosine_with_restarts", "polynomial", "constant", "constant_with_warmup...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `data_args`

Occurrences: 34

Context: ...arse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_file(json_file...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `data_collator`

Occurrences: 7

Context: ...ite_cache,             )      # Data collator     data_collator=default_data_collator if not training_args.fp16 e...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `data_files`

Occurrences: 11

Context: ...gs.trust_remote_code,         )     else:         data_files = {}         if data_args.train_file is not None:...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...math import os import sys from dataclasses import dataclass, field from typing import Optional, List  import ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ort logging import math import os import sys from dataclasses import dataclass, field from typing import Option...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `dataset`

Occurrences: 24

Context: ... default=None, metadata={"help": "The name of the dataset to use (via the datasets library)."}     )     da...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `dataset_config_name`

Occurrences: 4

Context: ...et to use (via the datasets library)."}     )     dataset_config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `dataset_name`

Occurrences: 7

Context: ...put our model for training and eval.     """      dataset_name: Optional[str] = field(         default=None, met...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `datasets`

Occurrences: 25

Context: ..., field from typing import Optional, List  import datasets import torch from datasets import load_dataset  i...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `default_data_collator`

Occurrences: 4

Context: ...ntParser,     Trainer,     TrainingArguments,     default_data_collator,     set_seed, ) from transformers.trainer_utils ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `do_eval`

Occurrences: 5

Context: ...sets["train"].column_names     elif training_args.do_eval:         column_names = raw_datasets["validation"...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `do_predict`

Occurrences: 4

Context: ..."validation"].column_names     elif training_args.do_predict:         column_names = raw_datasets["test"].colu...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `do_train`

Occurrences: 5

Context: ...t we tokenize all the texts.     if training_args.do_train:         column_names = raw_datasets["train"].col...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `enable_default_handler`

Occurrences: 1

Context: ...rbosity(log_level)     transformers.utils.logging.enable_default_handler()     transformers.utils.logging.enable_explicit_...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `enable_explicit_format`

Occurrences: 1

Context: ..._default_handler()     transformers.utils.logging.enable_explicit_format()      # Log on each process the small summary:  ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `eval_dataloader`

Occurrences: 4

Context: ...h_size=args.per_device_train_batch_size     )     eval_dataloader = DataLoader(eval_dataset, collate_fn=data_collat...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `eval_dataset`

Occurrences: 11

Context: ...--do_eval requires a validation dataset")         eval_dataset = raw_datasets["validation"]         # Selecting ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `eval_metric`

Occurrences: 2

Context: ...r.gather(batch["labels"]),             )          eval_metric = metric.compute()         logger.info(f"epoch {e...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `eval_samples`

Occurrences: 1

Context: ... not None else len(eval_dataset)         metrics["eval_samples"] = min(max_eval_samples, len(eval_dataset))     ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `example_name`

Occurrences: 2

Context: ...e-tuning a 🤗 Transformers model on {{cookiecutter.example_name}}. """ # You can also adapt this script on your o...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...is not None:         os.makedirs(args.output_dir, exist_ok=True)      return args   def main():     args = p...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `files`

Occurrences: 7

Context: ...en to use as HTTP bearer authorization for remote files. If not specified, will use the token "          ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `finetuning_task`

Occurrences: 2

Context: ...nt if you have a certain number of labels         finetuning_task=data_args.task_name,         cache_dir=model_args...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `from_config`

Occurrences: 2

Context: ...ch")         model = {{cookiecutter.model_class}}.from_config(config)      model.resize_token_embeddings(len(to...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `from_pretrained`

Occurrences: 18

Context: ...izer     #     # Distributed training:     # The .from_pretrained methods guarantee that only one local process can...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `from_tf`

Occurrences: 4

Context: ...       model_args.model_name_or_path,             from_tf=bool(".ckpt" in model_args.model_name_or_path),  ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `get_last_checkpoint`

Occurrences: 1

Context: ...et_seed, ) from transformers.trainer_utils import get_last_checkpoint   logger = logging.getLogger(__name__)   {%- if c...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...ys.stdout)],     )      log_level = training_args.get_process_log_level()     logger.setLevel(log_level)     datasets.uti...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `get_scheduler`

Occurrences: 2

Context: ...    SchedulerType,     default_data_collator,     get_scheduler,     set_seed, )   logger = logging.getLogger(__n...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 6

Context: ...ochs.",     )     parser.add_argument(         "--gradient_accumulation_steps",         type=int,         default=1,         he...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `here`

Occurrences: 2

Context: ...it from another script, save it, and load it from here, using --tokenizer_name."         )      if model...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `huggingface.co`

Occurrences: 8

Context: ...nt to store the pretrained models downloaded from huggingface.co"}     )     use_fast_tokenizer: bool = field(    ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `is_local_main_process`

Occurrences: 4

Context: ...ne to log things on the screen.     # accelerator.is_local_main_process is only True for one process per machine.     log...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `json_file`

Occurrences: 1

Context: ...data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:         m...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `learning_rate`

Occurrences: 2

Context: ...ader.",     )     parser.add_argument(         "--learning_rate",         type=float,         default=5e-5,      ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `load_dataset`

Occurrences: 8

Context: ...import datasets import torch from datasets import load_dataset  import transformers from transformers import (  ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `load_from_cache_file`

Occurrences: 3

Context: ...emove_columns=[text_column_name],                 load_from_cache_file=not data_args.overwrite_cache,             )     ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `load_metric`

Occurrences: 2

Context: ...mport datasets from datasets import load_dataset, load_metric from torch.utils.data import DataLoader from tqdm...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `loading_datasets`

Occurrences: 2

Context: ...tc) at     # https://huggingface.co/docs/datasets/loading_datasets.      # Load pretrained model and tokenizer     #...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `local_process_index`

Occurrences: 1

Context: ...r.warning(         f"Process rank: {training_args.local_process_index}, device: {training_args.device}, n_gpu: {trainin...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `log_level`

Occurrences: 4

Context: ...s=[logging.StreamHandler(sys.stdout)],     )      log_level = training_args.get_process_log_level()     logge...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `log_metrics`

Occurrences: 3

Context: ...ain_samples, len(train_dataset))          trainer.log_metrics("train", metrics)         trainer.save_metrics("t...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `logging`

Occurrences: 20

Context: ...if cookiecutter.with_trainer == "True" %}  import logging import math import os import sys from dataclasses...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `lr_scheduler`

Occurrences: 2

Context: ...ax_train_steps / num_update_steps_per_epoch)      lr_scheduler = get_scheduler(         name=args.lr_scheduler_t...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `lr_scheduler_type`

Occurrences: 2

Context: ...pass.",     )     parser.add_argument(         "--lr_scheduler_type",         type=SchedulerType,         default="li...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `main_process_first`

Occurrences: 3

Context: ...train dataset in batch         with training_args.main_process_first(desc="train dataset map tokenization"):          ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `math`

Occurrences: 5

Context: ....with_trainer == "True" %}  import logging import math import os import sys from dataclasses import data...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `max_eval_samples`

Occurrences: 7

Context: ...             "value if set."         },     )     max_eval_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `max_length`

Occurrences: 6

Context: ...rn tokenizer(examples[text_column_name], padding="max_length", truncation=True)      if training_args.do_train...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `max_predict_samples`

Occurrences: 7

Context: ...             "value if set."         },     )     max_predict_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `max_train_samples`

Occurrences: 7

Context: ...cesses to use for the preprocessing."},     )     max_train_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `max_train_steps`

Occurrences: 8

Context: ...to perform.")     parser.add_argument(         "--max_train_steps",         type=int,         default=None,        ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `mixed_precision`

Occurrences: 2

Context: ... we pad to multiple of 16.         if accelerator.mixed_precision == "fp8":             pad_to_multiple_of = 16    ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `model_args`

Occurrences: 67

Context: ...   # let's parse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_fil...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `model_class`

Occurrences: 6

Context: ...MODEL_MAPPING,     AutoConfig,     {{cookiecutter.model_class}},     AutoTokenizer,     DataCollatorWithPadding...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `model_name`

Occurrences: 6

Context: ...Pretrained config name or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `model_name_or_path`

Occurrences: 31

Context: ...to fine-tune, or train from scratch.     """      model_name_or_path: Optional[str] = field(         default=None,    ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `model_revision`

Occurrences: 7

Context: ...d by the tokenizers library) or not."},     )     model_revision: str = field(         default="main",         met...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `model_type`

Occurrences: 8

Context: ...rticular problem to have better documentation of `model_type` MODEL_CONFIG_CLASSES = list(MODEL_MAPPING.keys()...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}"         + f"distributed t...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `named_parameters`

Occurrences: 2

Context: ...     {             "params": [p for n, p in model.named_parameters() if not any(nd in n for nd in no_decay)],       ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `no_decay`

Occurrences: 3

Context: ...ups, one with weight decay and the other not.     no_decay = ["bias", "LayerNorm.weight"]     optimizer_grou...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...numerate(eval_dataloader):             with torch.no_grad():                 outputs = model(**batch)      ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `num_labels`

Occurrences: 4

Context: ...ame else model_args.model_name_or_path,         # num_labels=num_labels, Uncomment if you have a certain numbe...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `num_proc`

Occurrences: 3

Context: ...on,                 batched=True,                 num_proc=data_args.preprocessing_num_workers,             ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `num_processes`

Occurrences: 1

Context: ... = args.per_device_train_batch_size * accelerator.num_processes * args.gradient_accumulation_steps      logger.in...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `num_train_epochs`

Occurrences: 6

Context: ...Weight decay to use.")     parser.add_argument("--num_train_epochs", type=int, default=3, help="Total number of trai...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `num_training_steps`

Occurrences: 1

Context: ...  num_warmup_steps=args.num_warmup_steps,         num_training_steps=args.max_train_steps,     )      # TODO Get the p...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `num_update_steps_per_epoch`

Occurrences: 3

Context: ...and math around the number of training steps.     num_update_steps_per_epoch = math.ceil(len(train_dataloader) / args.gradient...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `num_warmup_steps`

Occurrences: 3

Context: ...rmup"],     )     parser.add_argument(         "--num_warmup_steps", type=int, default=0, help="Number of steps for ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `optimizer_grouped_parameters`

Occurrences: 2

Context: ....     no_decay = ["bias", "LayerNorm.weight"]     optimizer_grouped_parameters = [         {             "params": [p for n, p i...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `output_dir`

Occurrences: 5

Context: ...e lr scheduler."     )     parser.add_argument("--output_dir", type=str, default=None, help="Where to store th...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `overwrite_cache`

Occurrences: 4

Context: ... predict the label on (a text file)."},     )     overwrite_cache: bool = field(         default=False, metadata={"...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `pad_to_max_length`

Occurrences: 4

Context: ...         " sequences shorter will be padded if `--pad_to_max_length` is passed."         ),     )     parser.add_argu...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 7

Context: ...args.fp16 else DataCollatorWithPadding(tokenizer, pad_to_multiple_of=8)      # Initialize our Trainer     trainer = Tr...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ...    + f"distributed training: {bool(training_args.parallel_mode.value == 'distributed')}, 16-bits training: {trai...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `parse_args`

Occurrences: 3

Context: ...or conf in MODEL_CONFIG_CLASSES) {% endif %}  def parse_args():     parser = argparse.ArgumentParser(descripti...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_args_into_dataclasses()      # Setup logging     logging.basicConfig(  ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 2

Context: ...ader.",     )     parser.add_argument(         "--per_device_eval_batch_size",         type=int,         default=8,         he...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 4

Context: ...ary).",     )     parser.add_argument(         "--per_device_train_batch_size",         type=int,         default=8,         he...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `predict_dataset`

Occurrences: 8

Context: ...r("--do_predict requires a test dataset")         predict_dataset = raw_datasets["test"]         # Selecting sample...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `predict_samples`

Occurrences: 1

Context: ...t None else len(predict_dataset)         metrics["predict_samples"] = min(max_predict_samples, len(predict_dataset)...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `preprocess_function`

Occurrences: 1

Context: ...   processed_datasets = raw_datasets.map(         preprocess_function, batched=True, remove_columns=raw_datasets["train...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `preprocessing_num_workers`

Occurrences: 4

Context: ...e cached training and evaluation sets"}     )     preprocessing_num_workers: Optional[int] = field(         default=None,    ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `processed_datasets`

Occurrences: 3

Context: ..."] = examples["label"]         return result      processed_datasets = raw_datasets.map(         preprocess_function, ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...taset if training_args.do_eval else None,         processing_class=tokenizer,         data_collator=data_collator,  ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `progress_bar`

Occurrences: 2

Context: ...y show the progress bar once on each machine.     progress_bar = tqdm(range(args.max_train_steps), disable=not a...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `random`

Occurrences: 3

Context: ...parse import logging import math import os import random  import datasets from datasets import load_datase...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `raw_datasets`

Occurrences: 16

Context: ...ading and loading a dataset from the hub.         raw_datasets = load_dataset(             data_args.dataset_nam...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `remove_columns`

Occurrences: 4

Context: ...a_args.preprocessing_num_workers,                 remove_columns=[text_column_name],                 load_from_cac...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `resize_token_embeddings`

Occurrences: 2

Context: ...tter.model_class}}.from_config(config)      model.resize_token_embeddings(len(tokenizer)) {%- elif cookiecutter.can_train_f...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 1

Context: ... {% endif %}         train_result = trainer.train(resume_from_checkpoint=checkpoint)         trainer.save_model()  # Saves...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `save_function`

Occurrences: 1

Context: ... unwrapped_model.save_pretrained(args.output_dir, save_function=accelerator.save)   if __name__ == "__main__":   ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `save_metrics`

Occurrences: 3

Context: ...ner.log_metrics("train", metrics)         trainer.save_metrics("train", metrics)         trainer.save_state()   ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...esume_from_checkpoint=checkpoint)         trainer.save_model()  # Saves the tokenizer too for easy upload     ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...rator.unwrap_model(model)         unwrapped_model.save_pretrained(args.output_dir, save_function=accelerator.save) ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...er.save_metrics("train", metrics)         trainer.save_state()      # Evaluation     if training_args.do_eval:...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `scratch`

Occurrences: 10

Context: ...okenizer we are going to fine-tune, or train from scratch.     """      model_name_or_path: Optional[str] =...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `set_seed`

Occurrences: 4

Context: ...TrainingArguments,     default_data_collator,     set_seed, ) from transformers.trainer_utils import get_las...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `set_verbosity`

Occurrences: 2

Context: ...er.setLevel(log_level)     datasets.utils.logging.set_verbosity(log_level)     transformers.utils.logging.set_ver...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `set_verbosity_error`

Occurrences: 2

Context: ...y_info()     else:         datasets.utils.logging.set_verbosity_error()         transformers.utils.logging.set_verbosit...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...sity_warning()         transformers.utils.logging.set_verbosity_info()     else:         datasets.utils.logging.set_ve...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `set_verbosity_warning`

Occurrences: 1

Context: ...ocal_main_process:         datasets.utils.logging.set_verbosity_warning()         transformers.utils.logging.set_verbosit...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `store_true`

Occurrences: 3

Context: ...t(         "--trust_remote_code",         action="store_true",         help=(             "Whether to trust th...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `task_name`

Occurrences: 3

Context: ...umber of labels         finetuning_task=data_args.task_name,         cache_dir=model_args.cache_dir,         ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `test_file`

Occurrences: 8

Context: ...ate the perplexity on (a text file)."},     )     test_file: Optional[str] = field(         default=None,    ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `text_column_name`

Occurrences: 7

Context: ...umn_names = raw_datasets["test"].column_names     text_column_name = "text" if "text" in column_names else column_na...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `tokenize_function`

Occurrences: 5

Context: ...xt" in column_names else column_names[0]      def tokenize_function(examples):         return tokenizer(examples[text...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `tokenizer_kwargs`

Occurrences: 3

Context: ...iating a new config instance from scratch.")      tokenizer_kwargs = {         "cache_dir": model_args.cache_dir,   ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `tokenizer_name`

Occurrences: 13

Context: ...or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field(         default=None, met...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `torch`

Occurrences: 4

Context: ...ing import Optional, List  import datasets import torch from datasets import load_dataset  import transfo...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...om datasets import load_dataset, load_metric from torch.utils.data import DataLoader from tqdm.auto import tqdm  imp...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `total_batch_size`

Occurrences: 2

Context: ...    # metric = load_metric(xxx)      # Train!     total_batch_size = args.per_device_train_batch_size * accelerator....

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `tqdm`

Occurrences: 3

Context: ...tric from torch.utils.data import DataLoader from tqdm.auto import tqdm  import transformers from accele...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `tqdm.auto`

Occurrences: 1

Context: ...tric from torch.utils.data import DataLoader from tqdm.auto import tqdm  import transformers from accelerate ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `train_dataloader`

Occurrences: 6

Context: ...izer, pad_to_multiple_of=pad_to_multiple_of)      train_dataloader = DataLoader(         train_dataset, shuffle=True...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `train_dataset`

Occurrences: 14

Context: ...or("--do_train requires a train dataset")         train_dataset = raw_datasets["train"]         if data_args.max_...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `train_file`

Occurrences: 16

Context: ...et to use (via the datasets library)."}     )     train_file: Optional[str] = field(default=None, metadata={"h...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `train_result`

Occurrences: 2

Context: ...            checkpoint = None {% endif %}         train_result = trainer.train(resume_from_checkpoint=checkpoint...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `train_samples`

Occurrences: 1

Context: ...lse len(train_dataset)         )         metrics["train_samples"] = min(max_train_samples, len(train_dataset))   ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ..._data_collator,     set_seed, ) from transformers.trainer_utils import get_last_checkpoint   logger = logging.get...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `training_args`

Occurrences: 27

Context: ... # See all possible arguments in src/transformers/training_args.py     # or by passing the --help flag to this sc...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `transformers`

Occurrences: 12

Context: ...t torch from datasets import load_dataset  import transformers from transformers import (     CONFIG_MAPPING,   ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `transformers.trainer_utils`

Occurrences: 1

Context: ...,     default_data_collator,     set_seed, ) from transformers.trainer_utils import get_last_checkpoint   logger = logging.get...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `trust_remote_code`

Occurrences: 18

Context: ...uggingface`)."             )         },     )     trust_remote_code: bool = field(         default=False,         met...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sys from dataclasses import dataclass, field from typing import Optional, List  import datasets import tor...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `unwrap_model`

Occurrences: 1

Context: ..._everyone()         unwrapped_model = accelerator.unwrap_model(model)         unwrapped_model.save_pretrained(ar...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `unwrapped_model`

Occurrences: 2

Context: ...:         accelerator.wait_for_everyone()         unwrapped_model = accelerator.unwrap_model(model)         unwrapp...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `use_fast`

Occurrences: 5

Context: ...      "cache_dir": model_args.cache_dir,         "use_fast": model_args.use_fast_tokenizer,         "revisio...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `use_fast_tokenizer`

Occurrences: 4

Context: ...models downloaded from huggingface.co"}     )     use_fast_tokenizer: bool = field(         default=True,         meta...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `use_slow_tokenizer`

Occurrences: 4

Context: ..._name",     )     parser.add_argument(         "--use_slow_tokenizer",         action="store_true",         help="If p...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `validation_file`

Occurrences: 16

Context: ...he input training data file (a text file)."})     validation_file: Optional[str] = field(         default=None,    ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `wait_for_everyone`

Occurrences: 1

Context: ... args.output_dir is not None:         accelerator.wait_for_everyone()         unwrapped_model = accelerator.unwrap_mo...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `weight_decay`

Occurrences: 4

Context: ...eriod) to use.",     )     parser.add_argument("--weight_decay", type=float, default=0.0, help="Weight decay to ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `with_trainer`

Occurrences: 2

Context: ...r this are left as comments.  {%- if cookiecutter.with_trainer == "True" %}  import logging import math import o...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `xla_spawn`

Occurrences: 1

Context: ...s according to task  def _mp_fn(index):     # For xla_spawn (TPUs)     main()   if __name__ == "__main__":   ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

### `zero_grad`

Occurrences: 1

Context: ...    lr_scheduler.step()                 optimizer.zero_grad()                 progress_bar.update(1)         ...

[View in documentation](run_{{cookiecutter.example_shortcut}}.py_docs.md)

