# Keywords: run_wav2vec2_pretraining_no_trainer.py

**File**: `examples/pytorch/speech-pretraining/run_wav2vec2_pretraining_no_trainer.py`
**Keywords extracted**: 192

---

## Keyword Index

### `Accelerator`

Occurrences: 2

Context: ...port datasets import torch from accelerate import Accelerator from accelerate.logging import get_logger from da...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ...name__)   def parse_args():     parser = argparse.ArgumentParser(description="Finetune a transformers model on a t...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `ClientTimeout`

Occurrences: 1

Context: ...age_options={"client_kwargs": {"timeout": aiohttp.ClientTimeout(total=60 * 60)}},         )         datasets_spli...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `DataLoader`

Occurrences: 3

Context: ...ort HfApi from torch.utils.data.dataloader import DataLoader from tqdm.auto import tqdm  import transformers f...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `DatasetDict`

Occurrences: 2

Context: ...te.logging import get_logger from datasets import DatasetDict, concatenate_datasets, load_dataset from huggingf...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ...atasets, load_dataset from huggingface_hub import HfApi from torch.utils.data.dataloader import DataLoade...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...class from pathlib import Path from typing import Optional, Union  import aiohttp import datasets import tor...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `PaddingStrategy`

Occurrences: 1

Context: ... or :class:`~transformers.tokenization_utils_base.PaddingStrategy`, `optional`, defaults to :obj:`True`):          ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `Path`

Occurrences: 5

Context: ... dataclasses import dataclass from pathlib import Path from typing import Optional, Union  import aiohtt...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `PreTraining`

Occurrences: 1

