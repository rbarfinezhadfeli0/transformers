# Keywords: run_ner_no_trainer.py

**File**: `examples/pytorch/token-classification/run_ner_no_trainer.py`
**Keywords extracted**: 203

---

## Keyword Index

### `Accelerator`

Occurrences: 4

Context: ...t numpy as np import torch from accelerate import Accelerator from accelerate.logging import get_logger from ac...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ...LASSES)   def parse_args():     parser = argparse.ArgumentParser(         description="Finetune a transformers mod...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `AutoConfig`

Occurrences: 3

Context: ...port (     CONFIG_MAPPING,     MODEL_MAPPING,     AutoConfig,     AutoModelForTokenClassification,     AutoTok...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `AutoModelForTokenClassification`

Occurrences: 3

Context: ...G_MAPPING,     MODEL_MAPPING,     AutoConfig,     AutoModelForTokenClassification,     AutoTokenizer,     DataCollatorForTokenClass...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...oConfig,     AutoModelForTokenClassification,     AutoTokenizer,     DataCollatorForTokenClassification,     PreT...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `ClassLabel`

Occurrences: 4

Context: ...lerate.utils import set_seed from datasets import ClassLabel, load_dataset from huggingface_hub import HfApi f...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `DataCollatorForTokenClassification`

Occurrences: 3

Context: ...delForTokenClassification,     AutoTokenizer,     DataCollatorForTokenClassification,     PreTrainedConfig,     SchedulerType,     def...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `DataFrame`

Occurrences: 1

Context: ...r custom dataset (from files, python dict, pandas DataFrame, etc) at     # https://huggingface.co/docs/datase...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `DataLoader`

Occurrences: 3

Context: ...ace_hub import HfApi from torch.utils.data import DataLoader from tqdm.auto import tqdm  import transformers f...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `DataLoaders`

Occurrences: 1

Context: ...he training set: {train_dataset[index]}.")      # DataLoaders creation:     if args.pad_to_max_length:         ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ...ssLabel, load_dataset from huggingface_hub import HfApi from torch.utils.data import DataLoader from tqdm...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...decay and the other not.     no_decay = ["bias", "LayerNorm.weight"]     optimizer_grouped_parameters = [    ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `Path`

Occurrences: 3

Context: ... math import os import random from pathlib import Path  import datasets import evaluate import numpy as ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...izer,     DataCollatorForTokenClassification,     PreTrainedConfig,     SchedulerType,     default_data_collator,   ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ing labels of all special tokens to -100 and thus PyTorch will ignore them.",     )     parser.add_argument...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `SchedulerType`

Occurrences: 2

Context: ...ForTokenClassification,     PreTrainedConfig,     SchedulerType,     default_data_collator,     get_scheduler, ) ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `TensorBoard`

Occurrences: 1

Context: ...         experiment_config = vars(args)         # TensorBoard cannot log Enums, need the raw value         expe...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...e and args.validation_file is None:         raise ValueError("Need either a task name or a training/validation...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `accelerate`

Occurrences: 6

Context: .../github.com/huggingface/transformers.git", #     "accelerate >= 0.12.0", #     "seqeval", #     "datasets >= 1...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `accelerate.logging`

Occurrences: 1

Context: ...ort torch from accelerate import Accelerator from accelerate.logging import get_logger from accelerate.utils import se...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...or from accelerate.logging import get_logger from accelerate.utils import set_seed from datasets import ClassLabel, ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `active_dataloader`

Occurrences: 3

Context: ...oader when resuming from a checkpoint             active_dataloader = accelerator.skip_first_batches(train_dataloader...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `add_argument`

Occurrences: 36

Context: ...k (NER) with accelerate library"     )     parser.add_argument(         "--dataset_name",         type=str,     ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `add_batch`

Occurrences: 1

Context: ...ons_gathered, labels_gathered)             metric.add_batch(                 predictions=preds,              ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `add_prefix_space`

Occurrences: 1

Context: ...           tokenizer_name_or_path, use_fast=True, add_prefix_space=True, trust_remote_code=args.trust_remote_code   ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `all_results`

Occurrences: 7

Context: ...en=args.hub_token,                 )              all_results = {f"eval_{k}": v for k, v in eval_metric.items()...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `another`

Occurrences: 1

Context: ...by this script. "             "You can do it from another script, save it, and load it from here, using --t...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...rate library without using a Trainer. """  import argparse import json import logging import math import os ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `b_to_i_label`

Occurrences: 4

Context: ...at sends B-Xxx label to its I-Xxx counterpart     b_to_i_label = []     for idx, label in enumerate(label_list):...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `batch_index`

Occurrences: 1

Context: ...             word_ids = tokenized_inputs.word_ids(batch_index=i)             previous_word_idx = None          ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ..._dataset, shuffle=True, collate_fn=data_collator, batch_size=args.per_device_train_batch_size     )     eval_d...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...  get_scheduler, ) from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `checkpoint`

Occurrences: 6

Context: ...     help="If the training should continue from a checkpoint folder.",     )     parser.add_argument(         ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ...or args.resume_from_checkpoint != "":             checkpoint_path = args.resume_from_checkpoint             path = ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `checkpointing_steps`

Occurrences: 10

Context: ...     ),     )     parser.add_argument(         "--checkpointing_steps",         type=str,         default=None,        ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `collate_fn`

Occurrences: 2

Context: ... DataLoader(         train_dataset, shuffle=True, collate_fn=data_collator, batch_size=args.per_device_train_b...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `column_names`

Occurrences: 9

Context: ...    if raw_datasets["train"] is not None:         column_names = raw_datasets["train"].column_names         feat...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `comet_ml`

Occurrences: 1

Context: ... are `"tensorboard"`,'             ' `"wandb"`, `"comet_ml"` and `"clearml"`. Use `"all"` (default) to repor...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `commit_message`

Occurrences: 2

Context: ...           api.upload_folder(                     commit_message=f"Training in progress epoch {epoch}",           ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `completed_steps`

Occurrences: 10

Context: ...isable=not accelerator.is_local_main_process)     completed_steps = 0     starting_epoch = 0     # Potentially load...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `compute_metrics`

Occurrences: 2

Context: ...    return true_predictions, true_labels      def compute_metrics():         results = metric.compute()         if ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `config_name`

Occurrences: 3

Context: ...=False,     )     parser.add_argument(         "--config_name",         type=str,         default=None,        ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `constant_with_warmup`

Occurrences: 1

Context: ...cosine_with_restarts", "polynomial", "constant", "constant_with_warmup"],     )     parser.add_argument(         "--num_...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `cosine_with_restarts`

Occurrences: 1

Context: ...e to use.",         choices=["linear", "cosine", "cosine_with_restarts", "polynomial", "constant", "constant_with_warmup...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `create_repo`

Occurrences: 1

Context: ...          api = HfApi()             repo_id = api.create_repo(repo_name, exist_ok=True, token=args.hub_token).r...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `data_collator`

Occurrences: 4

Context: ... convert everything         # to tensors.         data_collator = default_data_collator     else:         # Other...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `data_files`

Occurrences: 5

Context: ...rgs.trust_remote_code         )     else:         data_files = {}         if args.train_file is not None:     ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `dataset_config_name`

Occurrences: 2

Context: ...ary).",     )     parser.add_argument(         "--dataset_config_name",         type=str,         default=None,        ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `dataset_name`

Occurrences: 3

Context: ...ibrary"     )     parser.add_argument(         "--dataset_name",         type=str,         default=None,        ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `datasets`

Occurrences: 15

Context: ...  "accelerate >= 0.12.0", #     "seqeval", #     "datasets >= 1.8.0", #     "torch >= 1.3", #     "evaluate"...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `default_data_collator`

Occurrences: 2

Context: ...ion,     PreTrainedConfig,     SchedulerType,     default_data_collator,     get_scheduler, ) from transformers.utils imp...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `embedding_size`

Occurrences: 4

Context: ...t a smaller embedding size, remove this test.     embedding_size = model.get_input_embeddings().weight.shape[0]   ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `end_training`

Occurrences: 1

Context: ...  accelerator.wait_for_everyone()     accelerator.end_training()   if __name__ == "__main__":     main() ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `eval_dataloader`

Occurrences: 7

Context: ...h_size=args.per_device_train_batch_size     )     eval_dataloader = DataLoader(eval_dataset, collate_fn=data_collat...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `eval_dataset`

Occurrences: 2

Context: ...ain_dataset = processed_raw_datasets["train"]     eval_dataset = processed_raw_datasets["validation"]      # Log...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `eval_metric`

Occurrences: 4

Context: ...e a nested list of labels, not label_ids          eval_metric = compute_metrics()         accelerator.print(f"e...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `evaluate`

Occurrences: 3

Context: ..."datasets >= 1.8.0", #     "torch >= 1.3", #     "evaluate", # ] # ///  """ Fine-tuning a 🤗 Transformers mod...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ...             repo_id = api.create_repo(repo_name, exist_ok=True, token=args.hub_token).repo_id              ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `experiment_config`

Occurrences: 4

Context: ... main process.     if args.with_tracking:         experiment_config = vars(args)         # TensorBoard cannot log Enu...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `files`

Occurrences: 3

Context: ...ide your own CSV/JSON/TXT training and evaluation files (see below)     # or just provide the name of one...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `final_results`

Occurrences: 4

Context: ...         # Unpack nested dictionaries             final_results = {}             for key, value in results.items(...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `folder_path`

Occurrences: 2

Context: ...g in progress epoch {epoch}",                     folder_path=args.output_dir,                     repo_id=repo...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...)         model = AutoModelForTokenClassification.from_config(config, trust_remote_code=args.trust_remote_code)...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...kenizer     #     # In distributed training, the .from_pretrained methods guarantee that only one local process can...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...             args.model_name_or_path,             from_tf=bool(".ckpt" in args.model_name_or_path),        ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `get_input_embeddings`

Occurrences: 2

Context: ...ize, remove this test.     embedding_size = model.get_input_embeddings().weight.shape[0]     if len(tokenizer) > embeddi...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `get_label_list`

Occurrences: 2

Context: ...e dataset to get the     # unique labels.     def get_label_list(labels):         unique_labels = set()         fo...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `get_labels`

Occurrences: 2

Context: ...cs     metric = evaluate.load("seqeval")      def get_labels(predictions, references):         # Transform pre...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `get_logger`

Occurrences: 2

Context: ...import Accelerator from accelerate.logging import get_logger from accelerate.utils import set_seed from datase...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `get_scheduler`

Occurrences: 2

Context: ...    SchedulerType,     default_data_collator,     get_scheduler, ) from transformers.utils import check_min_versi...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `gold_label`

Occurrences: 4

Context: ...           [label_list[p] for (p, l) in zip(pred, gold_label) if l != -100]             for pred, gold_label i...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 10

Context: ...ochs.",     )     parser.add_argument(         "--gradient_accumulation_steps",         type=int,         default=1,         he...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `here`

Occurrences: 2

Context: ...'re using tracking, we also need to initialize it here and it will by default pick up all supported trac...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `hub_model_id`

Occurrences: 2

Context: ...to the Hub.")     parser.add_argument(         "--hub_model_id", type=str, help="The name of the repository to k...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `hub_token`

Occurrences: 4

Context: ...l `output_dir`."     )     parser.add_argument("--hub_token", type=str, help="The token to use to push to the...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `huggingface.co`

Occurrences: 3

Context: ...Path to pretrained model or model identifier from huggingface.co/models.",         required=False,     )     parse...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...rom datasets import ClassLabel, load_dataset from huggingface_hub import HfApi from torch.utils.data import DataLoa...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 3

Context: ...     ),     )     parser.add_argument(         "--ignore_mismatched_sizes",         action="store_true",         help="Whet...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `init_trackers`

Occurrences: 1

Context: ...ig["lr_scheduler_type"].value         accelerator.init_trackers("ner_no_trainer", experiment_config)      # Metri...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `is_dir`

Occurrences: 1

Context: ...s = [f.name for f in os.scandir(os.getcwd()) if f.is_dir()]             dirs.sort(key=os.path.getctime)   ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `is_local_main_process`

Occurrences: 2

Context: ...tate, main_process_only=False)     if accelerator.is_local_main_process:         datasets.utils.logging.set_verbosity_war...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `is_main_process`

