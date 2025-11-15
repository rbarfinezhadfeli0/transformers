# Keywords: run_qa_no_trainer.py

**File**: `examples/pytorch/question-answering/run_qa_no_trainer.py`
**Keywords extracted**: 243

---

## Keyword Index

### `Accelerator`

Occurrences: 3

Context: ...t numpy as np import torch from accelerate import Accelerator from accelerate.logging import get_logger from ac...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ...dent=4)   def parse_args():     parser = argparse.ArgumentParser(description="Finetune a transformers model on a Q...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `AutoConfig`

Occurrences: 3

Context: ...port (     CONFIG_MAPPING,     MODEL_MAPPING,     AutoConfig,     AutoModelForQuestionAnswering,     AutoToken...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `AutoModelForQuestionAnswering`

Occurrences: 3

Context: ...G_MAPPING,     MODEL_MAPPING,     AutoConfig,     AutoModelForQuestionAnswering,     AutoTokenizer,     DataCollatorWithPadding, ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...utoConfig,     AutoModelForQuestionAnswering,     AutoTokenizer,     DataCollatorWithPadding,     EvalPrediction,...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `DataCollatorWithPadding`

Occurrences: 3

Context: ...ModelForQuestionAnswering,     AutoTokenizer,     DataCollatorWithPadding,     EvalPrediction,     SchedulerType,     defau...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `DataFrame`

Occurrences: 1

Context: ...r custom dataset (from files, python dict, pandas DataFrame, etc) at     # https://huggingface.co/docs/datase...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `DataLoader`

Occurrences: 4

Context: ...ace_hub import HfApi from torch.utils.data import DataLoader from tqdm.auto import tqdm from utils_qa import p...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `DataLoaders`

Occurrences: 1

Context: ...he training set: {train_dataset[index]}.")      # DataLoaders creation:     if args.pad_to_max_length:         ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `EvalPrediction`

Occurrences: 2

Context: ...  AutoTokenizer,     DataCollatorWithPadding,     EvalPrediction,     SchedulerType,     default_data_collator,   ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ...s import load_dataset from huggingface_hub import HfApi from torch.utils.data import DataLoader from tqdm...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...decay and the other not.     no_decay = ["bias", "LayerNorm.weight"]     optimizer_grouped_parameters = [    ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `Path`

Occurrences: 3

Context: ... math import os import random from pathlib import Path  import datasets import evaluate import numpy as ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `SchedulerType`

Occurrences: 2

Context: ... DataCollatorWithPadding,     EvalPrediction,     SchedulerType,     default_data_collator,     get_scheduler, ) ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `TensorBoard`

Occurrences: 1

Context: ...         experiment_config = vars(args)         # TensorBoard cannot log Enums, need the raw value         expe...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...  and args.test_file is None     ):         raise ValueError("Need either a dataset name or a training/validat...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `accelerate`

Occurrences: 3

Context: ...ort evaluate import numpy as np import torch from accelerate import Accelerator from accelerate.logging import...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `accelerate.logging`

Occurrences: 1

Context: ...ort torch from accelerate import Accelerator from accelerate.logging import get_logger from accelerate.utils import se...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...or from accelerate.logging import get_logger from accelerate.utils import set_seed from datasets import load_dataset...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `accelerator_log_kwargs`

Occurrences: 4

Context: ...l supported trackers     # in the environment     accelerator_log_kwargs = {}      if args.with_tracking:         accelera...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `active_dataloader`

Occurrences: 3

Context: ...oader when resuming from a checkpoint             active_dataloader = accelerator.skip_first_batches(train_dataloader...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `add_argument`

Occurrences: 42

Context: ...s model on a Question Answering task")     parser.add_argument(         "--dataset_name",         type=str,     ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `all_end_logits`

Occurrences: 8

Context: ...eval_batch_size}")      all_start_logits = []     all_end_logits = []      model.eval()      for step, batch in en...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `all_results`

Occurrences: 2

Context: ...ed_metrics(results, output_dir, file_name: str = "all_results.json", metric_key_prefix: str = "eval"):     """ ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `all_start_logits`

Occurrences: 10

Context: ...h size = {args.per_device_eval_batch_size}")      all_start_logits = []     all_end_logits = []      model.eval()   ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `another`

Occurrences: 2

Context: ...  "and end predictions are not conditioned on one another."         ),     )     parser.add_argument(      ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `answer_column_name`

Occurrences: 3

Context: ...context" in column_names else column_names[1]     answer_column_name = "answers" if "answers" in column_names else col...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `answer_start`

Occurrences: 2

Context: ... cls_index as answer.             if len(answers["answer_start"]) == 0:                 tokenized_examples["star...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `argparse`

Occurrences: 2

Context: .... Pointers for this are left as comments.  import argparse import json import logging import math import os ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `batch_size`

Occurrences: 7

Context: ..._dataset, shuffle=True, collate_fn=data_collator, batch_size=args.per_device_train_batch_size     )      eval_...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `bos_token_id`

Occurrences: 2

Context: ...okenizer.cls_token_id)             elif tokenizer.bos_token_id in input_ids:                 cls_index = input_i...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...  get_scheduler, ) from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `checkpoint`

Occurrences: 6

Context: ...     help="If the training should continue from a checkpoint folder.",     )     parser.add_argument(         ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ...or args.resume_from_checkpoint != "":             checkpoint_path = args.resume_from_checkpoint             path = ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `checkpointing_steps`

Occurrences: 10

Context: ...     ),     )     parser.add_argument(         "--checkpointing_steps",         type=str,         default=None,        ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `cls_index`

Occurrences: 8

Context: ...enizer.cls_token_id in input_ids:                 cls_index = input_ids.index(tokenizer.cls_token_id)        ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `cls_token_id`

Occurrences: 2

Context: ...examples["input_ids"][i]             if tokenizer.cls_token_id in input_ids:                 cls_index = input_i...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `collate_fn`

Occurrences: 3

Context: ... DataLoader(         train_dataset, shuffle=True, collate_fn=data_collator, batch_size=args.per_device_train_b...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `column_names`

Occurrences: 11

Context: ...ghtly different for training and evaluation.      column_names = raw_datasets["train"].column_names      questio...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `comet_ml`

Occurrences: 1

Context: ... are `"tensorboard"`,'             ' `"wandb"`, `"comet_ml"` and `"clearml"`. Use `"all"` (default) to repor...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `commit_message`

Occurrences: 2

Context: ...           api.upload_folder(                     commit_message=f"Training in progress epoch {epoch}",           ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `completed_steps`

Occurrences: 10

Context: ...isable=not accelerator.is_local_main_process)     completed_steps = 0     starting_epoch = 0      # Potentially loa...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `config_name`

Occurrences: 3

Context: ...=False,     )     parser.add_argument(         "--config_name",         type=str,         default=None,        ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `constant_with_warmup`

Occurrences: 1

Context: ...cosine_with_restarts", "polynomial", "constant", "constant_with_warmup"],     )     parser.add_argument(         "--num_...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `context_column_name`

Occurrences: 5

Context: ...uestion" in column_names else column_names[0]     context_column_name = "context" if "context" in column_names else col...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `context_index`

Occurrences: 2

Context: ... = tokenized_examples.sequence_ids(i)             context_index = 1 if pad_on_right else 0              # One exa...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `cosine_with_restarts`

Occurrences: 1

Context: ...e to use.",         choices=["linear", "cosine", "cosine_with_restarts", "polynomial", "constant", "constant_with_warmup...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `create_and_fill_np_array`

Occurrences: 5

Context: ...dation_data * max_length_of_output_tensor     def create_and_fill_np_array(start_or_end_logits, dataset, max_len):         "...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `create_repo`

Occurrences: 1

Context: ...          api = HfApi()             repo_id = api.create_repo(repo_name, exist_ok=True, token=args.hub_token).r...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `data_collator`

Occurrences: 5

Context: ... convert everything         # to tensors.         data_collator = default_data_collator     else:         # Other...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `data_files`

Occurrences: 6

Context: ...rgs.trust_remote_code         )     else:         data_files = {}         if args.train_file is not None:     ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `dataset`

Occurrences: 21

Context: ...      default=None,         help="The name of the dataset to use (via the datasets library).",     )     pa...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `dataset_config_name`

Occurrences: 2

Context: ...ary).",     )     parser.add_argument(         "--dataset_config_name",         type=str,         default=None,        ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `dataset_name`

Occurrences: 4

Context: ...wering task")     parser.add_argument(         "--dataset_name",         type=str,         default=None,        ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `datasets`

Occurrences: 14

Context: ...os import random from pathlib import Path  import datasets import evaluate import numpy as np import torch f...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `default_data_collator`

Occurrences: 2

Context: ...dding,     EvalPrediction,     SchedulerType,     default_data_collator,     get_scheduler, ) from transformers.utils imp...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `do_eval`

Occurrences: 1

Context: ... not in raw_datasets:         raise ValueError("--do_eval requires a validation dataset")     eval_examples...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `do_predict`

Occurrences: 6

Context: ... training data."     )     parser.add_argument("--do_predict", action="store_true", help="To do prediction on ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `do_train`

Occurrences: 1

Context: ... not in raw_datasets:         raise ValueError("--do_train requires a train dataset")     train_dataset = ra...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `doc_stride`

Occurrences: 3

Context: ...e training.")     parser.add_argument(         "--doc_stride",         type=int,         default=128,         ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `end_char`

Occurrences: 3

Context: ...char = answers["answer_start"][0]                 end_char = start_char + len(answers["text"][0])           ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `end_logits`

Occurrences: 10

Context: ...  start_logits = outputs.start_logits             end_logits = outputs.end_logits              if not args.pad...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `end_logits_concat`

Occurrences: 4

Context: ...rray(all_start_logits, eval_dataset, max_len)     end_logits_concat = create_and_fill_np_array(all_end_logits, eval_d...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `end_positions`

Occurrences: 5

Context: ...        # help us compute the start_positions and end_positions.         offset_mapping = tokenized_examples.pop(...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `eval_dataloader`

Occurrences: 4

Context: ...ove_columns(["example_id", "offset_mapping"])     eval_dataloader = DataLoader(         eval_dataset_for_model, col...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `eval_dataset`

Occurrences: 9

Context: ...   with accelerator.main_process_first():         eval_dataset = eval_examples.map(             prepare_validati...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `eval_dataset_for_model`

Occurrences: 2

Context: ..._size=args.per_device_train_batch_size     )      eval_dataset_for_model = eval_dataset.remove_columns(["example_id", "off...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `eval_examples`

Occurrences: 5

Context: ...or("--do_eval requires a validation dataset")     eval_examples = raw_datasets["validation"]     if args.max_eval...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `eval_metric`

Occurrences: 5

Context: ...n(eval_examples, eval_dataset, outputs_numpy)     eval_metric = metric.compute(predictions=prediction.predictio...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `evaluate`

Occurrences: 2

Context: ... from pathlib import Path  import datasets import evaluate import numpy as np import torch from accelerate i...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `example_id`

Occurrences: 5

Context: ...e context, so we keep the         # corresponding example_id and we will store the offset mappings.         to...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ...             repo_id = api.create_repo(repo_name, exist_ok=True, token=args.hub_token).repo_id              ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `experiment_config`

Occurrences: 4

Context: ... main process.     if args.with_tracking:         experiment_config = vars(args)         # TensorBoard cannot log Enu...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `file_name`

Occurrences: 3

Context: ...   def save_prefixed_metrics(results, output_dir, file_name: str = "all_results.json", metric_key_prefix: str...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `files`

Occurrences: 3

Context: ...ide your own CSV/JSON/TXT training and evaluation files (see below)     # or just provide the name of one...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `folder_path`

Occurrences: 2

Context: ...g in progress epoch {epoch}",                     folder_path=args.output_dir,                     repo_id=repo...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `formatted_predictions`

Occurrences: 3

Context: ...     if args.version_2_with_negative:             formatted_predictions = [                 {"id": k, "prediction_text": ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...h")         model = AutoModelForQuestionAnswering.from_config(config, trust_remote_code=args.trust_remote_code)...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...kenizer     #     # In distributed training, the .from_pretrained methods guarantee that only one local process can...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...             args.model_name_or_path,             from_tf=bool(".ckpt" in args.model_name_or_path),        ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `gather_for_metrics`

Occurrences: 5

Context: ...te it with the outputs gathered using accelerator.gather_for_metrics         for i, output_logit in enumerate(start_or...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `get_logger`

Occurrences: 2

Context: ...import Accelerator from accelerate.logging import get_logger from accelerate.utils import set_seed from datase...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `get_scheduler`

Occurrences: 2

Context: ...    SchedulerType,     default_data_collator,     get_scheduler, ) from transformers.utils import check_min_versi...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 10

Context: ...ochs.",     )     parser.add_argument(         "--gradient_accumulation_steps",         type=int,         default=1,         he...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `here`

Occurrences: 2

Context: ...'re using tracking, we also need to initialize it here and it will by default pick up all supported trac...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `hub_model_id`

Occurrences: 2

Context: ...to the Hub.")     parser.add_argument(         "--hub_model_id", type=str, help="The name of the repository to k...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `hub_token`

Occurrences: 4

Context: ...l `output_dir`."     )     parser.add_argument("--hub_token", type=str, help="The token to use to push to the...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `huggingface.co`

Occurrences: 3

Context: ...Path to pretrained model or model identifier from huggingface.co/models.",         required=False,     )     parse...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...t set_seed from datasets import load_dataset from huggingface_hub import HfApi from torch.utils.data import DataLoa...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `init_trackers`

Occurrences: 1

Context: ...ig["lr_scheduler_type"].value         accelerator.init_trackers("qa_no_trainer", experiment_config)      # Train!...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `input_ids`

Occurrences: 8

Context: ...wers with the index of the CLS token.             input_ids = tokenized_examples["input_ids"][i]             ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `is_dir`

Occurrences: 1

Context: ...s = [f.name for f in os.scandir(os.getcwd()) if f.is_dir()]             dirs.sort(key=os.path.getctime)   ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `is_local_main_process`

Occurrences: 2

Context: ...tate, main_process_only=False)     if accelerator.is_local_main_process:         datasets.utils.logging.set_verbosity_war...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `is_main_process`

Occurrences: 7

Context: ...Handle the repository creation     if accelerator.is_main_process:         if args.push_to_hub:             # Retri...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `json`

Occurrences: 15

Context: ...his are left as comments.  import argparse import json import logging import math import os import rando...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `label_ids`

Occurrences: 3

Context: ...EvalPrediction(predictions=formatted_predictions, label_ids=references)      metric = evaluate.load("squad_v2...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `learning_rate`

Occurrences: 2

Context: ...ader.",     )     parser.add_argument(         "--learning_rate",         type=float,         default=5e-5,      ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `len_of_validation_data`

Occurrences: 2

Context: ...quad")      # Create and fill numpy array of size len_of_validation_data * max_length_of_output_tensor     def create_and_...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...lerate.utils import set_seed from datasets import load_dataset from huggingface_hub import HfApi from torch.util...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `load_from_cache_file`

Occurrences: 3

Context: ...         remove_columns=column_names,             load_from_cache_file=not args.overwrite_cache,             desc="Runni...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `load_state`

Occurrences: 1

Context: ...eckpoint: {checkpoint_path}")         accelerator.load_state(checkpoint_path)         # Extract `epoch_{i}` or...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `loading_datasets`

Occurrences: 1

Context: ...tc) at     # https://huggingface.co/docs/datasets/loading_datasets.      # Load pretrained model and tokenizer     #...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `log_with`

Occurrences: 1

Context: ...gs.with_tracking:         accelerator_log_kwargs["log_with"] = args.report_to         accelerator_log_kwargs...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `logging`

Occurrences: 9

Context: ... as comments.  import argparse import json import logging import math import os import random from pathlib ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `logits_concat`

Occurrences: 4

Context: ...eate a numpy array and fill it with -100.         logits_concat = np.full((len(dataset), max_len), -100, dtype=np...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `lr_scheduler`

Occurrences: 4

Context: ...poch         overrode_max_train_steps = True      lr_scheduler = get_scheduler(         name=args.lr_scheduler_t...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `lr_scheduler_type`

Occurrences: 4

Context: ...pass.",     )     parser.add_argument(         "--lr_scheduler_type",         type=SchedulerType,         default="li...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `main_process_first`

Occurrences: 3

Context: ...e train feature from dataset     with accelerator.main_process_first():         train_dataset = train_dataset.map(    ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `main_process_only`

Occurrences: 1

Context: ...ng.INFO,     )     logger.info(accelerator.state, main_process_only=False)     if accelerator.is_local_main_process: ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `math`

Occurrences: 5

Context: ...import argparse import json import logging import math import os import random from pathlib import Path ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `max_answer_length`

Occurrences: 3

Context: ...swer.",     )     parser.add_argument(         "--max_answer_length",         type=int,         default=30,         h...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `max_eval_samples`

Occurrences: 5

Context: ...     ),     )     parser.add_argument(         "--max_eval_samples",         type=int,         default=None,        ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `max_len`

Occurrences: 9

Context: ...e_and_fill_np_array(start_or_end_logits, dataset, max_len):         """         Create and fill numpy array...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `max_length`

Occurrences: 6

Context: ...d" if pad_on_right else "only_first",             max_length=max_seq_length,             stride=args.doc_strid...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `max_length_of_output_tensor`

Occurrences: 2

Context: ...fill numpy array of size len_of_validation_data * max_length_of_output_tensor     def create_and_fill_np_array(start_or_end_log...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `max_predict_samples`

Occurrences: 5

Context: ...n sets"     )     parser.add_argument(         "--max_predict_samples",         type=int,         default=None,        ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `max_seq_length`

Occurrences: 10

Context: ... data."     )     parser.add_argument(         "--max_seq_length",         type=int,         default=384,         ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `max_train_samples`

Occurrences: 5

Context: ...     ),     )     parser.add_argument(         "--max_train_samples",         type=int,         default=None,        ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `max_train_steps`

Occurrences: 10

Context: ...to perform.")     parser.add_argument(         "--max_train_steps",         type=int,         default=None,        ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `metric_key_prefix`

Occurrences: 5

Context: ... output_dir, file_name: str = "all_results.json", metric_key_prefix: str = "eval"):     """     Save results while pr...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `mixed_precision`

Occurrences: 2

Context: ... we pad to multiple of 16.         if accelerator.mixed_precision == "fp8":             pad_to_multiple_of = 16    ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `model_max_length`

Occurrences: 4

Context: ...= "right"      if args.max_seq_length > tokenizer.model_max_length:         logger.warning(             f"The max_se...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...Pretrained config name or path if not the same as model_name",     )     parser.add_argument(         "--token...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `model_name_or_path`

Occurrences: 8

Context: ...used.",     )     parser.add_argument(         "--model_name_or_path",         type=str,         help="Path to pretrai...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...rticular problem to have better documentation of `model_type` MODEL_CONFIG_CLASSES = list(MODEL_MAPPING.keys()...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `n_best_size`

Occurrences: 3

Context: ...unks.",     )     parser.add_argument(         "--n_best_size",         type=int,         default=20,         h...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `named_parameters`

Occurrences: 2

Context: ...     {             "params": [p for n, p in model.named_parameters() if not any(nd in n for nd in no_decay)],       ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `no_answer_probability`

Occurrences: 1

Context: ...                 {"id": k, "prediction_text": v, "no_answer_probability": 0.0} for k, v in predictions.items()           ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `no_decay`

Occurrences: 3

Context: ...ups, one with weight decay and the other not.     no_decay = ["bias", "LayerNorm.weight"]     optimizer_grou...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `no_grad`

Occurrences: 2

Context: ...in enumerate(eval_dataloader):         with torch.no_grad():             outputs = model(**batch)          ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `null_score_diff_threshold`

Occurrences: 3

Context: ...swer.",     )     parser.add_argument(         "--null_score_diff_threshold",         type=float,         default=0.0,       ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `num_proc`

Occurrences: 3

Context: ...n_features,             batched=True,             num_proc=args.preprocessing_num_workers,             remov...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `num_processes`

Occurrences: 3

Context: ..._warmup_steps=args.num_warmup_steps * accelerator.num_processes,         num_training_steps=args.max_train_steps ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `num_train_epochs`

Occurrences: 8

Context: ...Weight decay to use.")     parser.add_argument("--num_train_epochs", type=int, default=3, help="Total number of trai...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `num_training_steps`

Occurrences: 1

Context: ...warmup_steps * accelerator.num_processes,         num_training_steps=args.max_train_steps         if overrode_max_trai...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `num_update_steps_per_epoch`

Occurrences: 6

Context: ...g steps.     overrode_max_train_steps = False     num_update_steps_per_epoch = math.ceil(len(train_dataloader) / args.gradient...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `num_warmup_steps`

Occurrences: 3

Context: ...rmup"],     )     parser.add_argument(         "--num_warmup_steps", type=int, default=0, help="Number of steps for ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `numpy`

Occurrences: 12

Context: ...port Path  import datasets import evaluate import numpy as np import torch from accelerate import Acceler...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `offset_mapping`

Occurrences: 8

Context: ...te the start_positions and end_positions.         offset_mapping = tokenized_examples.pop("offset_mapping")       ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `only_first`

Occurrences: 2

Context: ...   truncation="only_second" if pad_on_right else "only_first",             max_length=max_seq_length,         ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `only_second`

Occurrences: 2

Context: ...se question_column_name],             truncation="only_second" if pad_on_right else "only_first",             m...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `optimizer_grouped_parameters`

Occurrences: 2

Context: ....     no_decay = ["bias", "LayerNorm.weight"]     optimizer_grouped_parameters = [         {             "params": [p for n, p i...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `output_dir`

Occurrences: 34

Context: ...FIG_CLASSES)   def save_prefixed_metrics(results, output_dir, file_name: str = "all_results.json", metric_key_...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `output_logit`

Occurrences: 5

Context: ...ing accelerator.gather_for_metrics         for i, output_logit in enumerate(start_or_end_logits):  # populate co...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `outputs_numpy`

Occurrences: 4

Context: ... del all_start_logits     del all_end_logits      outputs_numpy = (start_logits_concat, end_logits_concat)     pr...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `overflow_to_sample_mapping`

Occurrences: 2

Context: ...         sample_mapping = tokenized_examples.pop("overflow_to_sample_mapping")         # The offset mappings will give us a ma...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `overrode_max_train_steps`

Occurrences: 4

Context: ...and math around the number of training steps.     overrode_max_train_steps = False     num_update_steps_per_epoch = math.cei...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `overwrite_cache`

Occurrences: 4

Context: ...     ),     )     parser.add_argument(         "--overwrite_cache", action="store_true", help="Overwrite the cached...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `pad_across_processes`

Occurrences: 4

Context: ...thered                 start_logits = accelerator.pad_across_processes(start_logits, dim=1, pad_index=-100)             ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `pad_index`

Occurrences: 4

Context: ...lerator.pad_across_processes(start_logits, dim=1, pad_index=-100)                 end_logits = accelerator.pa...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `pad_on_right`

Occurrences: 10

Context: ... do (question|context) or (context|question).     pad_on_right = tokenizer.padding_side == "right"      if args....

[View in documentation](run_qa_no_trainer.py_docs.md)

### `pad_to_max_length`

Occurrences: 7

Context: ...         " sequences shorter will be padded if `--pad_to_max_length` is passed."         ),     )     parser.add_argu...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 6

Context: ...ples passed). When using mixed precision, we add `pad_to_multiple_of=8` to pad all tensors to multiple         # of 8s...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ... (context|question).     pad_on_right = tokenizer.padding_side == "right"      if args.max_seq_length > tokenize...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `parse_args`

Occurrences: 3

Context: ... f:         json.dump(results, f, indent=4)   def parse_args():     parser = argparse.ArgumentParser(descripti...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ... logging import math import os import random from pathlib import Path  import datasets import evaluate impo...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 5

Context: ...ader.",     )     parser.add_argument(         "--per_device_eval_batch_size",         type=int,         default=8,         he...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 4

Context: ...ary).",     )     parser.add_argument(         "--per_device_train_batch_size",         type=int,         default=8,         he...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `post_processing_function`

Occurrences: 3

Context: ...ch_size         )      # Post-processing:     def post_processing_function(examples, features, predictions, stage="eval"):  ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `postprocess_qa_predictions`

Occurrences: 2

Context: ...r from tqdm.auto import tqdm from utils_qa import postprocess_qa_predictions  import transformers from transformers import (  ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `predict_dataloader`

Occurrences: 2

Context: ...columns(["example_id", "offset_mapping"])         predict_dataloader = DataLoader(             predict_dataset_for_mod...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `predict_dataset`

Occurrences: 8

Context: ...ith accelerator.main_process_first():             predict_dataset = predict_examples.map(                 prepare_v...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `predict_dataset_for_model`

Occurrences: 2

Context: ...batch_size     )      if args.do_predict:         predict_dataset_for_model = predict_dataset.remove_columns(["example_id", "...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `predict_examples`

Occurrences: 5

Context: ...r("--do_predict requires a test dataset")         predict_examples = raw_datasets["test"]         if args.max_predic...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `predict_metric`

Occurrences: 3

Context: ...examples, predict_dataset, outputs_numpy)         predict_metric = metric.compute(predictions=prediction.predictio...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `prediction_text`

Occurrences: 2

Context: ...matted_predictions = [                 {"id": k, "prediction_text": v, "no_answer_probability": 0.0} for k, v in pr...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `prepare_train_features`

Occurrences: 2

Context: ...max_length)      # Training preprocessing     def prepare_train_features(examples):         # Some of the questions have l...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `prepare_validation_features`

Occurrences: 3

Context: ...samples))      # Validation preprocessing     def prepare_validation_features(examples):         # Some of the questions have l...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `preprocessing_num_workers`

Occurrences: 4

Context: ... data."     )     parser.add_argument(         "--preprocessing_num_workers", type=int, default=1, help="A csv or a json file...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `progress_bar`

Occurrences: 4

Context: ...y show the progress bar once on each machine.     progress_bar = tqdm(range(args.max_train_steps), disable=not a...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `project_dir`

Occurrences: 1

Context: ... = args.report_to         accelerator_log_kwargs["project_dir"] = args.output_dir      accelerator = Accelerato...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...ces=MODEL_TYPES,     )     parser.add_argument("--push_to_hub", action="store_true", help="Whether or not to pu...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `qa_no_trainer`

Occurrences: 1

Context: ...r_type"].value         accelerator.init_trackers("qa_no_trainer", experiment_config)      # Train!     total_batc...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `question_column_name`

Occurrences: 9

Context: ...n_names = raw_datasets["train"].column_names      question_column_name = "question" if "question" in column_names else c...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `random`

Occurrences: 3

Context: ... json import logging import math import os import random from pathlib import Path  import datasets import ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `raw_datasets`

Occurrences: 9

Context: ...ading and loading a dataset from the hub.         raw_datasets = load_dataset(             args.dataset_name, ar...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `remove_columns`

Occurrences: 5

Context: ..._proc=args.preprocessing_num_workers,             remove_columns=column_names,             load_from_cache_file=no...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `repo_id`

Occurrences: 7

Context: ...ute().name             # Create repo and retrieve repo_id             api = HfApi()             repo_id = a...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `repo_name`

Occurrences: 5

Context: ...args.push_to_hub:             # Retrieve of infer repo_name             repo_name = args.hub_model_id        ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...             repo_id=repo_id,                     repo_type="model",                     token=args.hub_token...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `report_to`

Occurrences: 2

Context: ...ging.",     )     parser.add_argument(         "--report_to",         type=str,         default="all",       ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   # Will error if the minimal version of Transfor...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 7

Context: ...poch.",     )     parser.add_argument(         "--resume_from_checkpoint",         type=str,         default=None,        ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `resume_step`

Occurrences: 7

Context: ...difference.replace("epoch_", "")) + 1             resume_step = None             completed_steps = starting_epo...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `return_offsets_mapping`

Occurrences: 2

Context: ...      return_overflowing_tokens=True,             return_offsets_mapping=True,             padding="max_length" if args.pa...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 2

Context: ...,             stride=args.doc_stride,             return_overflowing_tokens=True,             return_offsets_mapping=True,   ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `sample_index`

Occurrences: 4

Context: ...example containing this span of text.             sample_index = sample_mapping[i]             answers = example...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `sample_mapping`

Occurrences: 4

Context: ...ing example. This key gives us just that.         sample_mapping = tokenized_examples.pop("overflow_to_sample_mapp...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `save_function`

Occurrences: 2

Context: ...dir, is_main_process=accelerator.is_main_process, save_function=accelerator.save             )             if acc...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `save_prefixed_metrics`

Occurrences: 2

Context: ...odel_type for conf in MODEL_CONFIG_CLASSES)   def save_prefixed_metrics(results, output_dir, file_name: str = "all_result...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...r.unwrap_model(model)             unwrapped_model.save_pretrained(                 args.output_dir, is_main_process...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `save_state`

Occurrences: 2

Context: ..._dir, output_dir)                     accelerator.save_state(output_dir)              if completed_steps >= ar...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `scratch`

Occurrences: 4

Context: ...         help="Model type to use if training from scratch.",         choices=MODEL_TYPES,     )     parser....

[View in documentation](run_qa_no_trainer.py_docs.md)

### `sequence_ids`

Occurrences: 7

Context: ...he context and what is the question).             sequence_ids = tokenized_examples.sequence_ids(i)             ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...ng import get_logger from accelerate.utils import set_seed from datasets import load_dataset from huggingfac...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `set_verbosity_error`

Occurrences: 2

Context: ...y_info()     else:         datasets.utils.logging.set_verbosity_error()         transformers.utils.logging.set_verbosit...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...sity_warning()         transformers.utils.logging.set_verbosity_info()     else:         datasets.utils.logging.set_ve...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `set_verbosity_warning`

Occurrences: 1

Context: ...ocal_main_process:         datasets.utils.logging.set_verbosity_warning()         transformers.utils.logging.set_verbosit...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `skip_first_batches`

Occurrences: 1

Context: ...point             active_dataloader = accelerator.skip_first_batches(train_dataloader, resume_step)         else:     ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `squad_predict`

Occurrences: 1

Context: ...v2_predict" if args.version_2_with_negative else "squad_predict"] = predict_metric          accelerator.log(log, ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `start_char`

Occurrences: 4

Context: ... index of the answer in the text.                 start_char = answers["answer_start"][0]                 end_...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `start_logits`

Occurrences: 10

Context: ...             outputs = model(**batch)             start_logits = outputs.start_logits             end_logits = o...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `start_logits_concat`

Occurrences: 4

Context: ...the tensor      # concatenate the numpy array     start_logits_concat = create_and_fill_np_array(all_start_logits, eval...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `start_or_end_logits`

Occurrences: 3

Context: ...of_output_tensor     def create_and_fill_np_array(start_or_end_logits, dataset, max_len):         """         Create an...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `start_positions`

Occurrences: 5

Context: ... context. This will         # help us compute the start_positions and end_positions.         offset_mapping = token...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `starting_epoch`

Occurrences: 7

Context: ...s_local_main_process)     completed_steps = 0     starting_epoch = 0      # Potentially load in the weights and st...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `store_true`