Context: ...= "layer":         raise ValueError(             "PreTraining is only supported for ``config.do_stable_layer_no...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...# are accumulated for multiple backward passes in PyTorch             loss = outputs.loss / args.gradient_a...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `SchedulerType`

Occurrences: 2

Context: ...mport transformers from transformers import (     SchedulerType,     Wav2Vec2Config,     Wav2Vec2FeatureExtractor...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...    if num_validation_samples == 0:         raise ValueError(             "`args.validation_split_percentage` ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...    mask_time_length: Optional[int] = 10      def __call__(self, features: list[dict[str, Union[list[int], t...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `_compute_mask_indices`

Occurrences: 2

Context: ...sformers.models.wav2vec2.modeling_wav2vec2 import _compute_mask_indices, _sample_negative_indices   logger = get_logger(_...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `accelerate`

Occurrences: 3

Context: ... #     "torch >= 1.5", #     "torchaudio", #     "accelerate >= 0.12.0", #     "librosa", # ] # ///  """Pre-Tr...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `accelerate.logging`

Occurrences: 1

Context: ...ort torch from accelerate import Accelerator from accelerate.logging import get_logger from datasets import DatasetDic...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `adam_epsilon`

Occurrences: 2

Context: ...mizer",     )     parser.add_argument(         "--adam_epsilon",         type=float,         default=1e-8,      ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `add_argument`

Occurrences: 42

Context: ... model on a text classification task")     parser.add_argument(         "--dataset_name",         type=str,     ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `aiohttp`

Occurrences: 2

Context: ...t Path from typing import Optional, Union  import aiohttp import datasets import torch from accelerate impo...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `apply_spec_augment`

Occurrences: 1

Context: ... for "newer" stable layer norm architecture     # apply_spec_augment has to be True, mask_feature_prob has to be 0.0  ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...Wav2Vec2 model on unlabeled audio data"""  import argparse import math import os from dataclasses import dat...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ...s computed on padded inputs         if batch.get("attention_mask") is not None:             # compute real output ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `audio_column_name`

Occurrences: 3

Context: ...gging",     )     parser.add_argument(         "--audio_column_name",         type=str,         default="audio",     ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...    device = batch["input_values"].device         batch_size = batch["input_values"].shape[0]          mask_in...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `cache_dir`

Occurrences: 3

Context: ...e use",     )     parser.add_argument(         "--cache_dir",         type=str,         default=None,        ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `cache_file_names`

Occurrences: 4

Context: ...n batch      # load via mapped files via path     cache_file_names = None     if args.train_cache_file_name is not N...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...ect sampling rate     raw_datasets = raw_datasets.cast_column(         args.audio_column_name, datasets.feature...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `class`

Occurrences: 4

Context: ...dir, exist_ok=True)      return args   @dataclass class DataCollatorForWav2Vec2Pretraining:     """     D...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `client_kwargs`

Occurrences: 1

Context: ....trust_remote_code,             storage_options={"client_kwargs": {"timeout": aiohttp.ClientTimeout(total=60 * 60...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `codevector_perplexity`

Occurrences: 1

Context: ...num_processes,                     "ppl": outputs.codevector_perplexity,                     "lr": torch.tensor(optimizer...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `collate_fn`

Occurrences: 2

Context: ..._datasets["train"],         shuffle=True,         collate_fn=data_collator,         batch_size=args.per_device...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `column_names`

Occurrences: 1

Context: ...             remove_columns=raw_datasets["train"].column_names,             cache_file_names=cache_file_names,  ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `commit_message`

Occurrences: 2

Context: ...       api.upload_folder(                         commit_message=f"Training in progress epoch {epoch}",           ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `completed_steps`

Occurrences: 5

Context: ...optimization steps = {args.max_train_steps}")     completed_steps = 0     starting_epoch = 0      # Only show the p...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `concatenate_datasets`

Occurrences: 2

Context: ...port get_logger from datasets import DatasetDict, concatenate_datasets, load_dataset from huggingface_hub import HfApi f...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `config_name`

Occurrences: 1

Context: ...d=True,     )     parser.add_argument(         "--config_name",         type=str,         default=None,        ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `constant_with_warmup`

Occurrences: 1

Context: ...cosine_with_restarts", "polynomial", "constant", "constant_with_warmup"],     )     parser.add_argument(         "--num_...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `constrast_loss`

Occurrences: 1

Context: ...ulation_steps) / num_losses,                     "constrast_loss": outputs.contrastive_loss / num_losses,         ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `contrastive_loss`

Occurrences: 5

Context: ...            loss.detach()                 outputs.contrastive_loss.detach()                 outputs.diversity_loss.d...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `cosine_with_restarts`

Occurrences: 1

Context: ...e to use.",         choices=["linear", "cosine", "cosine_with_restarts", "polynomial", "constant", "constant_with_warmup...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `create_repo`

Occurrences: 1

Context: ...          api = HfApi()             repo_id = api.create_repo(repo_name, exist_ok=True, token=args.hub_token).r...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `data_collator`

Occurrences: 3

Context: ...me_length is None else args.mask_time_length      data_collator = DataCollatorForWav2Vec2Pretraining(         mod...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...rse import math import os from dataclasses import dataclass from pathlib import Path from typing import Optio...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ta"""  import argparse import math import os from dataclasses import dataclass from pathlib import Path from ty...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `dataset_config_name`

Occurrences: 2

Context: ...et_split_names``     datasets_splits = []     for dataset_config_name, train_split_name in zip(args.dataset_config_name...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `dataset_config_names`

Occurrences: 3

Context: ...ary).",     )     parser.add_argument(         "--dataset_config_names",         nargs="+",         type=str,         re...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `dataset_name`

Occurrences: 2

Context: ...cation task")     parser.add_argument(         "--dataset_name",         type=str,         default=None,        ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `dataset_split`

Occurrences: 2

Context: ...aset_split_names):         # load dataset         dataset_split = load_dataset(             args.dataset_name,   ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `dataset_split_names`

Occurrences: 3

Context: ...ary).",     )     parser.add_argument(         "--dataset_split_names",         nargs="+",         type=str,         re...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `datasets`

Occurrences: 13

Context: .../github.com/huggingface/transformers.git", #     "datasets[audio] >= 1.12.0", #     "torch >= 1.5", #     "t...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `datasets_splits`

Occurrences: 5

Context: ...nfig_names`` and ``args.dataset_split_names``     datasets_splits = []     for dataset_config_name, train_split_nam...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `div_loss`

Occurrences: 1

Context: ...ntrastive_loss / num_losses,                     "div_loss": outputs.diversity_loss / num_losses,           ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `diversity_loss`

Occurrences: 5

Context: ...contrastive_loss.detach()                 outputs.diversity_loss.detach()                  if accelerator.state.nu...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `do_normalize`

Occurrences: 2

Context: ...raining is supported     if not feature_extractor.do_normalize:         raise ValueError(             "Training ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...ot provided.             * :obj:`False` or :obj:`'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `do_stable_layer_norm`

Occurrences: 2

Context: ...mask_feature_prob has to be 0.0     if not config.do_stable_layer_norm or config.feat_extract_norm != "layer":         r...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `eval_dataloader`

Occurrences: 4

Context: ..._size=args.per_device_train_batch_size,     )     eval_dataloader = DataLoader(         vectorized_datasets["valida...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `exist_ok`

Occurrences: 3

Context: ...is not None:         os.makedirs(args.output_dir, exist_ok=True)      return args   @dataclass class DataCol...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `feat_extract_norm`

Occurrences: 2

Context: ...     if not config.do_stable_layer_norm or config.feat_extract_norm != "layer":         raise ValueError(            ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `feature_extractor`

Occurrences: 13

Context: ...t_lengths`` function for correct padding.         feature_extractor (:class:`~transformers.Wav2Vec2FeatureExtractor`)...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `features_shape`

Occurrences: 3

Context: ...h, batch["attention_mask"]             )          features_shape = (batch_size, mask_indices_seq_length)          ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `folder_path`

Occurrences: 2

Context: ... progress epoch {epoch}",                         folder_path=args.output_dir,                         repo_id=...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `from`

Occurrences: 19

Context: ...io data"""  import argparse import math import os from dataclasses import dataclass from pathlib import ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...     feature_extractor = Wav2Vec2FeatureExtractor.from_pretrained(args.model_name_or_path)      # make sure that da...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `gather_for_metrics`

Occurrences: 6

Context: ...ses > 1:                 num_losses = accelerator.gather_for_metrics(num_losses).sum()                 gradient_multip...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `get_grad_norm`

Occurrences: 3

Context: ...rad.device)             p.grad.data.mul_(c)   def get_grad_norm(params, scale=1):     """Compute grad norm given ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `get_logger`

Occurrences: 2

Context: ...import Accelerator from accelerate.logging import get_logger from datasets import DatasetDict, concatenate_dat...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `get_scheduler`

Occurrences: 2

Context: ...FeatureExtractor,     Wav2Vec2ForPreTraining,     get_scheduler,     is_wandb_available,     set_seed, ) from tra...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `grad_norm`

Occurrences: 4

Context: ...ator.state.num_processes > 1:                     grad_norm = get_grad_norm(model.module.parameters(), scale)...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 9

Context: ...ochs.",     )     parser.add_argument(         "--gradient_accumulation_steps",         type=int,         default=1,         he...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...pass.",     )     parser.add_argument(         "--gradient_checkpointing",         action="store_true",         help="If T...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 1

Context: ...    if args.gradient_checkpointing:         model.gradient_checkpointing_enable()      # 4. Define data collator, optimizer and s...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `gradient_multiplier`

Occurrences: 2

Context: ...her_for_metrics(num_losses).sum()                 gradient_multiplier = accelerator.state.num_processes / num_losses   ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `gumbel_temperature`

Occurrences: 4

Context: ...      # update gumbel temperature                 gumbel_temperature = max(                     args.max_gumbel_temper...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `gumbel_temperature_decay`

Occurrences: 2

Context: ...tmax.",     )     parser.add_argument(         "--gumbel_temperature_decay", type=float, default=0.999995, help="Decay of gu...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `hub_model_id`

Occurrences: 2

Context: ...to the Hub.")     parser.add_argument(         "--hub_model_id", type=str, help="The name of the repository to k...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `hub_token`

Occurrences: 4

Context: ...l `output_dir`."     )     parser.add_argument("--hub_token", type=str, help="The token to use to push to the...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `huggingface.co`

Occurrences: 3

Context: ...nt to store the pretrained models downloaded from huggingface.co",     )     parser.add_argument(         "--valid...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...asetDict, concatenate_datasets, load_dataset from huggingface_hub import HfApi from torch.utils.data.dataloader imp...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `input_columns`

Occurrences: 1

Context: ...c=args.preprocessing_num_workers,                 input_columns=["input_length"],             )          vectoriz...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `input_length`

Occurrences: 3

Context: ..._values"] = inputs.input_values[0]         batch["input_length"] = len(inputs.input_values[0])          return b...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `input_values`

Occurrences: 7

Context: ... `optional`):             Maximum length of the ``input_values`` of the returned list and optionally padding len...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `is_local_main_process`

