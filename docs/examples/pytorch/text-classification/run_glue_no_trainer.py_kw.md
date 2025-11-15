# Keywords: run_glue_no_trainer.py

**File**: `examples/pytorch/text-classification/run_glue_no_trainer.py`
**Keywords extracted**: 166

---

## Keyword Index

### `Accelerator`

Occurrences: 4

Context: ...port evaluate import torch from accelerate import Accelerator from accelerate.logging import get_logger from ac...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ...e2"), }   def parse_args():     parser = argparse.ArgumentParser(description="Finetune a transformers model on a t...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...mport transformers from transformers import (     AutoConfig,     AutoModelForSequenceClassification,     Auto...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `AutoModelForSequenceClassification`

Occurrences: 2

Context: ...rs from transformers import (     AutoConfig,     AutoModelForSequenceClassification,     AutoTokenizer,     DataCollatorWithPadding, ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...nfig,     AutoModelForSequenceClassification,     AutoTokenizer,     DataCollatorWithPadding,     PreTrainedConfi...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `DataCollatorWithPadding`

Occurrences: 3

Context: ...ForSequenceClassification,     AutoTokenizer,     DataCollatorWithPadding,     PreTrainedConfig,     SchedulerType,     def...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `DataLoader`

Occurrences: 4

Context: ...ace_hub import HfApi from torch.utils.data import DataLoader from tqdm.auto import tqdm  import transformers f...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `DataLoaders`

Occurrences: 1

Context: ...he training set: {train_dataset[index]}.")      # DataLoaders creation:     if args.pad_to_max_length:         ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ...s import load_dataset from huggingface_hub import HfApi from torch.utils.data import DataLoader from tqdm...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...decay and the other not.     no_decay = ["bias", "LayerNorm.weight"]     optimizer_grouped_parameters = [    ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `Path`

Occurrences: 3

Context: ... math import os import random from pathlib import Path  import datasets import evaluate import torch fro...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...  AutoTokenizer,     DataCollatorWithPadding,     PreTrainedConfig,     SchedulerType,     default_data_collator,   ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `SchedulerType`

Occurrences: 2

Context: ...ataCollatorWithPadding,     PreTrainedConfig,     SchedulerType,     default_data_collator,     get_scheduler, ) ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `TensorBoard`

Occurrences: 1

Context: ...         experiment_config = vars(args)         # TensorBoard cannot log Enums, need the raw value         expe...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...e and args.validation_file is None:         raise ValueError("Need either a task name or a training/validation...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `accelerate`

Occurrences: 4

Context: .../github.com/huggingface/transformers.git", #     "accelerate >= 0.12.0", #     "datasets >= 1.8.0", #     "sen...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `accelerate.logging`

Occurrences: 1

Context: ...ort torch from accelerate import Accelerator from accelerate.logging import get_logger from accelerate.utils import se...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...or from accelerate.logging import get_logger from accelerate.utils import set_seed from datasets import load_dataset...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `active_dataloader`

Occurrences: 3

Context: ...oader when resuming from a checkpoint             active_dataloader = accelerator.skip_first_batches(train_dataloader...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `add_argument`

Occurrences: 27

Context: ... model on a text classification task")     parser.add_argument(         "--task_name",         type=str,        ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `add_batch`

Occurrences: 2

Context: ...es_seen += references.shape[0]             metric.add_batch(                 predictions=predictions,        ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `all_results`

Occurrences: 3

Context: ...c}")      if args.output_dir is not None:         all_results = {f"eval_{k}": v for k, v in eval_metric.items()...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...l for sequence classification on GLUE."""  import argparse import json import logging import math import os ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ..._dataset, shuffle=True, collate_fn=data_collator, batch_size=args.per_device_train_batch_size     )     eval_d...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...  get_scheduler, ) from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `checkpoint`

Occurrences: 6