Occurrences: 7

Context: ...Handle the repository creation     if accelerator.is_main_process:         if args.push_to_hub:             # Retri...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...f words (with a label for each word).             is_split_into_words=True,         )          labels = []         for ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `json`

Occurrences: 10

Context: ...hout using a Trainer. """  import argparse import json import logging import math import os import rando...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `label_all_tokens`

Occurrences: 3

Context: ..._TYPES,     )     parser.add_argument(         "--label_all_tokens",         action="store_true",         help="Sett...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `label_column_name`

Occurrences: 10

Context: ...ile).",     )     parser.add_argument(         "--label_column_name",         type=str,         default=None,        ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `label_ids`

Occurrences: 7

Context: ...             previous_word_idx = None             label_ids = []             for word_idx in word_ids:       ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `label_list`

Occurrences: 22

Context: ...nique_labels = unique_labels | set(label)         label_list = list(unique_labels)         label_list.sort()  ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `label_to_id`

Occurrences: 6

Context: ...features[label_column_name].feature.names         label_to_id = {i: i for i in range(len(label_list))}     else...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `labels_are_int`

Occurrences: 3

Context: ..., we have to get the list of labels manually.     labels_are_int = isinstance(features[label_column_name].feature,...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `labels_gathered`

Occurrences: 5

Context: ...pad_index=-100)             predictions_gathered, labels_gathered = accelerator.gather((predictions, labels))      ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `learning_rate`

Occurrences: 2

Context: ...ader.",     )     parser.add_argument(         "--learning_rate",         type=float,         default=5e-5,      ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ... import set_seed from datasets import ClassLabel, load_dataset from huggingface_hub import HfApi from torch.util...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `load_state`

Occurrences: 1

Context: ...eckpoint: {checkpoint_path}")         accelerator.load_state(checkpoint_path)         # Extract `epoch_{i}` or...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `loading_datasets`

Occurrences: 1

Context: ...tc) at     # https://huggingface.co/docs/datasets/loading_datasets.      if raw_datasets["train"] is not None:      ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `log_with`

Occurrences: 1

Context: ...vironment     accelerator = (         Accelerator(log_with=args.report_to, project_dir=args.output_dir) if a...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `logging`

Occurrences: 9

Context: ... Trainer. """  import argparse import json import logging import math import os import random from pathlib ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `lr_scheduler`