Occurrences: 5

Context: ...tate, main_process_only=False)     if accelerator.is_local_main_process:         datasets.utils.logging.set_verbosity_war...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `is_main_process`

Occurrences: 7

Context: ...Handle the repository creation     if accelerator.is_main_process:         if args.push_to_hub and not args.preproc...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...      if p.grad is not None:             if torch.is_tensor(c):                 c = c.to(p.grad.device)      ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `is_wandb_available`

Occurrences: 4

Context: ...   Wav2Vec2ForPreTraining,     get_scheduler,     is_wandb_available,     set_seed, ) from transformers.models.wav2vec...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `learning_rate`

Occurrences: 2

Context: ...ader.",     )     parser.add_argument(         "--learning_rate",         type=float,         default=5e-5,      ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...atasets import DatasetDict, concatenate_datasets, load_dataset from huggingface_hub import HfApi from torch.util...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `log_str`

Occurrences: 6

Context: ...sor(grad_norm),                 }                 log_str = ""                 for k, v in train_logs.items...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `logging_steps`

Occurrences: 2

Context: ...aset.",     )     parser.add_argument(         "--logging_steps",         type=int,         default=500,         ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `lr_scheduler`

Occurrences: 2

Context: ...um_train_epochs * num_update_steps_per_epoch      lr_scheduler = get_scheduler(         name=args.lr_scheduler_t...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `lr_scheduler_type`

Occurrences: 2

Context: ...pass.",     )     parser.add_argument(         "--lr_scheduler_type",         type=SchedulerType,         default="li...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `main_process_first`

Occurrences: 1

Context: ...udio files into numpy arrays     with accelerator.main_process_first():         vectorized_datasets = raw_datasets.map...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `main_process_only`

Occurrences: 1

Context: ... Accelerator()     logger.info(accelerator.state, main_process_only=False)     if accelerator.is_local_main_process: ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `mask_feature_prob`

Occurrences: 1

Context: ...itecture     # apply_spec_augment has to be True, mask_feature_prob has to be 0.0     if not config.do_stable_layer_n...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `mask_indices_seq_length`

Occurrences: 5

Context: ...ch_size = batch["input_values"].shape[0]          mask_indices_seq_length = self.model._get_feat_extract_output_lengths(bat...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `mask_time_indices`

Occurrences: 8

Context: ...         # sample randomly masked indices         mask_time_indices = _compute_mask_indices(             features_sha...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `mask_time_length`

Occurrences: 10

Context: ...     ),     )     parser.add_argument(         "--mask_time_length",         type=int,         default=None,        ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `mask_time_prob`

Occurrences: 10

Context: ... Model Hub.")     parser.add_argument(         "--mask_time_prob",         type=float,         default=None,      ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `math`

Occurrences: 4

Context: ...n unlabeled audio data"""  import argparse import math import os from dataclasses import dataclass from ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `max_duration_in_seconds`

Occurrences: 3

Context: ...ining."     )     parser.add_argument(         "--max_duration_in_seconds",         type=float,         default=5.0,       ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `max_gumbel_temperature`

Occurrences: 2

Context: ...e training.")     parser.add_argument(         "--max_gumbel_temperature",         type=float,         default=2.0,       ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `max_length`

Occurrences: 6

Context: ...      sequence if provided).             * :obj:`'max_length'`: Pad to a maximum length specified with the arg...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `max_train_steps`

Occurrences: 9

Context: ...to perform.")     parser.add_argument(         "--max_train_steps",         type=int,         default=None,        ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `min_duration_in_seconds`

Occurrences: 3

Context: ...conds",     )     parser.add_argument(         "--min_duration_in_seconds",         type=float,         default=3.0,       ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `min_gumbel_temperature`

Occurrences: 2

Context: ...tmax.",     )     parser.add_argument(         "--min_gumbel_temperature",         type=float,         default=0.5,       ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `min_length`

Occurrences: 3

Context: ...in_seconds * feature_extractor.sampling_rate)     min_length = int(args.min_duration_in_seconds * feature_extr...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `model`

Occurrences: 41

Context: ...librosa", # ] # ///  """Pre-Training a 🤗 Wav2Vec2 model on unlabeled audio data"""  import argparse impor...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `model_name`

Occurrences: 1

Context: ...Pretrained config name or path if not the same as model_name",     )     parser.add_argument(         "--train...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `model_name_or_path`

Occurrences: 3

Context: ...udio'",     )     parser.add_argument(         "--model_name_or_path",         type=str,         help="Path to pretrai...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `multiply_grads`

Occurrences: 3

Context: ....long, device=device)          return batch   def multiply_grads(params, c):     """Multiplies grads by a constant...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...numerate(eval_dataloader):             with torch.no_grad():                 batch.pop("sub_attention_mask"...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `num_losses`

Occurrences: 10

Context: ...:             # compute num of losses             num_losses = batch["mask_time_indices"].sum()             su...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `num_negatives`

Occurrences: 1

Context: ...    features_shape,             self.model.config.num_negatives,             mask_time_indices=mask_time_indices,...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `num_proc`

Occurrences: 2

Context: ...ets.map(             prepare_dataset,             num_proc=args.preprocessing_num_workers,             remov...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `num_processes`

Occurrences: 7

Context: ... = args.per_device_train_batch_size * accelerator.num_processes * args.gradient_accumulation_steps      logger.in...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `num_rows`

Occurrences: 2

Context: ...   num_validation_samples = raw_datasets["train"].num_rows * args.validation_split_percentage // 100      if...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `num_train_epochs`

Occurrences: 8

Context: ...Weight decay to use.")     parser.add_argument("--num_train_epochs", type=int, default=3, help="Total number of trai...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `num_training_steps`

Occurrences: 1

Context: ...  num_warmup_steps=args.num_warmup_steps,         num_training_steps=args.max_train_steps,     )      # Afterwards we ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `num_update_steps_per_epoch`

Occurrences: 3

Context: ...and math around the number of training steps.     num_update_steps_per_epoch = math.ceil(len(train_dataloader) / args.gradient...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `num_validation_samples`

Occurrences: 4

Context: ...g dataset for the validation_split_percentage     num_validation_samples = raw_datasets["train"].num_rows * args.validatio...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `num_validation_split_percentage`

Occurrences: 1

Context: ...} training samples. Increase "             "`args.num_validation_split_percentage`. "         )      raw_datasets["validation"] = r...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `num_warmup_steps`

Occurrences: 3

Context: ...rmup"],     )     parser.add_argument(         "--num_warmup_steps", type=int, default=0, help="Number of steps for ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `ones_like`

Occurrences: 1

Context: ...mask if sub_attention_mask is not None else torch.ones_like(batch["mask_time_indices"])             )        ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `optimizer_step_was_skipped`

Occurrences: 1

Context: ...r.zero_grad()                  if not accelerator.optimizer_step_was_skipped:                     lr_scheduler.step()         ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `output_dir`

Occurrences: 17

Context: ...e lr scheduler."     )     parser.add_argument("--output_dir", type=str, default=None, help="Where to store th...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `overwrite_cache`

Occurrences: 1

Context: ...sing.",     )     parser.add_argument(         "--overwrite_cache", action="store_true", help="Overwrite the cached...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 7

Context: ...conds",     )     parser.add_argument(         "--pad_to_multiple_of",         type=int,         default=None,        ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `param_groups`

Occurrences: 1

Context: ...                     "lr": torch.tensor(optimizer.param_groups[0]["lr"]),                     "temp": torch.tens...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `param_norm`

Occurrences: 2

Context: ...arams:         if p.grad is not None:             param_norm = (p.grad.detach().data / scale).norm(2)         ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `parse_args`

Occurrences: 3

Context: ...ive_indices   logger = get_logger(__name__)   def parse_args():     parser = argparse.ArgumentParser(descripti...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ... import os from dataclasses import dataclass from pathlib import Path from typing import Optional, Union  i...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 2

Context: ...ader.",     )     parser.add_argument(         "--per_device_eval_batch_size",         type=int,         default=8,         he...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 4

Context: ... name",     )     parser.add_argument(         "--per_device_train_batch_size",         type=int,         default=8,         he...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `percent_masked`

Occurrences: 4

Context: ...h["mask_time_indices"])             )             percent_masked = num_losses / sub_attention_mask.sum()          ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `prepare_dataset`