Context: ...     help="If the training should continue from a checkpoint folder.",     )     parser.add_argument(         ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ...or args.resume_from_checkpoint != "":             checkpoint_path = args.resume_from_checkpoint             path = ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `checkpointing_steps`

Occurrences: 10

Context: ...     ),     )     parser.add_argument(         "--checkpointing_steps",         type=str,         default=None,        ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `collate_fn`

Occurrences: 3

Context: ... DataLoader(         train_dataset, shuffle=True, collate_fn=data_collator, batch_size=args.per_device_train_b...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `column_names`

Occurrences: 2

Context: ...n_names = [name for name in raw_datasets["train"].column_names if name != "label"]         if "sentence1" in non...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `comet_ml`

Occurrences: 1

Context: ... are `"tensorboard"`,'             ' `"wandb"`, `"comet_ml"` and `"clearml"`. Use `"all"` (default) to repor...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `commit_message`

Occurrences: 2

Context: ...           api.upload_folder(                     commit_message=f"Training in progress epoch {epoch}",           ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `completed_steps`

Occurrences: 10

Context: ...isable=not accelerator.is_local_main_process)     completed_steps = 0     starting_epoch = 0     # Potentially load...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `constant_with_warmup`

Occurrences: 1

Context: ...cosine_with_restarts", "polynomial", "constant", "constant_with_warmup"],     )     parser.add_argument(         "--num_...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `cosine_with_restarts`

Occurrences: 1

Context: ...e to use.",         choices=["linear", "cosine", "cosine_with_restarts", "polynomial", "constant", "constant_with_warmup...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `create_repo`

Occurrences: 1

Context: ...          api = HfApi()             repo_id = api.create_repo(repo_name, exist_ok=True, token=args.hub_token).r...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `data_collator`

Occurrences: 5

Context: ... convert everything         # to tensors.         data_collator = default_data_collator     else:         # Other...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `data_files`

Occurrences: 5

Context: ... the dataset from local csv or json file.         data_files = {}         if args.train_file is not None:     ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `datasets`

Occurrences: 12

Context: ...ormers.git", #     "accelerate >= 0.12.0", #     "datasets >= 1.8.0", #     "sentencepiece != 0.1.92", #    ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `default_data_collator`

Occurrences: 2

Context: ...ing,     PreTrainedConfig,     SchedulerType,     default_data_collator,     get_scheduler, ) from transformers.utils imp...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `end_training`

Occurrences: 1

Context: ...  accelerator.wait_for_everyone()     accelerator.end_training()   if __name__ == "__main__":     main() ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ... is None:         tokenizer.pad_token = tokenizer.eos_token     config.pad_token_id = tokenizer.pad_token_id ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `eval_dataloader`

Occurrences: 11

Context: ...h_size=args.per_device_train_batch_size     )     eval_dataloader = DataLoader(eval_dataset, collate_fn=data_collat...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `eval_dataset`

Occurrences: 4

Context: ...  train_dataset = processed_datasets["train"]     eval_dataset = processed_datasets["validation_matched" if args...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `eval_metric`

Occurrences: 6

Context: ...    references=references,             )          eval_metric = metric.compute()         logger.info(f"epoch {e...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `evaluate`

Occurrences: 4

Context: ...", #     "protobuf", #     "torch >= 1.3", #     "evaluate", # ] # ///  """Finetuning a 🤗 Transformers model...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ...             repo_id = api.create_repo(repo_name, exist_ok=True, token=args.hub_token).repo_id              ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `experiment_config`

Occurrences: 4

Context: ... main process.     if args.with_tracking:         experiment_config = vars(args)         # TensorBoard cannot log Enu...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `finetuning_task`

Occurrences: 1

Context: ...e_or_path,         num_labels=num_labels,         finetuning_task=args.task_name,         trust_remote_code=args.tr...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `folder_path`

Occurrences: 2

Context: ...g in progress epoch {epoch}",                     folder_path=args.output_dir,                     repo_id=repo...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...kenizer     #     # In distributed training, the .from_pretrained methods guarantee that only one local process can...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...trained(         args.model_name_or_path,         from_tf=bool(".ckpt" in args.model_name_or_path),        ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `get_logger`

Occurrences: 2

Context: ...import Accelerator from accelerate.logging import get_logger from accelerate.utils import set_seed from datase...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `get_scheduler`

Occurrences: 2

Context: ...    SchedulerType,     default_data_collator,     get_scheduler, ) from transformers.utils import check_min_versi...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `glue_no_trainer`

Occurrences: 1

Context: ...r_type"].value         accelerator.init_trackers("glue_no_trainer", experiment_config)      # Get the metric functi...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 10

Context: ...ochs.",     )     parser.add_argument(         "--gradient_accumulation_steps",         type=int,         default=1,         he...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `hub_model_id`

Occurrences: 2

Context: ...to the Hub.")     parser.add_argument(         "--hub_model_id", type=str, help="The name of the repository to k...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `hub_token`

Occurrences: 4

Context: ...l `output_dir`."     )     parser.add_argument("--hub_token", type=str, help="The token to use to push to the...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `huggingface.co`

Occurrences: 3

Context: ...Path to pretrained model or model identifier from huggingface.co/models.",         required=True,     )     parser...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...t set_seed from datasets import load_dataset from huggingface_hub import HfApi from torch.utils.data import DataLoa...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 3

Context: ...     ),     )     parser.add_argument(         "--ignore_mismatched_sizes",         action="store_true",         help="Whet...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `init_trackers`

Occurrences: 1

Context: ...ig["lr_scheduler_type"].value         accelerator.init_trackers("glue_no_trainer", experiment_config)      # Get ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `is_dir`

Occurrences: 1

Context: ...s = [f.name for f in os.scandir(os.getcwd()) if f.is_dir()]             dirs.sort(key=os.path.getctime)   ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `is_local_main_process`

Occurrences: 2

Context: ...tate, main_process_only=False)     if accelerator.is_local_main_process:         datasets.utils.logging.set_verbosity_war...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `is_main_process`

