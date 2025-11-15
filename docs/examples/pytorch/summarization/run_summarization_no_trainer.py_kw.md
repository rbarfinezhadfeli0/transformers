# Keywords: run_summarization_no_trainer.py

**File**: `examples/pytorch/summarization/run_summarization_no_trainer.py`
**Keywords extracted**: 208

---

## Keyword Index

### `Accelerator`

Occurrences: 3

Context: ...t numpy as np import torch from accelerate import Accelerator from accelerate.logging import get_logger from ac...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ...ts"), }   def parse_args():     parser = argparse.ArgumentParser(description="Finetune a transformers model on a s...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `AutoConfig`

Occurrences: 3

Context: ...port (     CONFIG_MAPPING,     MODEL_MAPPING,     AutoConfig,     AutoModelForSeq2SeqLM,     AutoTokenizer,   ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...G,     AutoConfig,     AutoModelForSeq2SeqLM,     AutoTokenizer,     DataCollatorForSeq2Seq,     SchedulerType,  ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `DataFrame`

Occurrences: 1

Context: ...r custom dataset (from files, python dict, pandas DataFrame, etc) at     # https://huggingface.co/docs/datase...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `DataLoader`

Occurrences: 3

Context: ...ace_hub import HfApi from torch.utils.data import DataLoader from tqdm.auto import tqdm  import transformers f...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `FileLock`

Occurrences: 2

Context: ...datasets import load_dataset from filelock import FileLock from huggingface_hub import HfApi from torch.util...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ...elock import FileLock from huggingface_hub import HfApi from torch.utils.data import DataLoader from tqdm...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...#!/usr/bin/env python # Copyright The HuggingFace Team and The HuggingFace Inc. team. All rights re...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...decay and the other not.     no_decay = ["bias", "LayerNorm.weight", "layer_norm.weight"]     optimizer_group...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `LookupError`

Occurrences: 2

Context: ...y:     nltk.data.find("tokenizers/punkt") except (LookupError, OSError):     if is_offline_mode():         rais...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `Path`

Occurrences: 3

Context: ... math import os import random from pathlib import Path  import datasets import evaluate import nltk impo...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `SchedulerType`

Occurrences: 2

Context: ...   AutoTokenizer,     DataCollatorForSeq2Seq,     SchedulerType,     get_scheduler, ) from transformers.utils imp...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `TensorBoard`

Occurrences: 1

Context: ...         experiment_config = vars(args)         # TensorBoard cannot log Enums, need the raw value         expe...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...e and args.validation_file is None:         raise ValueError("Need either a dataset name or a training/validat...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `accelerate`

Occurrences: 4

Context: .../github.com/huggingface/transformers.git", #     "accelerate >= 0.12.0", #     "datasets >= 1.8.0", #     "sen...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `accelerate.logging`

Occurrences: 1

Context: ...ort torch from accelerate import Accelerator from accelerate.logging import get_logger from accelerate.utils import se...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...or from accelerate.logging import get_logger from accelerate.utils import set_seed from datasets import load_dataset...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `accelerator_log_kwargs`

Occurrences: 4

Context: ...l supported trackers     # in the environment     accelerator_log_kwargs = {}      if args.with_tracking:         accelera...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `active_dataloader`

Occurrences: 3

Context: ...oader when resuming from a checkpoint             active_dataloader = accelerator.skip_first_batches(train_dataloader...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `add_argument`

Occurrences: 39

Context: ...ormers model on a summarization task")     parser.add_argument(         "--dataset_name",         type=str,     ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `add_batch`

Occurrences: 1

Context: ...ded_preds, decoded_labels)                 metric.add_batch(                     predictions=decoded_preds,  ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `all_results`

Occurrences: 3

Context: ...en=args.hub_token,                 )              all_results = {f"eval_{k}": v for k, v in result.items()}    ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `amazon_reviews_multi`

Occurrences: 1