Occurrences: 2

Context: ...conds * feature_extractor.sampling_rate)      def prepare_dataset(batch):         sample = batch[args.audio_column_...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `preprocessing_num_workers`

Occurrences: 3

Context: ...     ),     )     parser.add_argument(         "--preprocessing_num_workers",         type=int,         default=None,        ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `preprocessing_only`

Occurrences: 5

Context: ...n sets"     )     parser.add_argument(         "--preprocessing_only",         action="store_true",         help="Only...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `progress_bar`

Occurrences: 5

Context: ...y show the progress bar once on each machine.     progress_bar = tqdm(range(args.max_train_steps), disable=not a...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `push_to_hub`

Occurrences: 7

Context: ...damW optimizer",     )     parser.add_argument("--push_to_hub", action="store_true", help="Whether or not to pu...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `raw_datasets`

Occurrences: 14

Context: ...ons and splits into a single training dataset     raw_datasets = DatasetDict()     if len(datasets_splits) > 1: ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `remove_columns`

Occurrences: 2

Context: ..._proc=args.preprocessing_num_workers,             remove_columns=raw_datasets["train"].column_names,             c...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `repo_id`

Occurrences: 7

Context: ...ute().name             # Create repo and retrieve repo_id             api = HfApi()             repo_id = a...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `repo_name`

Occurrences: 5

Context: ...eprocessing_only:             # Retrieve of infer repo_name             repo_name = args.hub_model_id        ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...         repo_id=repo_id,                         repo_type="model",                         token=args.hub_t...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ..._multiple_of=self.pad_to_multiple_of,             return_tensors="pt",         )          device = batch["input_va...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `sampled_negative_indices`

Occurrences: 3

Context: ...     )          # sample negative indices         sampled_negative_indices = _sample_negative_indices(             features_...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `sampling_rate`

Occurrences: 6

Context: ...  args.audio_column_name, datasets.features.Audio(sampling_rate=feature_extractor.sampling_rate)     )      # onl...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `save_function`