Occurrences: 7

Context: ...Handle the repository creation     if accelerator.is_main_process:         if args.push_to_hub:             # Retri...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `is_regression`

Occurrences: 8

Context: ...Labels     if args.task_name is not None:         is_regression = args.task_name == "stsb"         if not is_regr...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `json`

Occurrences: 10

Context: ...lassification on GLUE."""  import argparse import json import logging import math import os import rando...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `label_list`

Occurrences: 10

Context: ... "stsb"         if not is_regression:             label_list = raw_datasets["train"].features["label"].names  ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `label_name_to_id`

Occurrences: 5

Context: ...ave all caps in their config, some don't.         label_name_to_id = {k.lower(): v for k, v in model.config.label2id...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `label_to_id`

Occurrences: 7

Context: ...bels to use, so let's make sure we do use it.     label_to_id = None     if (         model.config.label2id != ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `learning_rate`

Occurrences: 2

Context: ...ader.",     )     parser.add_argument(         "--learning_rate",         type=float,         default=5e-5,      ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...lerate.utils import set_seed from datasets import load_dataset from huggingface_hub import HfApi from torch.util...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `load_state`

Occurrences: 1

Context: ...eckpoint: {checkpoint_path}")         accelerator.load_state(checkpoint_path)         # Extract `epoch_{i}` or...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `loading_datasets`

Occurrences: 1

Context: ...set at     # https://huggingface.co/docs/datasets/loading_datasets.      # Labels     if args.task_name is not None:...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `local`

Occurrences: 5

Context: ...e name of the repository to keep in sync with the local `output_dir`."     )     parser.add_argument("--h...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `log_with`

Occurrences: 1

Context: ...vironment     accelerator = (         Accelerator(log_with=args.report_to, project_dir=args.output_dir) if a...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `logging`

Occurrences: 9

Context: ...n on GLUE."""  import argparse import json import logging import math import os import random from pathlib ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `lr_scheduler`

Occurrences: 4

Context: ...poch         overrode_max_train_steps = True      lr_scheduler = get_scheduler(         name=args.lr_scheduler_t...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `lr_scheduler_type`

Occurrences: 4

Context: ...pass.",     )     parser.add_argument(         "--lr_scheduler_type",         type=SchedulerType,         default="li...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `main_classes`

Occurrences: 1

Context: ...://huggingface.co/docs/datasets/package_reference/main_classes.html#datasets.Dataset.unique             label_li...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `main_process_first`

Occurrences: 1

Context: ...bel"]         return result      with accelerator.main_process_first():         processed_datasets = raw_datasets.map(...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `main_process_only`

Occurrences: 1

Context: ...ng.INFO,     )     logger.info(accelerator.state, main_process_only=False)     if accelerator.is_local_main_process: ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `math`

Occurrences: 5

