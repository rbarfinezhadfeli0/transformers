# Keywords: run_fim_no_trainer.py

**File**: `examples/pytorch/language-modeling/run_fim_no_trainer.py`
**Keywords extracted**: 222

---

## Keyword Index

### `Accelerator`

Occurrences: 3

Context: ...t numpy as np import torch from accelerate import Accelerator, DistributedType from accelerate.logging import g...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ...LASSES)   def parse_args():     parser = argparse.ArgumentParser(         description="Finetune a transformers mod...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `AutoConfig`

Occurrences: 3

Context: ...port (     CONFIG_MAPPING,     MODEL_MAPPING,     AutoConfig,     AutoModelForCausalLM,     AutoTokenizer,    ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...NG,     AutoConfig,     AutoModelForCausalLM,     AutoTokenizer,     SchedulerType,     default_data_collator,   ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `DataFrame`

Occurrences: 1

Context: ...r custom dataset (from files, python dict, pandas DataFrame, etc) at     # https://huggingface.co/docs/datase...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `DataLoader`

Occurrences: 3

Context: ...ository, create_repo from torch.utils.data import DataLoader from tqdm.auto import tqdm  import transformers f...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `DataLoaders`

Occurrences: 1

Context: ...he training set: {train_dataset[index]}.")      # DataLoaders creation:     train_dataloader = DataLoader(     ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `DistributedType`

Occurrences: 2

Context: ... import torch from accelerate import Accelerator, DistributedType from accelerate.logging import get_logger from ac...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `GatheredParameters`

Occurrences: 2

Context: ...    import deepspeed          with deepspeed.zero.GatheredParameters(original_embeddings.weight, modifier_rank=0):    ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...#!/usr/bin/env python # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `MultivariateNormal`

Occurrences: 2

Context: ...   dist = torch.distributions.multivariate_normal.MultivariateNormal(                 mean,                 covariance...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `OverflowError`

Occurrences: 1

Context: ...  perplexity = math.exp(eval_loss)         except OverflowError:             perplexity = float("inf")          l...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `Path`

Occurrences: 3

Context: ...m from itertools import chain from pathlib import Path  import datasets import numpy as np import torch ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `RandomState`

Occurrences: 2

Context: ...or FIM transformations         np_rng = np.random.RandomState(seed=args.seed)     else:         # Still set a r...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `Repository`

Occurrences: 2

Context: ...s import load_dataset from huggingface_hub import Repository, create_repo from torch.utils.data import DataLoa...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `SchedulerType`

Occurrences: 2

Context: ...     AutoModelForCausalLM,     AutoTokenizer,     SchedulerType,     default_data_collator,     get_scheduler,   ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `TensorBoard`

Occurrences: 1

Context: ...         experiment_config = vars(args)         # TensorBoard cannot log Enums, need the raw value         expe...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...e and args.validation_file is None:         raise ValueError("Need either a dataset name or a training/validat...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `accelerate`

Occurrences: 4

Context: ...rs.git", #     "albumentations >= 1.4.16", #     "accelerate >= 0.12.0", #     "torch >= 1.3", #     "datasets...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `accelerate.logging`

Occurrences: 1

Context: ...celerate import Accelerator, DistributedType from accelerate.logging import get_logger from accelerate.utils import se...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...pe from accelerate.logging import get_logger from accelerate.utils import set_seed from datasets import load_dataset...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `accelerator_log_kwargs`

Occurrences: 4

Context: ...l supported trackers     # in the environment     accelerator_log_kwargs = {}      if args.with_tracking:         accelera...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `active_dataloader`

Occurrences: 3

Context: ...oader when resuming from a checkpoint             active_dataloader = accelerator.skip_first_batches(train_dataloader...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `add_argument`

Occurrences: 40

Context: ...ng fill-in-the middle objective"     )     parser.add_argument(         "--dataset_name",         type=str,     ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ...Add the new tokens to the tokenizer     tokenizer.add_tokens(special_tokens)     original_embeddings = model.g...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `all_results`

Occurrences: 1

Context: ...         with open(os.path.join(args.output_dir, "all_results.json"), "w") as f:                 json.dump({"pe...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `another`

Occurrences: 1

Context: ...by this script. "             "You can do it from another script, save it, and load it from here, using --t...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `apply_fim`

Occurrences: 2

Context: ...e supposed to call in the .map() function     def apply_fim(examples):         """         Apply FIM transfor...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `argparse`

Occurrences: 2

Context: .... Pointers for this are left as comments.  import argparse import json import logging import math import os ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...asks which would cause problems         examples["attention_mask"] = [[1] * len(mask) for mask in examples["input_...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `attention_masks`

Occurrences: 1

Context: ...   # but leaves the number of tokens unchanged in attention_masks which would cause problems         examples["atte...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `auto_lfs_prune`

Occurrences: 2

Context: ...ining in progress epoch {epoch}", blocking=False, auto_lfs_prune=True                 )          if args.checkpoin...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ... those groups of 1,000 texts. You can adjust that batch_size here but a higher value might be slower     # to ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `block_size`

Occurrences: 20

Context: ..._TYPES,     )     parser.add_argument(         "--block_size",         type=int,         default=None,        ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `chain`

Occurrences: 2

Context: ...ath import os import random from itertools import chain from pathlib import Path  import datasets import ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `check_is_tpu`

Occurrences: 1

Context: ...  pad_factor = 8      elif is_torch_xla_available(check_is_tpu=True):         pad_factor = 128      # Add the ne...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...peed_zero3_enabled from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `checkpoint`

Occurrences: 6

Context: ...     help="If the training should continue from a checkpoint folder.",     )     parser.add_argument(         ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ...or args.resume_from_checkpoint != "":             checkpoint_path = args.resume_from_checkpoint             path = ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `checkpointing_steps`

Occurrences: 10

Context: ...     ),     )     parser.add_argument(         "--checkpointing_steps",         type=str,         default=None,        ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `clone_from`

Occurrences: 1

Context: ...ly             repo = Repository(args.output_dir, clone_from=repo_id, token=args.hub_token)              with ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `collate_fn`

Occurrences: 2

Context: ... DataLoader(         train_dataset, shuffle=True, collate_fn=default_data_collator, batch_size=args.per_device...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `column_names`

Occurrences: 5

Context: ...asets.     # First we tokenize all the texts.     column_names = raw_datasets["train"].column_names     text_col...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `comet_ml`

Occurrences: 1

Context: ... are `"tensorboard"`,'             ' `"wandb"`, `"comet_ml"` and `"clearml"`. Use `"all"` (default) to repor...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `commit_message`

Occurrences: 2

Context: ...            repo.push_to_hub(                     commit_message=f"Training in progress epoch {epoch}", blocking=F...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `completed_steps`

Occurrences: 10

Context: ...isable=not accelerator.is_local_main_process)     completed_steps = 0     starting_epoch = 0      # Potentially loa...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `concatenated_examples`

Occurrences: 3

Context: ...amples):         # Concatenate all texts.         concatenated_examples = {k: list(chain(*examples[k])) for k in examples...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `config_name`

Occurrences: 3

Context: ...=False,     )     parser.add_argument(         "--config_name",         type=str,         default=None,        ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `constant_with_warmup`

Occurrences: 1

Context: ...cosine_with_restarts", "polynomial", "constant", "constant_with_warmup"],     )     parser.add_argument(         "--num_...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 4

Context: ...-specific token ids     prefix_tok_id = tokenizer.convert_tokens_to_ids(args.fim_prefix_token)     middle_tok_id = tokeni...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `cosine_with_restarts`

Occurrences: 1

Context: ...e to use.",         choices=["linear", "cosine", "cosine_with_restarts", "polynomial", "constant", "constant_with_warmup...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `covariance_matrix`

Occurrences: 2

Context: ...iateNormal(                 mean,                 covariance_matrix=1e-5 * sigma,             )             new_token...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `create_repo`

Occurrences: 2

Context: ...d_dataset from huggingface_hub import Repository, create_repo from torch.utils.data import DataLoader from tqdm...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `data_files`

Occurrences: 9

Context: ...rust_remote_code,             )     else:         data_files = {}         dataset_args = {}         if args.tr...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `dataset_args`

Occurrences: 5

Context: ...      )     else:         data_files = {}         dataset_args = {}         if args.train_file is not None:     ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `dataset_config_name`

Occurrences: 4

Context: ...ary).",     )     parser.add_argument(         "--dataset_config_name",         type=str,         default=None,        ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `dataset_name`

Occurrences: 6

Context: ...ective"     )     parser.add_argument(         "--dataset_name",         type=str,         default=None,        ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `datasets`

Occurrences: 16

Context: ...celerate >= 0.12.0", #     "torch >= 1.3", #     "datasets >= 2.14.0", #     "sentencepiece != 0.1.92", #   ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `deepspeed`

Occurrences: 4

Context: ...  if is_deepspeed_zero3_enabled():         import deepspeed          with deepspeed.zero.GatheredParameters(o...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `default_data_collator`

Occurrences: 3

Context: ...usalLM,     AutoTokenizer,     SchedulerType,     default_data_collator,     get_scheduler,     is_torch_xla_available, )...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `distributed_type`

Occurrences: 1

Context: ...o we need to restore the ties.     if accelerator.distributed_type == DistributedType.TPU:         model.tie_weights...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `end_training`

Occurrences: 1

Context: ...  accelerator.wait_for_everyone()     accelerator.end_training()   if __name__ == "__main__":     main() ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `eval_dataloader`

Occurrences: 4

Context: ...h_size=args.per_device_train_batch_size     )     eval_dataloader = DataLoader(         eval_dataset, collate_fn=de...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `eval_dataset`

Occurrences: 2

Context: ...  )      train_dataset = lm_datasets["train"]     eval_dataset = lm_datasets["validation"]      # Log a few rand...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `eval_loss`

Occurrences: 6

Context: ...sses = torch.cat(losses)         try:             eval_loss = torch.mean(losses)             perplexity = mat...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ...o_id             repo_id = create_repo(repo_name, exist_ok=True, token=args.hub_token).repo_id             #...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `experiment_config`

Occurrences: 4

Context: ... main process.     if args.with_tracking:         experiment_config = vars(args)         # TensorBoard cannot log Enu...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `files`

Occurrences: 4

Context: ...ue", help="Do not keep line breaks when using TXT files."     )     parser.add_argument("--push_to_hub", ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `fim_datasets`

Occurrences: 2

Context: ...   with accelerator.main_process_first():         fim_datasets = tokenized_datasets.map(             apply_fim, ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `fim_middle`

Occurrences: 2

Context: ...iddle_token",         type=str,         default="<fim_middle>",         help="Fill-in-Middle Middle token. Def...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `fim_middle_token`

Occurrences: 3

Context: ...ix>'.",     )     parser.add_argument(         "--fim_middle_token",         type=str,         default="<fim_middle>...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `fim_no_trainer`

Occurrences: 1

Context: ...r_type"].value         accelerator.init_trackers("fim_no_trainer", experiment_config)      # Train!     total_batc...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `fim_pad`

Occurrences: 2

Context: ...m_pad_token",         type=str,         default="<fim_pad>",         help=("Fill-in-Middle Pad token. Used ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `fim_pad_token`

Occurrences: 3

Context: ...ix>'.",     )     parser.add_argument(         "--fim_pad_token",         type=str,         default="<fim_pad>", ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `fim_prefix`

Occurrences: 2

Context: ...refix_token",         type=str,         default="<fim_prefix>",         help="Fill-in-Middle Prefix token. Def...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `fim_prefix_token`

Occurrences: 3

Context: ...     ),     )     parser.add_argument(         "--fim_prefix_token",         type=str,         default="<fim_prefix>...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `fim_rate`

Occurrences: 2

Context: ...     ),     )     parser.add_argument(         "--fim_rate",         type=float,         default=0.5,       ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `fim_spm_rate`

Occurrences: 2

Context: ...     ),     )     parser.add_argument(         "--fim_spm_rate",         type=float,         default=0.5,       ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `fim_suffix`

Occurrences: 2

Context: ...uffix_token",         type=str,         default="<fim_suffix>",         help="Fill-in-Middle Middle token. Def...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `fim_suffix_token`

Occurrences: 3

Context: ...le>'.",     )     parser.add_argument(         "--fim_suffix_token",         type=str,         default="<fim_suffix>...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `fim_transform`

Occurrences: 3

Context: ...a (either PSM or SPM or PSM+SPM)     # Don't call fim_transform directly in .map()     # Adapted from https://git...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `fim_transform_ids`

Occurrences: 3

Context: ...mation to a batch of examples         """         fim_transform_ids = [fim_transform(ids) for ids in examples["input_...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...om scratch")         model = AutoModelForCausalLM.from_config(config, trust_remote_code=args.trust_remote_code)...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...kenizer     #     # In distributed training, the .from_pretrained methods guarantee that only one local process can...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...             args.model_name_or_path,             from_tf=bool(".ckpt" in args.model_name_or_path),        ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `gather_for_metrics`

Occurrences: 1

Context: ...utputs.loss             losses.append(accelerator.gather_for_metrics(loss.repeat(args.per_device_eval_batch_size)))   ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `get_input_embeddings`

Occurrences: 4

Context: ...s(special_tokens)     original_embeddings = model.get_input_embeddings()      if is_deepspeed_zero3_enabled():         i...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `get_logger`

Occurrences: 2

Context: ...r, DistributedType from accelerate.logging import get_logger from accelerate.utils import set_seed from datase...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `get_scheduler`

Occurrences: 2

Context: ...    SchedulerType,     default_data_collator,     get_scheduler,     is_torch_xla_available, ) from transformers....

[View in documentation](run_fim_no_trainer.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 12

Context: ...ochs.",     )     parser.add_argument(         "--gradient_accumulation_steps",         type=int,         default=1,         he...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `group_texts`

Occurrences: 4

Context: ...ataset and generate chunks of block_size.     def group_texts(examples):         # Concatenate all texts.      ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `here`

Occurrences: 3

Context: ...'re using tracking, we also need to initialize it here and it will by default pick up all supported trac...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `https`

Occurrences: 8

Context: ...ript # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers.git", #    ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `hub_model_id`

Occurrences: 2

Context: ...to the Hub.")     parser.add_argument(         "--hub_model_id", type=str, help="The name of the repository to k...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `hub_token`

Occurrences: 3

Context: ...l `output_dir`."     )     parser.add_argument("--hub_token", type=str, help="The token to use to push to the...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `huggingface.co`

Occurrences: 5

Context: ...ub that can be fine-tuned by this script: https://huggingface.co/models?filter=text-generation """ # You can also ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...t set_seed from datasets import load_dataset from huggingface_hub import Repository, create_repo from torch.utils.d...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `init_trackers`

Occurrences: 1

Context: ...ig["lr_scheduler_type"].value         accelerator.init_trackers("fim_no_trainer", experiment_config)      # Train...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...ms()         }         result["labels"] = result["input_ids"].copy()         return result      # Get the FIM...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...n the device     pad_factor = 1     if torch.cuda.is_available():         pad_factor = 8      elif is_torch_xla_...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 3

Context: ...vailable, ) from transformers.integrations import is_deepspeed_zero3_enabled from transformers.utils import check_min_version ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `is_dir`

Occurrences: 1

Context: ...s = [f.name for f in os.scandir(os.getcwd()) if f.is_dir()]             dirs.sort(key=os.path.getctime)   ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `is_local_main_process`

Occurrences: 2

Context: ...tate, main_process_only=False)     if accelerator.is_local_main_process:         datasets.utils.logging.set_verbosity_war...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `is_main_process`

Occurrences: 7

Context: ...Handle the repository creation     if accelerator.is_main_process:         if args.push_to_hub:             # Retri...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `is_torch_xla_available`

Occurrences: 2

Context: ...    default_data_collator,     get_scheduler,     is_torch_xla_available, ) from transformers.integrations import is_deeps...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `itertools`

Occurrences: 1

Context: ... logging import math import os import random from itertools import chain from pathlib import Path  import dat...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `json`

Occurrences: 9

Context: ...his are left as comments.  import argparse import json import logging import math import os import rando...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `keep_linebreaks`

Occurrences: 1

Context: ...     extension = "text"             dataset_args["keep_linebreaks"] = not args.no_keep_linebreaks         raw_datas...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `layer_norm`

Occurrences: 1

Context: ...decay and the other not.     no_decay = ["bias", "layer_norm.weight"]     optimizer_grouped_parameters = [    ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `learning_rate`

Occurrences: 2

Context: ...ader.",     )     parser.add_argument(         "--learning_rate",         type=float,         default=5e-5,      ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `lm_datasets`

Occurrences: 3

Context: ...Performing FIM transformation",         )         lm_datasets = fim_datasets.map(             group_texts,     ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `load_dataset`

Occurrences: 8

Context: ...lerate.utils import set_seed from datasets import load_dataset from huggingface_hub import Repository, create_re...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `load_from_cache_file`

Occurrences: 3

Context: ...         remove_columns=column_names,             load_from_cache_file=not args.overwrite_cache,             desc="Runni...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `load_state`

Occurrences: 1

Context: ...eckpoint: {checkpoint_path}")         accelerator.load_state(checkpoint_path)         # Extract `epoch_{i}` or...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `loading_datasets`

Occurrences: 1

Context: ...tc) at     # https://huggingface.co/docs/datasets/loading_datasets.html.      # Load pretrained model and tokenizer ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `log_with`

Occurrences: 1

Context: ...gs.with_tracking:         accelerator_log_kwargs["log_with"] = args.report_to         accelerator_log_kwargs...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `logging`

Occurrences: 9

Context: ... as comments.  import argparse import json import logging import math import os import random from itertool...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `lr_scheduler`

Occurrences: 4

Context: ...poch         overrode_max_train_steps = True      lr_scheduler = get_scheduler(         name=args.lr_scheduler_t...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `lr_scheduler_type`

Occurrences: 4

Context: ...pass.",     )     parser.add_argument(         "--lr_scheduler_type",         type=SchedulerType,         default="li...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `main_process_first`

Occurrences: 2

Context: ...examples[text_column_name])      with accelerator.main_process_first():         tokenized_datasets = raw_datasets.map(...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `main_process_only`

Occurrences: 1

Context: ...ng.INFO,     )     logger.info(accelerator.state, main_process_only=False)     if accelerator.is_local_main_process: ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `math`

Occurrences: 6

Context: ...import argparse import json import logging import math import os import random from itertools import cha...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `max_len`

Occurrences: 1

Context: ...k_size) * block_size         # Split by chunks of max_len.         result = {             k: [t[i : i + blo...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...r.model_max_length         if block_size > config.max_position_embeddings:             logger.warning(                 f"Th...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `max_train_steps`

Occurrences: 9

Context: ...to perform.")     parser.add_argument(         "--max_train_steps",         type=int,         default=None,        ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `middle_tok_id`

Occurrences: 3

Context: ....convert_tokens_to_ids(args.fim_prefix_token)     middle_tok_id = tokenizer.convert_tokens_to_ids(args.fim_middle...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `model_max_length`

Occurrences: 7

Context: ...lock_size is None:         block_size = tokenizer.model_max_length         if block_size > config.max_position_embed...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...Pretrained config name or path if not the same as model_name",     )     parser.add_argument(         "--token...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `model_name_or_path`

Occurrences: 8

Context: ...split",     )     parser.add_argument(         "--model_name_or_path",         type=str,         help="Path to pretrai...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...st(MODEL_MAPPING.keys()) MODEL_TYPES = tuple(conf.model_type for conf in MODEL_CONFIG_CLASSES)   def parse_arg...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `modifier_rank`

Occurrences: 2

Context: ...ro.GatheredParameters(original_embeddings.weight, modifier_rank=0):             # Get the pre-expansion embedding...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `multivariate_normal`

Occurrences: 2

Context: ...mean)) / n             dist = torch.distributions.multivariate_normal.MultivariateNormal(                 mean,        ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `named_parameters`

Occurrences: 2

Context: ...     {             "params": [p for n, p in model.named_parameters() if not any(nd in n for nd in no_decay)],       ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `new_token_embeddings`

Occurrences: 4

Context: ...ce_matrix=1e-5 * sigma,             )             new_token_embeddings = torch.stack(                 tuple(dist.sample(...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `no_decay`

Occurrences: 3

Context: ...ups, one with weight decay and the other not.     no_decay = ["bias", "layer_norm.weight"]     optimizer_gro...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...numerate(eval_dataloader):             with torch.no_grad():                 outputs = model(**batch)      ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `no_keep_linebreaks`

Occurrences: 2

Context: ...n sets"     )     parser.add_argument(         "--no_keep_linebreaks", action="store_true", help="Do not keep line bre...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `np_rng`

Occurrences: 5

Context: ...umpy random state for FIM transformations         np_rng = np.random.RandomState(seed=args.seed)     else:...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `num_proc`

Occurrences: 3

Context: ...e_function,             batched=True,             num_proc=args.preprocessing_num_workers,             remov...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `num_processes`

Occurrences: 1

Context: ... = args.per_device_train_batch_size * accelerator.num_processes * args.gradient_accumulation_steps      logger.in...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `num_train_epochs`

Occurrences: 8

Context: ...Weight decay to use.")     parser.add_argument("--num_train_epochs", type=int, default=3, help="Total number of trai...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `num_training_steps`

Occurrences: 1

Context: ...steps * args.gradient_accumulation_steps,         num_training_steps=args.max_train_steps * args.gradient_accumulation...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `num_update_steps_per_epoch`

Occurrences: 6

Context: ...g steps.     overrode_max_train_steps = False     num_update_steps_per_epoch = math.ceil(len(train_dataloader) / args.gradient...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `num_warmup_steps`

Occurrences: 3

Context: ...rmup"],     )     parser.add_argument(         "--num_warmup_steps", type=int, default=0, help="Number of steps for ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `numpy`

Occurrences: 2

Context: ... from pathlib import Path  import datasets import numpy as np import torch from accelerate import Acceler...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `optimizer_grouped_parameters`

Occurrences: 2

Context: ...     no_decay = ["bias", "layer_norm.weight"]     optimizer_grouped_parameters = [         {             "params": [p for n, p i...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `original_embeddings`

Occurrences: 11

Context: ...izer     tokenizer.add_tokens(special_tokens)     original_embeddings = model.get_input_embeddings()      if is_deepspe...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `output_dir`

Occurrences: 28

Context: ...e lr scheduler."     )     parser.add_argument("--output_dir", type=str, default=None, help="Where to store th...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `overrode_max_train_steps`

Occurrences: 3

Context: ...and math around the number of training steps.     overrode_max_train_steps = False     num_update_steps_per_epoch = math.cei...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `overwrite_cache`

Occurrences: 4

Context: ...sing.",     )     parser.add_argument(         "--overwrite_cache", action="store_true", help="Overwrite the cached...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `pad_factor`

Occurrences: 5

Context: ...ng layer should be padded based on the device     pad_factor = 1     if torch.cuda.is_available():         pad...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 2

Context: ...    model.resize_token_embeddings(len(tokenizer), pad_to_multiple_of=pad_factor)             embeddings = model.get_in...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `pad_tok_id`

Occurrences: 3

Context: ....convert_tokens_to_ids(args.fim_suffix_token)     pad_tok_id = None      # If truncate_or_pad is on, also get ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `parse_args`

Occurrences: 3

Context: ...odel_type for conf in MODEL_CONFIG_CLASSES)   def parse_args():     parser = argparse.ArgumentParser(         ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...os import random from itertools import chain from pathlib import Path  import datasets import numpy as np i...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 3

Context: ...ader.",     )     parser.add_argument(         "--per_device_eval_batch_size",         type=int,         default=8,         he...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 4

Context: ...ary).",     )     parser.add_argument(         "--per_device_train_batch_size",         type=int,         default=8,         he...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `prefix_tok_id`

Occurrences: 3

Context: ... result      # Get the FIM-specific token ids     prefix_tok_id = tokenizer.convert_tokens_to_ids(args.fim_prefix...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `preprocessing_num_workers`

Occurrences: 4

Context: ...d>'."),     )     parser.add_argument(         "--preprocessing_num_workers",         type=int,         default=None,        ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `progress_bar`

Occurrences: 4

Context: ...y show the progress bar once on each machine.     progress_bar = tqdm(range(args.max_train_steps), disable=not a...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `project_dir`

Occurrences: 1

Context: ... = args.report_to         accelerator_log_kwargs["project_dir"] = args.output_dir      accelerator = Accelerato...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `push_to_hub`

Occurrences: 8

Context: ...sing TXT files."     )     parser.add_argument("--push_to_hub", action="store_true", help="Whether or not to pu...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `random`

Occurrences: 7

Context: ... json import logging import math import os import random from itertools import chain from pathlib import P...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `raw_datasets`

Occurrences: 10

Context: ...ading and loading a dataset from the hub.         raw_datasets = load_dataset(             args.dataset_name, ar...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `remove_columns`

Occurrences: 1

Context: ..._proc=args.preprocessing_num_workers,             remove_columns=column_names,             load_from_cache_file=no...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `repo_id`

Occurrences: 4

Context: ...ute().name             # Create repo and retrieve repo_id             repo_id = create_repo(repo_name, exis...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `repo_name`

Occurrences: 5

Context: ...args.push_to_hub:             # Retrieve of infer repo_name             repo_name = args.hub_model_id        ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `report_to`

Occurrences: 2

Context: ...ging.",     )     parser.add_argument(         "--report_to",         type=str,         default="all",       ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   # Will error if the minimal version of Transfor...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `resize_token_embeddings`

Occurrences: 2

Context: ... and resize the embedding layer             model.resize_token_embeddings(len(tokenizer), pad_to_multiple_of=pad_factor)   ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 7

Context: ...poch.",     )     parser.add_argument(         "--resume_from_checkpoint",         type=str,         default=None,        ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `resume_step`

Occurrences: 7

Context: ...difference.replace("epoch_", "")) + 1             resume_step = None             completed_steps = starting_epo...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `save_function`

Occurrences: 2

Context: ...dir, is_main_process=accelerator.is_main_process, save_function=accelerator.save             )             if acc...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...r.unwrap_model(model)             unwrapped_model.save_pretrained(                 args.output_dir, is_main_process...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `save_state`

Occurrences: 2

Context: ..._dir, output_dir)                     accelerator.save_state(output_dir)             if completed_steps >= arg...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `scratch`

Occurrences: 4

Context: ...         help="Model type to use if training from scratch.",         choices=MODEL_TYPES,     )     parser....

[View in documentation](run_fim_no_trainer.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...el's embeddings with the new embeddings     model.set_input_embeddings(embeddings)      logger.info("Added special token...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...ng import get_logger from accelerate.utils import set_seed from datasets import load_dataset from huggingfac...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `set_verbosity_error`

Occurrences: 2

Context: ...y_info()     else:         datasets.utils.logging.set_verbosity_error()         transformers.utils.logging.set_verbosit...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...sity_warning()         transformers.utils.logging.set_verbosity_info()     else:         datasets.utils.logging.set_ve...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `set_verbosity_warning`

Occurrences: 1

Context: ...ocal_main_process:         datasets.utils.logging.set_verbosity_warning()         transformers.utils.logging.set_verbosit...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `skip_first_batches`

Occurrences: 1

Context: ...point             active_dataloader = accelerator.skip_first_batches(train_dataloader, resume_step)         else:     ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `special_tokens`

Occurrences: 7

Context: ...tokenizer and resize model's vocab embeddings     special_tokens = [args.fim_prefix_token, args.fim_middle_token, ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `starting_epoch`

Occurrences: 7

Context: ...s_local_main_process)     completed_steps = 0     starting_epoch = 0      # Potentially load in the weights and st...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `store_true`

Occurrences: 6

Context: ...(         "--use_slow_tokenizer",         action="store_true",         help="If passed, will use a slow tokeni...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `suffix_tok_id`

Occurrences: 3

Context: ....convert_tokens_to_ids(args.fim_middle_token)     suffix_tok_id = tokenizer.convert_tokens_to_ids(args.fim_suffix...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `sync_gradients`

Occurrences: 2

Context: ...step behind the scenes             if accelerator.sync_gradients:                 progress_bar.update(1)          ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `text_column_name`

Occurrences: 2

Context: ...mn_names = raw_datasets["train"].column_names     text_column_name = "text" if "text" in column_names else column_na...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `tie_weights`

Occurrences: 1

Context: ...ibuted_type == DistributedType.TPU:         model.tie_weights()      # We need to recalculate our total trainin...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `tokenize_function`

Occurrences: 2

Context: ...xt" in column_names else column_names[0]      def tokenize_function(examples):         return tokenizer(examples[text...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `tokenized_datasets`

Occurrences: 2

Context: ...   with accelerator.main_process_first():         tokenized_datasets = raw_datasets.map(             tokenize_function...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `tokenizer_name`

Occurrences: 4

Context: ..._name",     )     parser.add_argument(         "--tokenizer_name",         type=str,         default=None,        ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `torch`

Occurrences: 12

Context: ... >= 1.4.16", #     "accelerate >= 0.12.0", #     "torch >= 1.3", #     "datasets >= 2.14.0", #     "sente...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...ggingface_hub import Repository, create_repo from torch.utils.data import DataLoader from tqdm.auto import tqdm  imp...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `total_batch_size`

Occurrences: 2

Context: ...no_trainer", experiment_config)      # Train!     total_batch_size = args.per_device_train_batch_size * accelerator....

[View in documentation](run_fim_no_trainer.py_docs.md)

### `total_length`

Occurrences: 7

Context: ...t(chain(*examples[k])) for k in examples}         total_length = len(concatenated_examples[list(examples.keys())...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `total_loss`

Occurrences: 3

Context: ...rain()         if args.with_tracking:             total_loss = 0         if args.resume_from_checkpoint and ep...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `tqdm`

Occurrences: 3

Context: ...repo from torch.utils.data import DataLoader from tqdm.auto import tqdm  import transformers from transf...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `tqdm.auto`

Occurrences: 1

Context: ...repo from torch.utils.data import DataLoader from tqdm.auto import tqdm  import transformers from transformer...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `train_dataloader`

Occurrences: 10

Context: ...taset[index]}.")      # DataLoaders creation:     train_dataloader = DataLoader(         train_dataset, shuffle=True...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `train_dataset`

Occurrences: 5

Context: ... texts in chunks of {block_size}",         )      train_dataset = lm_datasets["train"]     eval_dataset = lm_data...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `train_file`

Occurrences: 8

Context: ...ary).",     )     parser.add_argument(         "--train_file", type=str, default=None, help="A csv, txt or a j...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `train_loss`

Occurrences: 1

Context: ...     "eval_loss": eval_loss,                     "train_loss": total_loss.item() / len(train_dataloader),     ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `training_difference`

Occurrences: 4

Context: ...      # Extract `epoch_{i}` or `step_{i}`         training_difference = os.path.splitext(path)[0]          if "epoch" i...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `transformed_example`

Occurrences: 4

Context: ...refix-Middle (SPM) transformation                 transformed_example = [prefix_tok_id, suffix_tok_id] + suffix + [midd...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `transformers`

Occurrences: 10

Context: ... License.  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `transformers.integrations`

Occurrences: 1

Context: ...get_scheduler,     is_torch_xla_available, ) from transformers.integrations import is_deepspeed_zero3_enabled from transforme...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `transformers.utils`

Occurrences: 4

Context: ...tegrations import is_deepspeed_zero3_enabled from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_fim_no_trainer.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   # Will error if the mini...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `truncate_or_pad`

Occurrences: 6

Context: ...     ),     )     parser.add_argument(         "--truncate_or_pad",         type=bool,         default=True,       ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `trust_remote_code`

Occurrences: 19

Context: ... Model Hub.")     parser.add_argument(         "--trust_remote_code",         action="store_true",         help=(    ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `unwrap_model`

Occurrences: 2

Context: ...ryone()             unwrapped_model = accelerator.unwrap_model(model)             unwrapped_model.save_pretraine...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `unwrapped_model`

Occurrences: 4

Context: ...      accelerator.wait_for_everyone()             unwrapped_model = accelerator.unwrap_model(model)             unw...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `use_fast`

Occurrences: 2

Context: ...from_pretrained(             args.tokenizer_name, use_fast=not args.use_slow_tokenizer, trust_remote_code=ar...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `use_slow_tokenizer`

Occurrences: 3

Context: ..._name",     )     parser.add_argument(         "--use_slow_tokenizer",         action="store_true",         help="If p...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `validation_file`

Occurrences: 7

Context: ... data."     )     parser.add_argument(         "--validation_file", type=str, default=None, help="A csv, txt or a j...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `validation_split_percentage`

Occurrences: 6

Context: ... data."     )     parser.add_argument(         "--validation_split_percentage",         default=5,         help="The percentage...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `wait_for_everyone`

Occurrences: 4

Context: ...s(args.output_dir, exist_ok=True)     accelerator.wait_for_everyone()      # Get the datasets: you can either provide...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `weight_decay`

Occurrences: 4

Context: ...eriod) to use.",     )     parser.add_argument("--weight_decay", type=float, default=0.0, help="Weight decay to ...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `with_tracking`

Occurrences: 7

Context: ...lder.",     )     parser.add_argument(         "--with_tracking",         action="store_true",         help="Whet...

[View in documentation](run_fim_no_trainer.py_docs.md)

### `zero_grad`

Occurrences: 1

Context: ...    lr_scheduler.step()                 optimizer.zero_grad()              # Checks if the accelerator has pe...

[View in documentation](run_fim_no_trainer.py_docs.md)