Occurrences: 2

Context: ...dir, is_main_process=accelerator.is_main_process, save_function=accelerator.save                     )           ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ..._model(model)                     unwrapped_model.save_pretrained(                         args.output_dir, is_main...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `saving_steps`

Occurrences: 3

Context: ...gging",     )     parser.add_argument(         "--saving_steps",         type=int,         default=500,         ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `set_gumbel_temperature`

Occurrences: 2

Context: ...odel, "module"):                     model.module.set_gumbel_temperature(gumbel_temperature)                 else:        ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...g,     get_scheduler,     is_wandb_available,     set_seed, ) from transformers.models.wav2vec2.modeling_wav...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `set_verbosity_error`

Occurrences: 2

Context: .../")[-1])     else:         datasets.utils.logging.set_verbosity_error()         transformers.utils.logging.set_verbosit...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...sity_warning()         transformers.utils.logging.set_verbosity_info()          # set up weights and biases if availab...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `set_verbosity_warning`

Occurrences: 1

Context: ...ocal_main_process:         datasets.utils.logging.set_verbosity_warning()         transformers.utils.logging.set_verbosit...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `starting_epoch`

Occurrences: 3

Context: ...gs.max_train_steps}")     completed_steps = 0     starting_epoch = 0      # Only show the progress bar once on eac...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `storage_options`