Context: ...import argparse import json import logging import math import os import random from pathlib import Path ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `max_length`

Occurrences: 5

Context: ... data."     )     parser.add_argument(         "--max_length",         type=int,         default=128,         ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `max_train_steps`

Occurrences: 9

Context: ...to perform.")     parser.add_argument(         "--max_train_steps",         type=int,         default=None,        ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `mixed_precision`

Occurrences: 2

Context: ... we pad to multiple of 16.         if accelerator.mixed_precision == "fp8":             pad_to_multiple_of = 16    ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `model_name_or_path`

Occurrences: 5

Context: ...used.",     )     parser.add_argument(         "--model_name_or_path",         type=str,         help="Path to pretrai...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `named_parameters`

Occurrences: 2

Context: ...     {             "params": [p for n, p in model.named_parameters() if not any(nd in n for nd in no_decay)],       ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `no_decay`

Occurrences: 3

Context: ...ups, one with weight decay and the other not.     no_decay = ["bias", "LayerNorm.weight"]     optimizer_grou...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...numerate(eval_dataloader):             with torch.no_grad():                 outputs = model(**batch)      ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `non_label_column_names`

Occurrences: 6

Context: ...don't hesitate to tweak to your use case.         non_label_column_names = [name for name in raw_datasets["train"].column_...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `num_labels`

Occurrences: 9

Context: ...sets["train"].features["label"].names             num_labels = len(label_list)         else:             num_l...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `num_processes`

Occurrences: 2

Context: ... = args.per_device_train_batch_size * accelerator.num_processes * args.gradient_accumulation_steps      logger.in...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `num_train_epochs`

Occurrences: 8

Context: ...Weight decay to use.")     parser.add_argument("--num_train_epochs", type=int, default=3, help="Total number of trai...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `num_training_steps`

Occurrences: 1

Context: ...  num_warmup_steps=args.num_warmup_steps,         num_training_steps=args.max_train_steps,     )      # Prepare everyt...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `num_update_steps_per_epoch`

Occurrences: 6

Context: ...g steps.     overrode_max_train_steps = False     num_update_steps_per_epoch = math.ceil(len(train_dataloader) / args.gradient...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `num_warmup_steps`

Occurrences: 3

Context: ...rmup"],     )     parser.add_argument(         "--num_warmup_steps", type=int, default=0, help="Number of steps for ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `optimizer_grouped_parameters`

Occurrences: 2

Context: ....     no_decay = ["bias", "LayerNorm.weight"]     optimizer_grouped_parameters = [         {             "params": [p for n, p i...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `output_dir`

Occurrences: 30

Context: ...e lr scheduler."     )     parser.add_argument("--output_dir", type=str, default=None, help="Where to store th...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `overrode_max_train_steps`

Occurrences: 3

Context: ...and math around the number of training steps.     overrode_max_train_steps = False     num_update_steps_per_epoch = math.cei...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `package_reference`

Occurrences: 1

Context: ...           # https://huggingface.co/docs/datasets/package_reference/main_classes.html#datasets.Dataset.unique        ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `pad_to_max_length`

Occurrences: 4

Context: ...         " sequences shorter will be padded if `--pad_to_max_length` is passed."         ),     )     parser.add_argu...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 6

Context: ...ples passed). When using mixed precision, we add `pad_to_multiple_of=8` to pad all tensors to multiple         # of 8s...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `pad_token`

Occurrences: 2

Context: ...ode=args.trust_remote_code     )     if tokenizer.pad_token is None:         tokenizer.pad_token = tokenizer....

[View in documentation](run_glue_no_trainer.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...enizer.pad_token = tokenizer.eos_token     config.pad_token_id = tokenizer.pad_token_id     model = AutoModelFor...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `parse_args`

Occurrences: 3

Context: ...,     "wnli": ("sentence1", "sentence2"), }   def parse_args():     parser = argparse.ArgumentParser(descripti...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ... logging import math import os import random from pathlib import Path  import datasets import evaluate impo...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 3

Context: ...ader.",     )     parser.add_argument(         "--per_device_eval_batch_size",         type=int,         default=8,         he...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 4

Context: ...ary).",     )     parser.add_argument(         "--per_device_train_batch_size",         type=int,         default=8,         he...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `preprocess_function`