Context: ... quiet=True)  summarization_name_mapping = {     "amazon_reviews_multi": ("review_body", "review_title"),     "big_paten...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `another`

Occurrences: 1

Context: ...by this script. "             "You can do it from another script, save it, and load it from here, using --t...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `argparse`

Occurrences: 2

Context: .... Pointers for this are left as comments.  import argparse import json import logging import math import os ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...          batch["input_ids"],                     attention_mask=batch["attention_mask"],                     **ge...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...kens[0]                 decoded_preds = tokenizer.batch_decode(generated_tokens, skip_special_tokens=True)      ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ..._dataset, shuffle=True, collate_fn=data_collator, batch_size=args.per_device_train_batch_size     )     eval_d...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `big_patent`

Occurrences: 1

Context: ...ews_multi": ("review_body", "review_title"),     "big_patent": ("description", "abstract"),     "cnn_dailymail...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...  get_scheduler, ) from transformers.utils import check_min_version, is_offline_mode from transformers.utils.versions...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `checkpoint`

Occurrences: 6

Context: ...     help="If the training should continue from a checkpoint folder.",     )     parser.add_argument(         ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ...or args.resume_from_checkpoint != "":             checkpoint_path = args.resume_from_checkpoint             path = ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `checkpointing_steps`

Occurrences: 10

Context: ...     ),     )     parser.add_argument(         "--checkpointing_steps",         type=str,         default=None,        ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `cnn_dailymail`

Occurrences: 1

Context: ...  "big_patent": ("description", "abstract"),     "cnn_dailymail": ("article", "highlights"),     "orange_sum": ("...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `collate_fn`

Occurrences: 2

Context: ... DataLoader(         train_dataset, shuffle=True, collate_fn=data_collator, batch_size=args.per_device_train_b...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `column_names`

Occurrences: 10

Context: ...asets.     # First we tokenize all the texts.     column_names = raw_datasets["train"].column_names      # Get t...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `comet_ml`

Occurrences: 1

Context: ... are `"tensorboard"`,'             ' `"wandb"`, `"comet_ml"` and `"clearml"`. Use `"all"` (default) to repor...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `commit_message`

Occurrences: 2

Context: ...           api.upload_folder(                     commit_message=f"Training in progress epoch {epoch}",           ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `completed_steps`

Occurrences: 10

Context: ...isable=not accelerator.is_local_main_process)     completed_steps = 0     starting_epoch = 0     # Potentially load...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `config_name`

Occurrences: 3

Context: ...=False,     )     parser.add_argument(         "--config_name",         type=str,         default=None,        ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `constant_with_warmup`

Occurrences: 1

Context: ...cosine_with_restarts", "polynomial", "constant", "constant_with_warmup"],     )     parser.add_argument(         "--num_...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `cosine_with_restarts`

Occurrences: 1

Context: ...e to use.",         choices=["linear", "cosine", "cosine_with_restarts", "polynomial", "constant", "constant_with_warmup...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `create_repo`

Occurrences: 1

Context: ...          api = HfApi()             repo_id = api.create_repo(repo_name, exist_ok=True, token=args.hub_token).r...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `data_collator`

Occurrences: 3

Context: ...8     else:         pad_to_multiple_of = None     data_collator = DataCollatorForSeq2Seq(         tokenizer,     ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `data_files`

Occurrences: 5

Context: ...rgs.trust_remote_code         )     else:         data_files = {}         if args.train_file is not None:     ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `dataset_columns`

Occurrences: 5

Context: ...     # Get the column names for input/target.     dataset_columns = summarization_name_mapping.get(args.dataset_nam...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `dataset_config_name`

Occurrences: 2

Context: ...ary).",     )     parser.add_argument(         "--dataset_config_name",         type=str,         default=None,        ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `dataset_name`

Occurrences: 5

Context: ...zation task")     parser.add_argument(         "--dataset_name",         type=str,         default=None,        ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `datasets`

Occurrences: 17

Context: ...ormers.git", #     "accelerate >= 0.12.0", #     "datasets >= 1.8.0", #     "sentencepiece != 0.1.92", #    ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `decoded_labels`

Occurrences: 4

Context: ...tokens, skip_special_tokens=True)                 decoded_labels = tokenizer.batch_decode(labels, skip_special_tok...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `decoded_preds`

Occurrences: 4

Context: ...ated_tokens = generated_tokens[0]                 decoded_preds = tokenizer.batch_decode(generated_tokens, skip_s...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `decoder_start_token_id`

Occurrences: 2

Context: ...en_embeddings(len(tokenizer))     if model.config.decoder_start_token_id is None:         raise ValueError("Make sure that...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `embedding_size`

Occurrences: 2

Context: ...t a smaller embedding size, remove this test.     embedding_size = model.get_input_embeddings().weight.shape[0]   ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `eval_dataloader`

Occurrences: 4

Context: ...h_size=args.per_device_train_batch_size     )     eval_dataloader = DataLoader(eval_dataset, collate_fn=data_collat...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `eval_dataset`

Occurrences: 2

Context: ...arget_length = args.val_max_target_length         eval_dataset = raw_datasets["validation"].map(             pre...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `evaluate`

Occurrences: 6

Context: ...ltk", #     "py7zr", #     "torch >= 1.3", #     "evaluate", # ] # ///  """ Fine-tuning a 🤗 Transformers mod...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ...             repo_id = api.create_repo(repo_name, exist_ok=True, token=args.hub_token).repo_id              ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `experiment_config`

Occurrences: 4

Context: ... main process.     if args.with_tracking:         experiment_config = vars(args)         # TensorBoard cannot log Enu...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `extract_text`

Occurrences: 1

Context: ...pn_summary": ("article", "summary"),     "psc": ("extract_text", "summary_text"),     "samsum": ("dialogue", "su...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `filelock`

Occurrences: 1

Context: ...t set_seed from datasets import load_dataset from filelock import FileLock from huggingface_hub import HfApi...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `files`

Occurrences: 4

Context: ... TRANSFORMERS_OFFLINE first to download nltk data files"         )     with FileLock(".lock") as lock:   ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `folder_path`

Occurrences: 2

Context: ...g in progress epoch {epoch}",                     folder_path=args.output_dir,                     repo_id=repo...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...m scratch")         model = AutoModelForSeq2SeqLM.from_config(config, trust_remote_code=args.trust_remote_code)...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...kenizer     #     # In distributed training, the .from_pretrained methods guarantee that only one local process can...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...             args.model_name_or_path,             from_tf=bool(".ckpt" in args.model_name_or_path),        ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `gather_for_metrics`

Occurrences: 1

Context: ...           generated_tokens, labels = accelerator.gather_for_metrics((generated_tokens, labels))                 gener...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `gen_kwargs`

Occurrences: 2

Context: ...             break          model.eval()          gen_kwargs = {             "max_length": args.val_max_target...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `generated_tokens`

Occurrences: 11

Context: ...            with torch.no_grad():                 generated_tokens = accelerator.unwrap_model(model).generate(      ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ize, remove this test.     embedding_size = model.get_input_embeddings().weight.shape[0]     if len(tokenizer) > embeddi...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `get_logger`

Occurrences: 2

Context: ...import Accelerator from accelerate.logging import get_logger from accelerate.utils import set_seed from datase...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `get_scheduler`

Occurrences: 2

Context: ...   DataCollatorForSeq2Seq,     SchedulerType,     get_scheduler, ) from transformers.utils import check_min_versi...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 10

Context: ...ochs.",     )     parser.add_argument(         "--gradient_accumulation_steps",         type=int,         default=1,         he...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `here`

Occurrences: 3

Context: ...'re using tracking, we also need to initialize it here and it will by default pick up all supported trac...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `hub_model_id`

Occurrences: 2

Context: ...to the Hub.")     parser.add_argument(         "--hub_model_id", type=str, help="The name of the repository to k...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `hub_token`

Occurrences: 4

Context: ...l `output_dir`."     )     parser.add_argument("--hub_token", type=str, help="The token to use to push to the...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `huggingface.co`

Occurrences: 3

Context: ...Path to pretrained model or model identifier from huggingface.co/models.",         required=False,     )     parse...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...t load_dataset from filelock import FileLock from huggingface_hub import HfApi from torch.utils.data import DataLoa...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `ignore_pad_token_for_loss`

Occurrences: 4

Context: ... data."     )     parser.add_argument(         "--ignore_pad_token_for_loss",         type=bool,         default=True,       ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `init_trackers`

Occurrences: 1

Context: ...ig["lr_scheduler_type"].value         accelerator.init_trackers("summarization_no_trainer", experiment_config)   ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...gs.ignore_pad_token_for_loss:             labels["input_ids"] = [                 [(l if l != tokenizer.pad_t...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `is_dir`

Occurrences: 1

Context: ...s = [f.name for f in os.scandir(os.getcwd()) if f.is_dir()]             dirs.sort(key=os.path.getctime)   ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `is_local_main_process`

Occurrences: 2

Context: ...tate, main_process_only=False)     if accelerator.is_local_main_process:         datasets.utils.logging.set_verbosity_war...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `is_main_process`

Occurrences: 7

Context: ...Handle the repository creation     if accelerator.is_main_process:         if args.push_to_hub:             # Retri...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `is_offline_mode`

Occurrences: 2

Context: ...from transformers.utils import check_min_version, is_offline_mode from transformers.utils.versions import require_v...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `json`

Occurrences: 9

Context: ...his are left as comments.  import argparse import json import logging import math import os import rando...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `label_pad_token_id`

Occurrences: 3

Context: ... the training set: {train_dataset[index]}.")      label_pad_token_id = -100 if args.ignore_pad_token_for_loss else tok...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...not.     no_decay = ["bias", "LayerNorm.weight", "layer_norm.weight"]     optimizer_grouped_parameters = [    ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `learning_rate`

Occurrences: 2

Context: ...ader.",     )     parser.add_argument(         "--learning_rate",         type=float,         default=5e-5,      ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...lerate.utils import set_seed from datasets import load_dataset from filelock import FileLock from huggingface_hu...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `load_from_cache_file`

Occurrences: 2

Context: ...         remove_columns=column_names,             load_from_cache_file=not args.overwrite_cache,             desc="Runni...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `load_state`

Occurrences: 1

Context: ...eckpoint: {checkpoint_path}")         accelerator.load_state(checkpoint_path)         # Extract `epoch_{i}` or...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `loading_datasets`

Occurrences: 1

Context: ...tc) at     # https://huggingface.co/docs/datasets/loading_datasets.      # Load pretrained model and tokenizer     #...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `log_with`

Occurrences: 1

Context: ...gs.with_tracking:         accelerator_log_kwargs["log_with"] = args.report_to         accelerator_log_kwargs...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `logging`

Occurrences: 9

Context: ... as comments.  import argparse import json import logging import math import os import random from pathlib ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `lr_scheduler`

Occurrences: 4

Context: ...poch         overrode_max_train_steps = True      lr_scheduler = get_scheduler(         name=args.lr_scheduler_t...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `lr_scheduler_type`

Occurrences: 4

Context: ...pass.",     )     parser.add_argument(         "--lr_scheduler_type",         type=SchedulerType,         default="li...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `main_process_first`

Occurrences: 1

Context: ...        return model_inputs      with accelerator.main_process_first():         train_dataset = raw_datasets["train"]....

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `main_process_only`

Occurrences: 1

Context: ...ng.INFO,     )     logger.info(accelerator.state, main_process_only=False)     if accelerator.is_local_main_process: ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `math`

Occurrences: 5

Context: ...import argparse import json import logging import math import os import random from pathlib import Path ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `max_length`

Occurrences: 7

Context: ...gth`.This argument is also used to override the ``max_length`` "             "param of ``model.generate``, whi...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `max_source_length`

Occurrences: 2

Context: ... not.",     )     parser.add_argument(         "--max_source_length",         type=int,         default=1024,        ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `max_target_length`

Occurrences: 9

Context: ...n sets"     )     parser.add_argument(         "--max_target_length",         type=int,         default=128,         ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `max_train_steps`

Occurrences: 10

Context: ...to perform.")     parser.add_argument(         "--max_train_steps",         type=int,         default=None,        ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `mixed_precision`

Occurrences: 2

Context: ...ss else tokenizer.pad_token_id     if accelerator.mixed_precision == "fp8":         pad_to_multiple_of = 16     eli...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...inputs = [prefix + inp for inp in inputs]         model_inputs = tokenizer(inputs, max_length=args.max_source_le...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...Pretrained config name or path if not the same as model_name",     )     parser.add_argument(         "--token...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `model_name_or_path`

Occurrences: 9

Context: ...used.",     )     parser.add_argument(         "--model_name_or_path",         type=str,         help="Path to pretrai...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `model_type`

Occurrences: 4

Context: ...rticular problem to have better documentation of `model_type` MODEL_CONFIG_CLASSES = list(MODEL_MAPPING.keys()...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `named_parameters`

Occurrences: 2

Context: ...     {             "params": [p for n, p in model.named_parameters() if not any(nd in n for nd in no_decay)],       ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `news_body`

Occurrences: 1

Context: ...   "thaisum": ("body", "summary"),     "xglue": ("news_body", "news_title"),     "xsum": ("document", "summar...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `news_title`

Occurrences: 1

Context: ... ("body", "summary"),     "xglue": ("news_body", "news_title"),     "xsum": ("document", "summary"),     "wiki...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `nltk`

Occurrences: 7

Context: ...2", #     "protobuf", #     "rouge-score", #     "nltk", #     "py7zr", #     "torch >= 1.3", #     "eva...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `no_decay`

Occurrences: 3

Context: ...ups, one with weight decay and the other not.     no_decay = ["bias", "LayerNorm.weight", "layer_norm.weight...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...numerate(eval_dataloader):             with torch.no_grad():                 generated_tokens = accelerator...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `num_beams`

Occurrences: 3

Context: ...     ),     )     parser.add_argument(         "--num_beams",         type=int,         default=None,        ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `num_proc`

Occurrences: 2

Context: ...s_function,             batched=True,             num_proc=args.preprocessing_num_workers,             remov...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `num_processes`

Occurrences: 3

Context: ..._warmup_steps=args.num_warmup_steps * accelerator.num_processes,         num_training_steps=args.max_train_steps ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `num_train_epochs`

Occurrences: 8

Context: ...Weight decay to use.")     parser.add_argument("--num_train_epochs", type=int, default=3, help="Total number of trai...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `num_training_steps`

Occurrences: 1

Context: ...warmup_steps * accelerator.num_processes,         num_training_steps=args.max_train_steps         if overrode_max_trai...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `num_update_steps_per_epoch`

Occurrences: 6

Context: ...g steps.     overrode_max_train_steps = False     num_update_steps_per_epoch = math.ceil(len(train_dataloader) / args.gradient...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `num_warmup_steps`

Occurrences: 3

Context: ...rmup"],     )     parser.add_argument(         "--num_warmup_steps", type=int, default=0, help="Number of steps for ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...mport datasets import evaluate import nltk import numpy as np import torch from accelerate import Acceler...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `optimizer_grouped_parameters`

Occurrences: 2

Context: ...as", "LayerNorm.weight", "layer_norm.weight"]     optimizer_grouped_parameters = [         {             "params": [p for n, p i...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `orange_sum`

Occurrences: 1

Context: ... "cnn_dailymail": ("article", "highlights"),     "orange_sum": ("text", "summary"),     "pn_summary": ("articl...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `output_dir`

Occurrences: 29

Context: ...e lr scheduler."     )     parser.add_argument("--output_dir", type=str, default=None, help="Where to store th...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `overrode_max_train_steps`

Occurrences: 4

Context: ...and math around the number of training steps.     overrode_max_train_steps = False     num_update_steps_per_epoch = math.cei...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `overwrite_cache`

Occurrences: 3

Context: ...sing.",     )     parser.add_argument(         "--overwrite_cache", action="store_true", help="Overwrite the cached...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `pad_across_processes`

Occurrences: 2

Context: ...)                  generated_tokens = accelerator.pad_across_processes(                     generated_tokens, dim=1, pad...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `pad_index`

Occurrences: 2

Context: ...ses(                     generated_tokens, dim=1, pad_index=tokenizer.pad_token_id                 )         ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `pad_to_max_length`

Occurrences: 3

Context: ...     ),     )     parser.add_argument(         "--pad_to_max_length",         action="store_true",         help="If p...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 5

Context: ... if accelerator.mixed_precision == "fp8":         pad_to_multiple_of = 16     elif accelerator.mixed_precision != "no"...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...  # If we are padding here, replace all tokenizer.pad_token_id in the labels by -100 when we want to ignore     ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `parse_args`

Occurrences: 3

Context: ...wiki_summary": ("article", "highlights"), }   def parse_args():     parser = argparse.ArgumentParser(descripti...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ... logging import math import os import random from pathlib import Path  import datasets import evaluate impo...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 2

Context: ...ader.",     )     parser.add_argument(         "--per_device_eval_batch_size",         type=int,         default=8,         he...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 4

Context: ...ary).",     )     parser.add_argument(         "--per_device_train_batch_size",         type=int,         default=8,         he...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `pn_summary`

Occurrences: 1

Context: ...ts"),     "orange_sum": ("text", "summary"),     "pn_summary": ("article", "summary"),     "psc": ("extract_te...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `postprocess_text`

Occurrences: 2

Context: ...to_multiple_of=pad_to_multiple_of,     )      def postprocess_text(preds, labels):         preds = [pred.strip() for...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `preprocess_function`

Occurrences: 3

Context: ...th" if args.pad_to_max_length else False      def preprocess_function(examples):         inputs = examples[text_column]...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `preprocessing_num_workers`

Occurrences: 3

Context: ...els).",     )     parser.add_argument(         "--preprocessing_num_workers",         type=int,         default=None,        ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `progress_bar`

Occurrences: 4

Context: ...y show the progress bar once on each machine.     progress_bar = tqdm(range(args.max_train_steps), disable=not a...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `project_dir`

Occurrences: 1

Context: ... = args.report_to         accelerator_log_kwargs["project_dir"] = args.output_dir      accelerator = Accelerato...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...ces=MODEL_TYPES,     )     parser.add_argument("--push_to_hub", action="store_true", help="Whether or not to pu...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `random`

Occurrences: 3

Context: ... json import logging import math import os import random from pathlib import Path  import datasets import ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `raw_datasets`

Occurrences: 5

Context: ...ading and loading a dataset from the hub.         raw_datasets = load_dataset(             args.dataset_name, ar...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `remove_columns`

Occurrences: 2

Context: ..._proc=args.preprocessing_num_workers,             remove_columns=column_names,             load_from_cache_file=no...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `repo_id`

Occurrences: 7

Context: ...ute().name             # Create repo and retrieve repo_id             api = HfApi()             repo_id = a...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `repo_name`

Occurrences: 5

Context: ...args.push_to_hub:             # Retrieve of infer repo_name             repo_name = args.hub_model_id        ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...             repo_id=repo_id,                     repo_type="model",                     token=args.hub_token...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `report_to`

Occurrences: 2

Context: ...ging.",     )     parser.add_argument(         "--report_to",         type=str,         default="all",       ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...line_mode from transformers.utils.versions import require_version   # Will error if the minimal version of Transfor...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...if len(tokenizer) > embedding_size:         model.resize_token_embeddings(len(tokenizer))     if model.config.decoder_start...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 7

Context: ...poch.",     )     parser.add_argument(         "--resume_from_checkpoint",         type=str,         default=None,        ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `resume_step`

Occurrences: 7

Context: ...difference.replace("epoch_", "")) + 1             resume_step = None             completed_steps = starting_epo...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `review_body`

Occurrences: 1

Context: ...on_name_mapping = {     "amazon_reviews_multi": ("review_body", "review_title"),     "big_patent": ("descriptio...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `review_title`

Occurrences: 1

Context: ... = {     "amazon_reviews_multi": ("review_body", "review_title"),     "big_patent": ("description", "abstract"),...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `save_function`

Occurrences: 2

Context: ...dir, is_main_process=accelerator.is_main_process, save_function=accelerator.save             )             if acc...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...r.unwrap_model(model)             unwrapped_model.save_pretrained(                 args.output_dir, is_main_process...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `save_state`

Occurrences: 2

Context: ..._dir, output_dir)                     accelerator.save_state(output_dir)              if completed_steps >= ar...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `scratch`

Occurrences: 5

Context: ...         help="Model type to use if training from scratch.",         choices=MODEL_TYPES,     )     parser....

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `sent_tokenize`

Occurrences: 2

Context: ...ter each sentence         preds = ["\n".join(nltk.sent_tokenize(pred)) for pred in preds]         labels = ["\n"....

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...ng import get_logger from accelerate.utils import set_seed from datasets import load_dataset from filelock i...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `set_verbosity_error`

Occurrences: 2

Context: ...y_info()     else:         datasets.utils.logging.set_verbosity_error()         transformers.utils.logging.set_verbosit...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...sity_warning()         transformers.utils.logging.set_verbosity_info()     else:         datasets.utils.logging.set_ve...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `set_verbosity_warning`

Occurrences: 1

Context: ...ocal_main_process:         datasets.utils.logging.set_verbosity_warning()         transformers.utils.logging.set_verbosit...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `skip_first_batches`

Occurrences: 1

Context: ...point             active_dataloader = accelerator.skip_first_batches(train_dataloader, resume_step)         else:     ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ..._preds = tokenizer.batch_decode(generated_tokens, skip_special_tokens=True)                 decoded_labels = tokenizer....

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `source_prefix`

Occurrences: 5

Context: ...     ),     )     parser.add_argument(         "--source_prefix",         type=str,         default=None,        ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `starting_epoch`

Occurrences: 7

Context: ...s_local_main_process)     completed_steps = 0     starting_epoch = 0     # Potentially load in the weights and sta...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `store_true`

Occurrences: 6

Context: ...dd_argument(         "--overwrite_cache", action="store_true", help="Overwrite the cached training and evaluat...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `summarization_name_mapping`

Occurrences: 2

Context: ...lock:         nltk.download("punkt", quiet=True)  summarization_name_mapping = {     "amazon_reviews_multi": ("review_body", "...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `summarization_no_trainer`

Occurrences: 1

Context: ...r_type"].value         accelerator.init_trackers("summarization_no_trainer", experiment_config)      # Metric     metric = e...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `summary_column`

Occurrences: 9

Context: ...ion).",     )     parser.add_argument(         "--summary_column",         type=str,         default=None,        ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `summary_text`

Occurrences: 1

Context: ...rticle", "summary"),     "psc": ("extract_text", "summary_text"),     "samsum": ("dialogue", "summary"),     "th...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `sync_gradients`

Occurrences: 2

Context: ...step behind the scenes             if accelerator.sync_gradients:                 progress_bar.update(1)          ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `text_column`

Occurrences: 9

Context: ..._name",     )     parser.add_argument(         "--text_column",         type=str,         default=None,        ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `text_target`

Occurrences: 2

Context: ...ation=True)          # Tokenize targets with the `text_target` keyword argument         labels = tokenizer(text...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `tokenizer_name`

Occurrences: 4

Context: ..._name",     )     parser.add_argument(         "--tokenizer_name",         type=str,         default=None,        ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `torch`

Occurrences: 5

Context: ...rouge-score", #     "nltk", #     "py7zr", #     "torch >= 1.3", #     "evaluate", # ] # ///  """ Fine-tu...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...t FileLock from huggingface_hub import HfApi from torch.utils.data import DataLoader from tqdm.auto import tqdm  imp...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `total_batch_size`

Occurrences: 2

Context: ...metric = evaluate.load("rouge")      # Train!     total_batch_size = args.per_device_train_batch_size * accelerator....

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `total_loss`

Occurrences: 3

Context: ...rain()         if args.with_tracking:             total_loss = 0         if args.resume_from_checkpoint and ep...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `tqdm`

Occurrences: 3

Context: ...fApi from torch.utils.data import DataLoader from tqdm.auto import tqdm  import transformers from transf...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `tqdm.auto`

Occurrences: 1

Context: ...fApi from torch.utils.data import DataLoader from tqdm.auto import tqdm  import transformers from transformer...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `train_dataloader`

Occurrences: 10

Context: ...bel in labels]          return preds, labels      train_dataloader = DataLoader(         train_dataset, shuffle=True...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `train_dataset`

Occurrences: 5

Context: ...   with accelerator.main_process_first():         train_dataset = raw_datasets["train"].map(             preproce...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `train_file`

Occurrences: 8

Context: ...ary).",     )     parser.add_argument(         "--train_file", type=str, default=None, help="A csv or a json f...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `train_loss`

Occurrences: 1

Context: ...       if args.with_tracking:             result["train_loss"] = total_loss.item() / len(train_dataloader)    ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `training_difference`

Occurrences: 4

Context: ...      # Extract `epoch_{i}` or `step_{i}`         training_difference = os.path.splitext(path)[0]          if "epoch" i...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `transformers`

Occurrences: 9

Context: ... License.  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `transformers.utils`

Occurrences: 4

Context: ...Seq,     SchedulerType,     get_scheduler, ) from transformers.utils import check_min_version, is_offline_mode from tr...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ...ls import check_min_version, is_offline_mode from transformers.utils.versions import require_version   # Will error if the mini...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `trust_remote_code`

Occurrences: 15

Context: ... Model Hub.")     parser.add_argument(         "--trust_remote_code",         action="store_true",         help=(    ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `unwrap_model`

Occurrences: 3

Context: ...):                 generated_tokens = accelerator.unwrap_model(model).generate(                     batch["input...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `unwrapped_model`

Occurrences: 4

Context: ...      accelerator.wait_for_everyone()             unwrapped_model = accelerator.unwrap_model(model)             unw...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `upload_folder`

Occurrences: 2

Context: ...e_pretrained(args.output_dir)                 api.upload_folder(                     commit_message=f"Training in...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `use_fast`

Occurrences: 2

Context: ...from_pretrained(             args.tokenizer_name, use_fast=not args.use_slow_tokenizer, trust_remote_code=ar...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `use_slow_tokenizer`

Occurrences: 3

Context: ...ion).",     )     parser.add_argument(         "--use_slow_tokenizer",         action="store_true",         help="If p...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `use_stemmer`

Occurrences: 1

Context: ...                )         result = metric.compute(use_stemmer=True)         result = {k: round(v * 100, 4) for ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `val_max_target_length`

Occurrences: 5

Context: ...     ),     )     parser.add_argument(         "--val_max_target_length",         type=int,         default=None,        ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `validation_file`

Occurrences: 8

Context: ... data."     )     parser.add_argument(         "--validation_file", type=str, default=None, help="A csv or a json f...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `wait_for_everyone`

Occurrences: 3

Context: ...s(args.output_dir, exist_ok=True)     accelerator.wait_for_everyone()      # Get the datasets: you can either provide...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `weight_decay`

Occurrences: 4

Context: ...eriod) to use.",     )     parser.add_argument("--weight_decay", type=float, default=0.0, help="Weight decay to ...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `wiki_summary`

Occurrences: 1

Context: ...itle"),     "xsum": ("document", "summary"),     "wiki_summary": ("article", "highlights"), }   def parse_args()...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `with_tracking`

Occurrences: 7

Context: ...lder.",     )     parser.add_argument(         "--with_tracking",         action="store_true",         help="Whet...

[View in documentation](run_summarization_no_trainer.py_docs.md)

### `zero_grad`

Occurrences: 1

Context: ...    lr_scheduler.step()                 optimizer.zero_grad()              # Checks if the accelerator has pe...

[View in documentation](run_summarization_no_trainer.py_docs.md)