Occurrences: 1

Context: ...t_remote_code=args.trust_remote_code,             storage_options={"client_kwargs": {"timeout": aiohttp.ClientTimeo...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `store_true`

Occurrences: 5

Context: ...t(         "--trust_remote_code",         action="store_true",         help=(             "Whether to trust th...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `sub_attention_mask`

Occurrences: 9

Context: ...cording to convolution formula             batch["sub_attention_mask"] = self.model._get_feature_vector_attention_mask...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...(:obj:`bool`, :obj:`str` or :class:`~transformers.tokenization_utils_base.PaddingStrategy`, `optional`, defaults to :obj:`T...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `torch`

Occurrences: 16

Context: ...s.git", #     "datasets[audio] >= 1.12.0", #     "torch >= 1.5", #     "torchaudio", #     "accelerate >=...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `torch.utils.data.dataloader`

Occurrences: 1

Context: ...ad_dataset from huggingface_hub import HfApi from torch.utils.data.dataloader import DataLoader from tqdm.auto import tqdm  imp...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `total_batch_size`

Occurrences: 2

Context: .../ num_update_steps_per_epoch)      # 5. Train     total_batch_size = args.per_device_train_batch_size * accelerator....

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `total_norm`

Occurrences: 5

Context: ..."Compute grad norm given a gradient scale."""     total_norm = 0.0     for p in params:         if p.grad is n...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `tqdm`

Occurrences: 3

Context: ...orch.utils.data.dataloader import DataLoader from tqdm.auto import tqdm  import transformers from transf...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `tqdm.auto`

Occurrences: 1

Context: ...orch.utils.data.dataloader import DataLoader from tqdm.auto import tqdm  import transformers from transformer...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `train_cache_file_name`

Occurrences: 3

Context: ..._name",     )     parser.add_argument(         "--train_cache_file_name",         type=str,         default=None,        ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `train_dataloader`

Occurrences: 6

Context: ...     mask_time_length=mask_time_length,     )     train_dataloader = DataLoader(         vectorized_datasets["train"...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `train_logs`

Occurrences: 3

Context: ...or_metrics(percent_masked).sum()                  train_logs = {                     "loss": (loss * args.grad...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `train_split_name`

Occurrences: 2

Context: ...datasets_splits = []     for dataset_config_name, train_split_name in zip(args.dataset_config_names, args.dataset_sp...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `transformers`

Occurrences: 12

Context: ...sions and  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `transformers.models.wav2vec2.modeling_wav2vec2`

Occurrences: 1

Context: ...ler,     is_wandb_available,     set_seed, ) from transformers.models.wav2vec2.modeling_wav2vec2 import _compute_mask_indices, _sample_negative_in...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `trust_remote_code`

Occurrences: 3

Context: ...ary).",     )     parser.add_argument(         "--trust_remote_code",         action="store_true",         help=(    ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...es import dataclass from pathlib import Path from typing import Optional, Union  import aiohttp import dat...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `unwrap_model`

Occurrences: 2

Context: ...                    unwrapped_model = accelerator.unwrap_model(model)                     unwrapped_model.save_p...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `unwrapped_model`

Occurrences: 4

Context: ...celerator.wait_for_everyone()                     unwrapped_model = accelerator.unwrap_model(model)                ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `upload_folder`

Occurrences: 2

Context: ...elerator.is_main_process:                     api.upload_folder(                         commit_message=f"Trainin...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `val_contrastive_loss`

Occurrences: 2

Context: ..._logs = {             "val_loss": 0,             "val_contrastive_loss": 0,             "val_diversity_loss": 0,        ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `val_diversity_loss`

Occurrences: 2

Context: ...          "val_contrastive_loss": 0,             "val_diversity_loss": 0,             "val_num_losses": 0,         }  ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `val_logs`

Occurrences: 12

Context: ...        model.eval()          # init logs         val_logs = {             "val_loss": 0,             "val_c...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `val_loss`

Occurrences: 2

Context: ...    # init logs         val_logs = {             "val_loss": 0,             "val_contrastive_loss": 0,      ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `val_num_losses`

Occurrences: 3

Context: ...            "val_diversity_loss": 0,             "val_num_losses": 0,         }         for step, batch in enumera...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `validation_cache_file_name`

Occurrences: 2

Context: ... name",     )     parser.add_argument(         "--validation_cache_file_name",         type=str,         default=None,        ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `validation_split_percentage`

Occurrences: 5

Context: ...ce.co",     )     parser.add_argument(         "--validation_split_percentage",         type=int,         default=1,         he...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `vectorized_datasets`

Occurrences: 8

Context: ...   with accelerator.main_process_first():         vectorized_datasets = raw_datasets.map(             prepare_dataset, ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `wait_for_everyone`

Occurrences: 3

Context: ...s(args.output_dir, exist_ok=True)     accelerator.wait_for_everyone()      # 1. Download and create train, validation...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `wandb`

Occurrences: 4

Context: ...      if is_wandb_available():             import wandb              wandb.init(project=args.output_dir.s...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `weight_decay`

Occurrences: 1

Context: ...eriod) to use.",     )     parser.add_argument("--weight_decay", type=float, default=0.0, help="Weight decay to ...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

### `zero_grad`

Occurrences: 1

Context: ...       optimizer.step()                 optimizer.zero_grad()                  if not accelerator.optimizer_s...

[View in documentation](run_wav2vec2_pretraining_no_trainer.py_docs.md)