Occurrences: 2

Context: ...th" if args.pad_to_max_length else False      def preprocess_function(examples):         # Tokenize the texts         t...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `processed_datasets`

Occurrences: 4

Context: ...   with accelerator.main_process_first():         processed_datasets = raw_datasets.map(             preprocess_functi...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `progress_bar`

Occurrences: 4

Context: ...y show the progress bar once on each machine.     progress_bar = tqdm(range(args.max_train_steps), disable=not a...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `project_dir`

Occurrences: 1

Context: ... = (         Accelerator(log_with=args.report_to, project_dir=args.output_dir) if args.with_tracking else Accel...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...producible training.")     parser.add_argument("--push_to_hub", action="store_true", help="Whether or not to pu...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `random`

Occurrences: 3

Context: ... json import logging import math import os import random from pathlib import Path  import datasets import ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `raw_datasets`

Occurrences: 8

Context: ...ading and loading a dataset from the hub.         raw_datasets = load_dataset("nyu-mll/glue", args.task_name)   ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `remove_columns`

Occurrences: 1

Context: ...s_function,             batched=True,             remove_columns=raw_datasets["train"].column_names,             d...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `repo_id`

Occurrences: 7

Context: ...ute().name             # Create repo and retrieve repo_id             api = HfApi()             repo_id = a...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `repo_name`

Occurrences: 5

Context: ...args.push_to_hub:             # Retrieve of infer repo_name             repo_name = args.hub_model_id        ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...             repo_id=repo_id,                     repo_type="model",                     token=args.hub_token...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `report_to`

Occurrences: 2

Context: ...ging.",     )     parser.add_argument(         "--report_to",         type=str,         default="all",       ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   # Will error if the minimal version of Transfor...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 7

Context: ...poch.",     )     parser.add_argument(         "--resume_from_checkpoint",         type=str,         default=None,        ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `resume_step`

Occurrences: 7

Context: ...difference.replace("epoch_", "")) + 1             resume_step = None             completed_steps = starting_epo...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `samples_seen`

Occurrences: 4

Context: ...              break          model.eval()         samples_seen = 0         for step, batch in enumerate(eval_dat...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `save_function`

Occurrences: 2

Context: ...dir, is_main_process=accelerator.is_main_process, save_function=accelerator.save             )             if acc...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...r.unwrap_model(model)             unwrapped_model.save_pretrained(                 args.output_dir, is_main_process...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `save_state`

Occurrences: 2

Context: ..._dir, output_dir)                     accelerator.save_state(output_dir)              if completed_steps >= ar...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...ng import get_logger from accelerate.utils import set_seed from datasets import load_dataset from huggingfac...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `set_verbosity_error`

Occurrences: 2

Context: ...y_info()     else:         datasets.utils.logging.set_verbosity_error()         transformers.utils.logging.set_verbosit...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...sity_warning()         transformers.utils.logging.set_verbosity_info()     else:         datasets.utils.logging.set_ve...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `set_verbosity_warning`

Occurrences: 1

Context: ...ocal_main_process:         datasets.utils.logging.set_verbosity_warning()         transformers.utils.logging.set_verbosit...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `skip_first_batches`

Occurrences: 1

Context: ...point             active_dataloader = accelerator.skip_first_batches(train_dataloader, resume_step)         else:     ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `starting_epoch`

Occurrences: 7

Context: ...s_local_main_process)     completed_steps = 0     starting_epoch = 0     # Potentially load in the weights and sta...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `store_true`

Occurrences: 5

Context: ...t(         "--pad_to_max_length",         action="store_true",         help="If passed, pad all samples to `ma...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `sync_gradients`

Occurrences: 1

Context: ..._steps % checkpointing_steps == 0 and accelerator.sync_gradients:                     output_dir = f"step_{complet...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `task_name`

Occurrences: 17

Context: ...cation task")     parser.add_argument(         "--task_name",         type=str,         default=None,        ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `task_to_keys`

Occurrences: 3

Context: ...s/pytorch/text-classification/requirements.txt")  task_to_keys = {     "cola": ("sentence", None),     "mnli": (...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `torch`

Occurrences: 5

Context: ...", #     "scikit-learn", #     "protobuf", #     "torch >= 1.3", #     "evaluate", # ] # ///  """Finetuni...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...ad_dataset from huggingface_hub import HfApi from torch.utils.data import DataLoader from tqdm.auto import tqdm  imp...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `total_batch_size`

Occurrences: 2

Context: ...ric = evaluate.load("accuracy")      # Train!     total_batch_size = args.per_device_train_batch_size * accelerator....

[View in documentation](run_glue_no_trainer.py_docs.md)

### `total_loss`

Occurrences: 3

Context: ...rain()         if args.with_tracking:             total_loss = 0         if args.resume_from_checkpoint and ep...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `tqdm`

Occurrences: 3

Context: ...fApi from torch.utils.data import DataLoader from tqdm.auto import tqdm  import transformers from transf...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `tqdm.auto`

Occurrences: 1

Context: ...fApi from torch.utils.data import DataLoader from tqdm.auto import tqdm  import transformers from transformer...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `train_dataloader`

Occurrences: 11

Context: ...izer, pad_to_multiple_of=pad_to_multiple_of)      train_dataloader = DataLoader(         train_dataset, shuffle=True...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `train_dataset`

Occurrences: 5

Context: ...sc="Running tokenizer on dataset",         )      train_dataset = processed_datasets["train"]     eval_dataset = ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `train_file`

Occurrences: 9

Context: ...eys()),     )     parser.add_argument(         "--train_file", type=str, default=None, help="A csv or a json f...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `train_loss`

Occurrences: 1

Context: ...ne else "glue": eval_metric,                     "train_loss": total_loss.item() / len(train_dataloader),     ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `training_difference`

Occurrences: 4

Context: ...      # Extract `epoch_{i}` or `step_{i}`         training_difference = os.path.splitext(path)[0]          if "epoch" i...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `transformers`

Occurrences: 9

Context: ... License.  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `transformers.utils`

Occurrences: 4

Context: ... default_data_collator,     get_scheduler, ) from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_glue_no_trainer.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   # Will error if the mini...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `trust_remote_code`