Occurrences: 4

Context: ...poch         overrode_max_train_steps = True      lr_scheduler = get_scheduler(         name=args.lr_scheduler_t...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `lr_scheduler_type`

Occurrences: 4

Context: ...pass.",     )     parser.add_argument(         "--lr_scheduler_type",         type=SchedulerType,         default="li...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `main_process_first`

Occurrences: 1

Context: ...    return tokenized_inputs      with accelerator.main_process_first():         processed_raw_datasets = raw_datasets....

[View in documentation](run_ner_no_trainer.py_docs.md)

### `main_process_only`

Occurrences: 1

Context: ...ng.INFO,     )     logger.info(accelerator.state, main_process_only=False)     if accelerator.is_local_main_process: ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `math`

Occurrences: 5

Context: ...import argparse import json import logging import math import os import random from pathlib import Path ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `max_length`

Occurrences: 5

Context: ...ile).",     )     parser.add_argument(         "--max_length",         type=int,         default=128,         ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `max_train_steps`

Occurrences: 9

Context: ...to perform.")     parser.add_argument(         "--max_train_steps",         type=int,         default=None,        ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `mixed_precision`

Occurrences: 2

Context: ... we pad to multiple of 16.         if accelerator.mixed_precision == "fp8":             pad_to_multiple_of = 16    ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...Pretrained config name or path if not the same as model_name",     )     parser.add_argument(         "--token...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `model_name_or_path`