Occurrences: 8

Context: ...)     parser.add_argument("--do_predict", action="store_true", help="To do prediction on the question answerin...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `sync_gradients`

Occurrences: 2

Context: ...step behind the scenes             if accelerator.sync_gradients:                 progress_bar.update(1)          ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `test_file`

Occurrences: 8

Context: ... data."     )     parser.add_argument(         "--test_file", type=str, default=None, help="A csv or a json f...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `token`

Occurrences: 9

Context: ...r.add_argument("--hub_token", type=str, help="The token to use to push to the Model Hub.")     parser.add...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `token_end_index`

Occurrences: 8

Context: ... of the current span in the text.                 token_end_index = len(input_ids) - 1                 while sequen...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `token_start_index`

Occurrences: 9

Context: ... of the current span in the text.                 token_start_index = 0                 while sequence_ids[token_star...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `tokenized_examples`

Occurrences: 23

Context: ... bit the context of the previous feature.         tokenized_examples = tokenizer(             examples[question_column...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `tokenizer_name`

Occurrences: 4

Context: ..._name",     )     parser.add_argument(         "--tokenizer_name",         type=str,         default=None,        ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `torch`

Occurrences: 5

Context: ...atasets import evaluate import numpy as np import torch from accelerate import Accelerator from accelerat...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...ad_dataset from huggingface_hub import HfApi from torch.utils.data import DataLoader from tqdm.auto import tqdm from...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `total_batch_size`

Occurrences: 2

Context: ...no_trainer", experiment_config)      # Train!     total_batch_size = args.per_device_train_batch_size * accelerator....

[View in documentation](run_qa_no_trainer.py_docs.md)

### `total_loss`

Occurrences: 3

Context: ...rain()         if args.with_tracking:             total_loss = 0         if args.resume_from_checkpoint and ep...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `tqdm`

Occurrences: 3

Context: ...fApi from torch.utils.data import DataLoader from tqdm.auto import tqdm from utils_qa import postprocess...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `tqdm.auto`

Occurrences: 1

Context: ...fApi from torch.utils.data import DataLoader from tqdm.auto import tqdm from utils_qa import postprocess_qa_p...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `train_dataloader`

Occurrences: 10

Context: ...izer, pad_to_multiple_of=pad_to_multiple_of)      train_dataloader = DataLoader(         train_dataset, shuffle=True...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `train_dataset`

Occurrences: 11

Context: ...eError("--do_train requires a train dataset")     train_dataset = raw_datasets["train"]     if args.max_train_sam...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `train_file`

Occurrences: 8

Context: ...ary).",     )     parser.add_argument(         "--train_file", type=str, default=None, help="A csv or a json f...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `train_loss`

Occurrences: 1

Context: ..._negative else "squad": eval_metric,             "train_loss": total_loss.item() / len(train_dataloader),     ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `training_difference`

Occurrences: 4

Context: ...      # Extract `epoch_{i}` or `step_{i}`         training_difference = os.path.splitext(path)[0]          if "epoch" i...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...tils_qa import postprocess_qa_predictions  import transformers from transformers import (     CONFIG_MAPPING,   ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `transformers.utils`

Occurrences: 4

Context: ... default_data_collator,     get_scheduler, ) from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_qa_no_trainer.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   # Will error if the mini...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `trust_remote_code`

Occurrences: 15

Context: ... Model Hub.")     parser.add_argument(         "--trust_remote_code",         action="store_true",         help=(    ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `unwrap_model`

Occurrences: 2

Context: ...ryone()             unwrapped_model = accelerator.unwrap_model(model)             unwrapped_model.save_pretraine...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `unwrapped_model`

Occurrences: 4

Context: ...      accelerator.wait_for_everyone()             unwrapped_model = accelerator.unwrap_model(model)             unw...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `upload_folder`

Occurrences: 2

Context: ...e_pretrained(args.output_dir)                 api.upload_folder(                     commit_message=f"Training in...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `use_fast`

Occurrences: 2

Context: ...from_pretrained(             args.tokenizer_name, use_fast=True, trust_remote_code=args.trust_remote_code   ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `use_slow_tokenizer`

Occurrences: 1

Context: ..._name",     )     parser.add_argument(         "--use_slow_tokenizer",         action="store_true",         help="If p...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `utils_qa`

Occurrences: 1

Context: ...import DataLoader from tqdm.auto import tqdm from utils_qa import postprocess_qa_predictions  import transfo...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `validation_file`

Occurrences: 8

Context: ...ering model")     parser.add_argument(         "--validation_file", type=str, default=None, help="A csv or a json f...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `wait_for_everyone`

Occurrences: 3

Context: ...s(args.output_dir, exist_ok=True)     accelerator.wait_for_everyone()      # Get the datasets: you can either provide...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `weight_decay`

Occurrences: 4

Context: ...eriod) to use.",     )     parser.add_argument("--weight_decay", type=float, default=0.0, help="Weight decay to ...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `whole`

Occurrences: 4

Context: ...is not None:         # We will select sample from whole data if argument is specified         train_datas...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `with_tracking`

Occurrences: 7

Context: ...lder.",     )     parser.add_argument(         "--with_tracking",         action="store_true",         help="Whet...

[View in documentation](run_qa_no_trainer.py_docs.md)

### `zero_grad`

Occurrences: 1

Context: ...    lr_scheduler.step()                 optimizer.zero_grad()              # Checks if the accelerator has pe...

[View in documentation](run_qa_no_trainer.py_docs.md)