Occurrences: 7

Context: ... Model Hub.")     parser.add_argument(         "--trust_remote_code",         type=bool,         default=False,      ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `unwrap_model`

Occurrences: 2

Context: ...ryone()             unwrapped_model = accelerator.unwrap_model(model)             unwrapped_model.save_pretraine...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `unwrapped_model`

Occurrences: 4

Context: ...      accelerator.wait_for_everyone()             unwrapped_model = accelerator.unwrap_model(model)             unw...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `upload_folder`

Occurrences: 2

Context: ...e_pretrained(args.output_dir)                 api.upload_folder(                     commit_message=f"Training in...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...from_pretrained(         args.model_name_or_path, use_fast=not args.use_slow_tokenizer, trust_remote_code=ar...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `use_slow_tokenizer`

Occurrences: 2

Context: ...d=True,     )     parser.add_argument(         "--use_slow_tokenizer",         action="store_true",         help="If p...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `validation_file`

Occurrences: 8

Context: ... data."     )     parser.add_argument(         "--validation_file", type=str, default=None, help="A csv or a json f...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `validation_matched`

Occurrences: 1

Context: ...s["train"]     eval_dataset = processed_datasets["validation_matched" if args.task_name == "mnli" else "validation"]  ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `validation_mismatched`

Occurrences: 1

Context: ...on set         eval_dataset = processed_datasets["validation_mismatched"]         eval_dataloader = DataLoader(          ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `wait_for_everyone`

Occurrences: 4

Context: ...s(args.output_dir, exist_ok=True)     accelerator.wait_for_everyone()      # Get the datasets: you can either provide...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `weight_decay`

Occurrences: 4

Context: ...eriod) to use.",     )     parser.add_argument("--weight_decay", type=float, default=0.0, help="Weight decay to ...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `with_tracking`

Occurrences: 7

Context: ...lder.",     )     parser.add_argument(         "--with_tracking",         action="store_true",         help="Whet...

[View in documentation](run_glue_no_trainer.py_docs.md)

### `zero_grad`

Occurrences: 1

Context: ...    lr_scheduler.step()                 optimizer.zero_grad()                 progress_bar.update(1)         ...

[View in documentation](run_glue_no_trainer.py_docs.md)