Occurrences: 7

Context: ...used.",     )     parser.add_argument(         "--model_name_or_path",         type=str,         help="Path to pretrai...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `model_type`

Occurrences: 5

Context: ...rticular problem to have better documentation of `model_type` MODEL_CONFIG_CLASSES = list(MODEL_MAPPING.keys()...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `named_parameters`

Occurrences: 2

Context: ...     {             "params": [p for n, p in model.named_parameters() if not any(nd in n for nd in no_decay)],       ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `ner_no_trainer`

Occurrences: 1

Context: ...r_type"].value         accelerator.init_trackers("ner_no_trainer", experiment_config)      # Metrics     metric = ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `no_decay`

Occurrences: 3

Context: ...ups, one with weight decay and the other not.     no_decay = ["bias", "LayerNorm.weight"]     optimizer_grou...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...numerate(eval_dataloader):             with torch.no_grad():                 outputs = model(**batch)      ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `num_labels`

Occurrences: 9

Context: ...d = {l: i for i, l in enumerate(label_list)}      num_labels = len(label_list)      # Load pretrained model an...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `num_processes`

Occurrences: 2

Context: ... = args.per_device_train_batch_size * accelerator.num_processes * args.gradient_accumulation_steps      logger.in...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `num_train_epochs`

Occurrences: 8

Context: ...Weight decay to use.")     parser.add_argument("--num_train_epochs", type=int, default=3, help="Total number of trai...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `num_training_steps`

Occurrences: 1

Context: ...  num_warmup_steps=args.num_warmup_steps,         num_training_steps=args.max_train_steps,     )      # Prepare everyt...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `num_update_steps_per_epoch`

Occurrences: 6

Context: ...g steps.     overrode_max_train_steps = False     num_update_steps_per_epoch = math.ceil(len(train_dataloader) / args.gradient...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `num_warmup_steps`

Occurrences: 3

Context: ...rmup"],     )     parser.add_argument(         "--num_warmup_steps", type=int, default=0, help="Number of steps for ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `numpy`

Occurrences: 6

Context: ...port Path  import datasets import evaluate import numpy as np import torch from accelerate import Acceler...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `optimizer_grouped_parameters`

Occurrences: 2

Context: ....     no_decay = ["bias", "LayerNorm.weight"]     optimizer_grouped_parameters = [         {             "params": [p for n, p i...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `output_dir`

Occurrences: 29

Context: ...e lr scheduler."     )     parser.add_argument("--output_dir", type=str, default=None, help="Where to store th...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `overall_accuracy`

Occurrences: 1

Context: ...verall_f1"],                 "accuracy": results["overall_accuracy"],             }      # Train!     total_batch_si...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `overall_precision`

Occurrences: 1

Context: ...   return {                 "precision": results["overall_precision"],                 "recall": results["overall_rec...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `overall_recall`

Occurrences: 1

Context: ...l_precision"],                 "recall": results["overall_recall"],                 "f1": results["overall_f1"],  ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `overrode_max_train_steps`

Occurrences: 3

Context: ...and math around the number of training steps.     overrode_max_train_steps = False     num_update_steps_per_epoch = math.cei...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `pad_across_processes`

Occurrences: 2

Context: ...athered                 predictions = accelerator.pad_across_processes(predictions, dim=1, pad_index=-100)              ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `pad_index`

Occurrences: 2

Context: ...elerator.pad_across_processes(predictions, dim=1, pad_index=-100)                 labels = accelerator.pad_ac...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `pad_to_max_length`

Occurrences: 5

Context: ...         " sequences shorter will be padded if `--pad_to_max_length` is passed."         ),     )     parser.add_argu...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 6

Context: ...ples passed). When using mixed precision, we add `pad_to_multiple_of=8` to pad all tensors to multiple         # of 8s...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `parse_args`

Occurrences: 3

Context: ...odel_type for conf in MODEL_CONFIG_CLASSES)   def parse_args():     parser = argparse.ArgumentParser(         ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ... logging import math import os import random from pathlib import Path  import datasets import evaluate impo...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 2

Context: ...ader.",     )     parser.add_argument(         "--per_device_eval_batch_size",         type=int,         default=8,         he...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 4

Context: ..._name",     )     parser.add_argument(         "--per_device_train_batch_size",         type=int,         default=8,         he...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `predictions_gathered`

Occurrences: 4

Context: ...cesses(labels, dim=1, pad_index=-100)             predictions_gathered, labels_gathered = accelerator.gather((prediction...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `previous_word_idx`

Occurrences: 3

Context: ...enized_inputs.word_ids(batch_index=i)             previous_word_idx = None             label_ids = []             for...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `processed_raw_datasets`

Occurrences: 3

Context: ...   with accelerator.main_process_first():         processed_raw_datasets = raw_datasets.map(             tokenize_and_alig...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `progress_bar`

Occurrences: 4

Context: ...y show the progress bar once on each machine.     progress_bar = tqdm(range(args.max_train_steps), disable=not a...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `project_dir`

Occurrences: 1

Context: ... = (         Accelerator(log_with=args.report_to, project_dir=args.output_dir) if args.with_tracking else Accel...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...ubset of data.",     )     parser.add_argument("--push_to_hub", action="store_true", help="Whether or not to pu...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `random`

Occurrences: 3

Context: ... json import logging import math import os import random from pathlib import Path  import datasets import ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `raw_datasets`

Occurrences: 13

Context: ...ading and loading a dataset from the hub.         raw_datasets = load_dataset(             args.dataset_name, ar...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `remove_columns`

Occurrences: 1

Context: ...ign_labels,             batched=True,             remove_columns=raw_datasets["train"].column_names,             d...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `repo_id`

Occurrences: 7

Context: ...ute().name             # Create repo and retrieve repo_id             api = HfApi()             repo_id = a...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `repo_name`

Occurrences: 5

Context: ...args.push_to_hub:             # Retrieve of infer repo_name             repo_name = args.hub_model_id        ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...             repo_id=repo_id,                     repo_type="model",                     token=args.hub_token...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `report_to`

Occurrences: 2

Context: ...ging.",     )     parser.add_argument(         "--report_to",         type=str,         default="all",       ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   # Will error if the minimal version of Transfor...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...if len(tokenizer) > embedding_size:         model.resize_token_embeddings(len(tokenizer))      # Model has labels -> use th...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 7

Context: ...poch.",     )     parser.add_argument(         "--resume_from_checkpoint",         type=str,         default=None,        ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `resume_step`

Occurrences: 7

Context: ...difference.replace("epoch_", "")) + 1             resume_step = None             completed_steps = starting_epo...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `return_entity_level_metrics`

Occurrences: 2

Context: ...them.",     )     parser.add_argument(         "--return_entity_level_metrics",         action="store_true",         help="Indi...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `samples_seen`

Occurrences: 4

Context: ...              break          model.eval()         samples_seen = 0         for step, batch in enumerate(eval_dat...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `save_function`

Occurrences: 2

Context: ...dir, is_main_process=accelerator.is_main_process, save_function=accelerator.save             )             if acc...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...r.unwrap_model(model)             unwrapped_model.save_pretrained(                 args.output_dir, is_main_process...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `save_state`

Occurrences: 2

Context: ..._dir, output_dir)                     accelerator.save_state(output_dir)              if completed_steps >= ar...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `scratch`

Occurrences: 5

Context: ...         help="Model type to use if training from scratch.",         choices=MODEL_TYPES,     )     parser....

[View in documentation](run_ner_no_trainer.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...ng import get_logger from accelerate.utils import set_seed from datasets import ClassLabel, load_dataset fro...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `set_verbosity_error`

Occurrences: 2

Context: ...y_info()     else:         datasets.utils.logging.set_verbosity_error()         transformers.utils.logging.set_verbosit...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...sity_warning()         transformers.utils.logging.set_verbosity_info()     else:         datasets.utils.logging.set_ve...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `set_verbosity_warning`

Occurrences: 1

Context: ...ocal_main_process:         datasets.utils.logging.set_verbosity_warning()         transformers.utils.logging.set_verbosit...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `skip_first_batches`

Occurrences: 1

Context: ...point             active_dataloader = accelerator.skip_first_batches(train_dataloader, resume_step)         else:     ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `starting_epoch`

Occurrences: 7

Context: ...s_local_main_process)     completed_steps = 0     starting_epoch = 0     # Potentially load in the weights and sta...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `store_true`

Occurrences: 8

Context: ...t(         "--pad_to_max_length",         action="store_true",         help="If passed, pad all samples to `ma...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `sync_gradients`

Occurrences: 1

Context: ..._steps % checkpointing_steps == 0 and accelerator.sync_gradients:                     output_dir = f"step_{complet...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `task_name`

Occurrences: 4

Context: ...rner.",     )     parser.add_argument(         "--task_name",         type=str,         default="ner",       ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `text_column_name`

Occurrences: 7

Context: ... data."     )     parser.add_argument(         "--text_column_name",         type=str,         default=None,        ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `tokenize_and_align_labels`

Occurrences: 2

Context: ...ll texts and align the labels with them.      def tokenize_and_align_labels(examples):         tokenized_inputs = tokenizer( ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `tokenized_inputs`

Occurrences: 4

Context: ... def tokenize_and_align_labels(examples):         tokenized_inputs = tokenizer(             examples[text_column_nam...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `tokenizer_name`

Occurrences: 4

Context: ..._name",     )     parser.add_argument(         "--tokenizer_name",         type=str,         default=None,        ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `tokenizer_name_or_path`

Occurrences: 4

Context: ...iating a new config instance from scratch.")      tokenizer_name_or_path = args.tokenizer_name if args.tokenizer_name else...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `torch`

Occurrences: 5

Context: ...     "seqeval", #     "datasets >= 1.8.0", #     "torch >= 1.3", #     "evaluate", # ] # ///  """ Fine-tu...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...ad_dataset from huggingface_hub import HfApi from torch.utils.data import DataLoader from tqdm.auto import tqdm  imp...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `total_batch_size`

Occurrences: 2

Context: ...erall_accuracy"],             }      # Train!     total_batch_size = args.per_device_train_batch_size * accelerator....

[View in documentation](run_ner_no_trainer.py_docs.md)

### `total_loss`

Occurrences: 4

Context: ...rain()         if args.with_tracking:             total_loss = 0         if args.resume_from_checkpoint and ep...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `tqdm`

Occurrences: 3

Context: ...fApi from torch.utils.data import DataLoader from tqdm.auto import tqdm  import transformers from transf...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `tqdm.auto`

Occurrences: 1

Context: ...fApi from torch.utils.data import DataLoader from tqdm.auto import tqdm  import transformers from transformer...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `train_dataloader`

Occurrences: 12

Context: ...izer, pad_to_multiple_of=pad_to_multiple_of)      train_dataloader = DataLoader(         train_dataset, shuffle=True...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `train_dataset`

Occurrences: 5

Context: ...sc="Running tokenizer on dataset",         )      train_dataset = processed_raw_datasets["train"]     eval_datase...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `train_file`

Occurrences: 8

Context: ...ary).",     )     parser.add_argument(         "--train_file", type=str, default=None, help="A csv or a json f...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `train_loss`

Occurrences: 2

Context: ...     "seqeval": eval_metric,                     "train_loss": total_loss.item() / len(train_dataloader),     ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `training_difference`

Occurrences: 4

Context: ...      # Extract `epoch_{i}` or `step_{i}`         training_difference = os.path.splitext(path)[0]          if "epoch" i...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `transformers`

Occurrences: 9

Context: ... License.  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `transformers.utils`

Occurrences: 4

Context: ... default_data_collator,     get_scheduler, ) from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_ner_no_trainer.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   # Will error if the mini...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `true_labels`

Occurrences: 2

Context: ...ld_label in zip(y_pred, y_true)         ]         true_labels = [             [label_list[l] for (p, l) in zip(...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `true_predictions`

Occurrences: 2

Context: ...  # Remove ignored index (special tokens)         true_predictions = [             [label_list[p] for (p, l) in zip(...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `trust_remote_code`

Occurrences: 15

Context: ... Model Hub.")     parser.add_argument(         "--trust_remote_code",         action="store_true",         help=(    ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `unique_labels`

Occurrences: 4

Context: ...e labels.     def get_label_list(labels):         unique_labels = set()         for label in labels:             ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `unwrap_model`

Occurrences: 2

Context: ...ryone()             unwrapped_model = accelerator.unwrap_model(model)             unwrapped_model.save_pretraine...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `unwrapped_model`

Occurrences: 4

Context: ...      accelerator.wait_for_everyone()             unwrapped_model = accelerator.unwrap_model(model)             unw...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `upload_folder`

Occurrences: 2

Context: ...e_pretrained(args.output_dir)                 api.upload_folder(                     commit_message=f"Training in...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `use_fast`

Occurrences: 2

Context: ...m_pretrained(             tokenizer_name_or_path, use_fast=True, add_prefix_space=True, trust_remote_code=ar...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `validation_file`

Occurrences: 8

Context: ... data."     )     parser.add_argument(         "--validation_file", type=str, default=None, help="A csv or a json f...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `wait_for_everyone`

Occurrences: 4

Context: ...s(args.output_dir, exist_ok=True)     accelerator.wait_for_everyone()      # Get the datasets: you can either provide...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `weight_decay`

Occurrences: 4

Context: ...eriod) to use.",     )     parser.add_argument("--weight_decay", type=float, default=0.0, help="Weight decay to ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `with_tracking`

Occurrences: 8

Context: ...lder.",     )     parser.add_argument(         "--with_tracking",         action="store_true",         help="Whet...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `word_ids`

Occurrences: 3

Context: ...umerate(examples[label_column_name]):             word_ids = tokenized_inputs.word_ids(batch_index=i)       ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `word_idx`

Occurrences: 6

Context: ...= None             label_ids = []             for word_idx in word_ids:                 # Special tokens hav...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `y_pred`

Occurrences: 4

Context: ...rays         if device.type == "cpu":             y_pred = predictions.detach().clone().numpy()           ...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `y_true`

Occurrences: 4

Context: ... predictions.detach().clone().numpy()             y_true = references.detach().clone().numpy()         els...

[View in documentation](run_ner_no_trainer.py_docs.md)

### `zero_grad`

Occurrences: 1

Context: ...    lr_scheduler.step()                 optimizer.zero_grad()                 progress_bar.update(1)         ...

[View in documentation](run_ner_no_trainer.py_docs.md)

