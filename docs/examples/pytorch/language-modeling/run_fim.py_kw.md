# Keywords: run_fim.py

**File**: `examples/pytorch/language-modeling/run_fim.py`
**Keywords extracted**: 190

---

## Keyword Index

### `AutoConfig`

Occurrences: 3

Context: ...FIG_MAPPING,     MODEL_FOR_CAUSAL_LM_MAPPING,     AutoConfig,     AutoModelForCausalLM,     AutoTokenizer,    ...

[View in documentation](run_fim.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...NG,     AutoConfig,     AutoModelForCausalLM,     AutoTokenizer,     HfArgumentParser,     Trainer,     TrainingA...

[View in documentation](run_fim.py_docs.md)

### `CaptureLogger`

Occurrences: 2

Context: ...o3_enabled from transformers.testing_utils import CaptureLogger from transformers.utils import check_min_version ...

[View in documentation](run_fim.py_docs.md)

### `DataCollatorWithPadding`

Occurrences: 1

Context: ...okenizer,         # Data collator will default to DataCollatorWithPadding, so we change it.         data_collator=default_d...

[View in documentation](run_fim.py_docs.md)

### `DataFrame`

Occurrences: 1

Context: ...r custom dataset (from files, python dict, pandas DataFrame, etc) at     # https://huggingface.co/docs/datase...

[View in documentation](run_fim.py_docs.md)

### `DataTrainingArguments`

Occurrences: 2

Context: ...el_name_or_path"             )   @dataclass class DataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](run_fim.py_docs.md)

### `GatheredParameters`

Occurrences: 2

Context: ...    import deepspeed          with deepspeed.zero.GatheredParameters(original_embeddings.weight, modifier_rank=0):    ...

[View in documentation](run_fim.py_docs.md)

### `HfArgumentParser`

Occurrences: 2

Context: ...     AutoModelForCausalLM,     AutoTokenizer,     HfArgumentParser,     Trainer,     TrainingArguments,     default_...

[View in documentation](run_fim.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_fim.py_docs.md)

### `ModelArguments`

Occurrences: 2

Context: ... conf in MODEL_CONFIG_CLASSES)   @dataclass class ModelArguments:     """     Arguments pertaining to which model/...

[View in documentation](run_fim.py_docs.md)

### `MultivariateNormal`

Occurrences: 2

Context: ...   dist = torch.distributions.multivariate_normal.MultivariateNormal(                 mean,                 covariance...

[View in documentation](run_fim.py_docs.md)

### `Optional`

Occurrences: 27

Context: ...ld from itertools import chain from typing import Optional  import datasets import evaluate import numpy as ...

[View in documentation](run_fim.py_docs.md)

### `OverflowError`

Occurrences: 1

Context: ...y = math.exp(metrics["eval_loss"])         except OverflowError:             perplexity = float("inf")         me...

[View in documentation](run_fim.py_docs.md)

### `RandomState`

Occurrences: 1

Context: ...te for FIM transformations     np_rng = np.random.RandomState(seed=training_args.seed)      # Get the datasets:...

[View in documentation](run_fim.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )      if training_args.should_...

[View in documentation](run_fim.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...Tokenizer,     HfArgumentParser,     Trainer,     TrainingArguments,     default_data_collator,     is_torch_xla_avai...

[View in documentation](run_fim.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...odel_name_or_path is not None):             raise ValueError(                 "--config_overrides can't be use...

[View in documentation](run_fim.py_docs.md)

### `__post_init__`

Occurrences: 2

Context: ...tention implementation to use. ")}     )      def __post_init__(self):         if self.config_overrides is not No...

[View in documentation](run_fim.py_docs.md)

### `_mp_fn`

Occurrences: 1

Context: ...        trainer.create_model_card(**kwargs)   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   i...

[View in documentation](run_fim.py_docs.md)

### `add_tokens`

Occurrences: 1

Context: ...Add the new tokens to the tokenizer     tokenizer.add_tokens(special_tokens)     original_embeddings = model.g...

[View in documentation](run_fim.py_docs.md)

### `another`

Occurrences: 1

Context: ...by this script. "             "You can do it from another script, save it, and load it from here, using --t...

[View in documentation](run_fim.py_docs.md)

### `apply_fim`

Occurrences: 3

Context: ...e supposed to call in the .map() function     def apply_fim(examples):         """         Apply FIM transfor...

[View in documentation](run_fim.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...asks which would cause problems         examples["attention_mask"] = [[1] * len(mask) for mask in examples["input_...

[View in documentation](run_fim.py_docs.md)

### `attention_masks`

Occurrences: 1

Context: ...   # but leaves the number of tokens unchanged in attention_masks which would cause problems         examples["atte...

[View in documentation](run_fim.py_docs.md)

### `attn_implementation`

Occurrences: 5

Context: ...iple of 128.",             )         },     )     attn_implementation: Optional[str] = field(         default="sdpa", m...

[View in documentation](run_fim.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ... those groups of 1,000 texts. You can adjust that batch_size here but a higher value might be slower     # to ...

[View in documentation](run_fim.py_docs.md)

### `block_size`

Occurrences: 21

Context: ..., metadata={"help": "Enable streaming mode"})     block_size: Optional[int] = field(         default=None,    ...

[View in documentation](run_fim.py_docs.md)

### `cache_dir`

Occurrences: 19

Context: ...or path if not the same as model_name"}     )     cache_dir: Optional[str] = field(         default=None,    ...

[View in documentation](run_fim.py_docs.md)

### `chain`

Occurrences: 2

Context: ...ses import dataclass, field from itertools import chain from typing import Optional  import datasets impo...

[View in documentation](run_fim.py_docs.md)

### `check_is_tpu`

Occurrences: 3

Context: ...  pad_factor = 8      elif is_torch_xla_available(check_is_tpu=True):         pad_factor = 128      # Add the ne...

[View in documentation](run_fim.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...port CaptureLogger from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_fim.py_docs.md)

### `class`

Occurrences: 2

Context: ...pe for conf in MODEL_CONFIG_CLASSES)   @dataclass class ModelArguments:     """     Arguments pertaining ...

[View in documentation](run_fim.py_docs.md)

### `cls_index`

Occurrences: 1

Context: ...d_pdrop=0.2,scale_attn_weights=false,summary_type=cls_index"             )         },     )     config_name: ...

[View in documentation](run_fim.py_docs.md)

### `column_names`

Occurrences: 6

Context: ...the texts.     if training_args.do_train:         column_names = list(raw_datasets["train"].features)     else: ...

[View in documentation](run_fim.py_docs.md)

### `compute_metrics`

Occurrences: 3

Context: ...  metric = evaluate.load("accuracy")          def compute_metrics(eval_preds):             preds, labels = eval_pre...

[View in documentation](run_fim.py_docs.md)

### `concatenated_examples`

Occurrences: 3

Context: ...amples):         # Concatenate all texts.         concatenated_examples = {k: list(chain(*examples[k])) for k in examples...

[View in documentation](run_fim.py_docs.md)

### `config_kwargs`

Occurrences: 3

Context: ...n concurrently     # download model & vocab.      config_kwargs = {         "cache_dir": model_args.cache_dir,   ...

[View in documentation](run_fim.py_docs.md)

### `config_name`

Occurrences: 5

Context: ...ype=cls_index"             )         },     )     config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_fim.py_docs.md)

### `config_overrides`

Occurrences: 6

Context: ... the list: " + ", ".join(MODEL_TYPES)},     )     config_overrides: Optional[str] = field(         default=None,    ...

[View in documentation](run_fim.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 4

Context: ...-specific token ids     prefix_tok_id = tokenizer.convert_tokens_to_ids(data_args.fim_prefix_token)     middle_tok_id = t...

[View in documentation](run_fim.py_docs.md)

### `covariance_matrix`

Occurrences: 2

Context: ...iateNormal(                 mean,                 covariance_matrix=1e-5 * sigma,             )             new_token...

[View in documentation](run_fim.py_docs.md)

### `create_model_card`

Occurrences: 1

Context: ...r.push_to_hub(**kwargs)     else:         trainer.create_model_card(**kwargs)   def _mp_fn(index):     # For xla_spaw...

[View in documentation](run_fim.py_docs.md)

### `data_args`

Occurrences: 64

Context: ...arse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_file(json_file...

[View in documentation](run_fim.py_docs.md)

### `data_collator`

Occurrences: 1

Context: ...DataCollatorWithPadding, so we change it.         data_collator=default_data_collator,         compute_metrics=co...

[View in documentation](run_fim.py_docs.md)

### `data_files`

Occurrences: 9

Context: ...rust_remote_code,             )     else:         data_files = {}         dataset_args = {}         if data_ar...

[View in documentation](run_fim.py_docs.md)

### `data_ptr`

Occurrences: 1

Context: ...plementation,         )         n_params = sum({p.data_ptr(): p.numel() for p in model.parameters()}.values(...

[View in documentation](run_fim.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...math import os import sys from dataclasses import dataclass, field from itertools import chain from typing im...

[View in documentation](run_fim.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ort logging import math import os import sys from dataclasses import dataclass, field from itertools import cha...

[View in documentation](run_fim.py_docs.md)

### `dataset_args`

Occurrences: 6

Context: ...      )     else:         data_files = {}         dataset_args = {}         if data_args.train_file is not None:...

[View in documentation](run_fim.py_docs.md)

### `dataset_config_name`

Occurrences: 7

Context: ...et to use (via the datasets library)."}     )     dataset_config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_fim.py_docs.md)

### `dataset_name`

Occurrences: 10

Context: ...put our model for training and eval.     """      dataset_name: Optional[str] = field(         default=None, met...

[View in documentation](run_fim.py_docs.md)

### `dataset_tags`

Occurrences: 1

Context: ...ta_args.dataset_name is not None:         kwargs["dataset_tags"] = data_args.dataset_name         if data_args.d...

[View in documentation](run_fim.py_docs.md)

### `datasets`

Occurrences: 17

Context: ...celerate >= 0.12.0", #     "torch >= 1.3", #     "datasets >= 2.14.0", #     "sentencepiece != 0.1.92", #   ...

[View in documentation](run_fim.py_docs.md)

### `deepspeed`

Occurrences: 4

Context: ...  if is_deepspeed_zero3_enabled():         import deepspeed          with deepspeed.zero.GatheredParameters(o...

[View in documentation](run_fim.py_docs.md)

### `default_data_collator`

Occurrences: 2

Context: ...ntParser,     Trainer,     TrainingArguments,     default_data_collator,     is_torch_xla_available,     set_seed, ) from...

[View in documentation](run_fim.py_docs.md)

### `do_eval`

Occurrences: 6

Context: ...t(range(max_train_samples))      if training_args.do_eval:         if "validation" not in tokenized_dataset...

[View in documentation](run_fim.py_docs.md)

### `do_train`

Occurrences: 5

Context: ...t we tokenize all the texts.     if training_args.do_train:         column_names = list(raw_datasets["train"...

[View in documentation](run_fim.py_docs.md)

### `enable_default_handler`

Occurrences: 1

Context: ...rbosity(log_level)     transformers.utils.logging.enable_default_handler()     transformers.utils.logging.enable_explicit_...

[View in documentation](run_fim.py_docs.md)

### `enable_explicit_format`

Occurrences: 1

Context: ..._default_handler()     transformers.utils.logging.enable_explicit_format()      # Log on each process the small summary:  ...

[View in documentation](run_fim.py_docs.md)

### `eval_dataset`

Occurrences: 8

Context: ...--do_eval requires a validation dataset")         eval_dataset = lm_datasets["validation"]         if data_args....

[View in documentation](run_fim.py_docs.md)

### `eval_loss`

Occurrences: 1

Context: ...  try:             perplexity = math.exp(metrics["eval_loss"])         except OverflowError:             perp...

[View in documentation](run_fim.py_docs.md)

### `eval_preds`

Occurrences: 2

Context: ...ate.load("accuracy")          def compute_metrics(eval_preds):             preds, labels = eval_preds         ...

[View in documentation](run_fim.py_docs.md)

### `eval_samples`

Occurrences: 1

Context: ... not None else len(eval_dataset)         metrics["eval_samples"] = min(max_eval_samples, len(eval_dataset))     ...

[View in documentation](run_fim.py_docs.md)

### `evaluate`

Occurrences: 5

Context: ...entencepiece != 0.1.92", #     "protobuf", #     "evaluate", #     "scikit-learn", # ] # ///  """ Fine-tunin...

[View in documentation](run_fim.py_docs.md)

### `files`

Occurrences: 5

Context: ...en to use as HTTP bearer authorization for remote files. If not specified, will use the token "          ...

[View in documentation](run_fim.py_docs.md)

### `fim_datasets`

Occurrences: 4

Context: ...:         if not data_args.streaming:             fim_datasets = tokenized_datasets.map(                 apply_f...

[View in documentation](run_fim.py_docs.md)

### `fim_middle`

Occurrences: 2

Context: ...e_token: Optional[str] = field(         default="<fim_middle>",         metadata={"help": ("Fill-in-Middle Mid...

[View in documentation](run_fim.py_docs.md)

### `fim_middle_token`

Occurrences: 3

Context: ... token. Defaults to '<fim_prefix>'.")},     )     fim_middle_token: Optional[str] = field(         default="<fim_mid...

[View in documentation](run_fim.py_docs.md)

### `fim_pad`

Occurrences: 2

Context: ...d_token: Optional[str] = field(         default="<fim_pad>",         metadata={             "help": (      ...

[View in documentation](run_fim.py_docs.md)

### `fim_prefix`

Occurrences: 2

Context: ...x_token: Optional[str] = field(         default="<fim_prefix>",         metadata={"help": ("Fill-in-Middle Pre...

[View in documentation](run_fim.py_docs.md)

### `fim_prefix_token`

Occurrences: 3

Context: ...the examples."             )         },     )     fim_prefix_token: Optional[str] = field(         default="<fim_pre...

[View in documentation](run_fim.py_docs.md)

### `fim_rate`

Occurrences: 2

Context: ...cial tokens)."             )         },     )     fim_rate: Optional[float] = field(         default=0.5,   ...

[View in documentation](run_fim.py_docs.md)

### `fim_spm_rate`

Occurrences: 2

Context: ...example will."             )         },     )     fim_spm_rate: Optional[float] = field(         default=0.5,   ...

[View in documentation](run_fim.py_docs.md)

### `fim_suffix`

Occurrences: 2

Context: ...x_token: Optional[str] = field(         default="<fim_suffix>",         metadata={"help": ("Fill-in-Middle Suf...

[View in documentation](run_fim.py_docs.md)

### `fim_suffix_token`

Occurrences: 3

Context: ... token. Defaults to '<fim_middle>'.")},     )     fim_suffix_token: Optional[str] = field(         default="<fim_suf...

[View in documentation](run_fim.py_docs.md)

### `fim_transform`

Occurrences: 3

Context: ...a (either PSM or SPM or PSM+SPM)     # Don't call fim_transform directly in .map()     # Adapted from https://git...

[View in documentation](run_fim.py_docs.md)

### `fim_transform_ids`

Occurrences: 3

Context: ...mation to a batch of examples         """         fim_transform_ids = [fim_transform(ids) for ids in examples["input_...

[View in documentation](run_fim.py_docs.md)

### `finetuned_from`

Occurrences: 1

Context: ...ner.save_metrics("eval", metrics)      kwargs = {"finetuned_from": model_args.model_name_or_path, "tasks": "text-g...

[View in documentation](run_fim.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...)      else:         model = AutoModelForCausalLM.from_config(             config,             trust_remote_cod...

[View in documentation](run_fim.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...izer     #     # Distributed training:     # The .from_pretrained methods guarantee that only one local process can...

[View in documentation](run_fim.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...       model_args.model_name_or_path,             from_tf=bool(".ckpt" in model_args.model_name_or_path),  ...

[View in documentation](run_fim.py_docs.md)

### `get_input_embeddings`

Occurrences: 4

Context: ...s(special_tokens)     original_embeddings = model.get_input_embeddings()      if is_deepspeed_zero3_enabled():         i...

[View in documentation](run_fim.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ction     tok_logger = transformers.utils.logging.get_logger("transformers.tokenization_utils_base")      def ...

[View in documentation](run_fim.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...t_verbosity_info()      log_level = training_args.get_process_log_level()     logger.setLevel(log_level)     datasets.uti...

[View in documentation](run_fim.py_docs.md)

### `group_texts`

Occurrences: 5

Context: ...ataset and generate chunks of block_size.     def group_texts(examples):         # Concatenate all texts.      ...

[View in documentation](run_fim.py_docs.md)

### `here`

Occurrences: 3

Context: ...log_level is passive, so we set log level at info here to have that default.         transformers.utils....

[View in documentation](run_fim.py_docs.md)

### `https`

Occurrences: 8

Context: ...ript # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers.git", #    ...

[View in documentation](run_fim.py_docs.md)

### `huggingface.co`

Occurrences: 5

Context: ...ub that can be fine-tuned by this script: https://huggingface.co/models?filter=text-generation """ # You should ad...

[View in documentation](run_fim.py_docs.md)

### `input_ids`

Occurrences: 5

Context: ...ms()         }         result["labels"] = result["input_ids"].copy()         return result      # Get the FIM...

[View in documentation](run_fim.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...n the device     pad_factor = 1     if torch.cuda.is_available():         pad_factor = 8      elif is_torch_xla_...

[View in documentation](run_fim.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 3

Context: ...set_seed, ) from transformers.integrations import is_deepspeed_zero3_enabled from transformers.testing_utils import CaptureLog...

[View in documentation](run_fim.py_docs.md)

### `is_torch_xla_available`

Occurrences: 4

Context: ...TrainingArguments,     default_data_collator,     is_torch_xla_available,     set_seed, ) from transformers.integrations i...

[View in documentation](run_fim.py_docs.md)

### `itertools`

Occurrences: 1

Context: ...sys from dataclasses import dataclass, field from itertools import chain from typing import Optional  import ...

[View in documentation](run_fim.py_docs.md)

### `json_file`

Occurrences: 1

Context: ...data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:         m...

[View in documentation](run_fim.py_docs.md)

### `keep_linebreaks`

Occurrences: 3

Context: ...cesses to use for the preprocessing."},     )     keep_linebreaks: bool = field(         default=True, metadata={"h...

[View in documentation](run_fim.py_docs.md)

### `lm_datasets`

Occurrences: 4

Context: ...ng FIM transformation",             )             lm_datasets = fim_datasets.map(                 group_texts, ...

[View in documentation](run_fim.py_docs.md)

### `load_dataset`

Occurrences: 8

Context: ...ort numpy as np import torch from datasets import load_dataset  import transformers from transformers import (  ...

[View in documentation](run_fim.py_docs.md)

### `load_from_cache_file`

Occurrences: 3

Context: ...     remove_columns=column_names,                 load_from_cache_file=not data_args.overwrite_cache,                 de...

[View in documentation](run_fim.py_docs.md)

### `loading_datasets`

Occurrences: 1

Context: ...tc) at     # https://huggingface.co/docs/datasets/loading_datasets.html.      # Load pretrained model and tokenizer ...

[View in documentation](run_fim.py_docs.md)

### `local_process_index`

Occurrences: 1

Context: ...r.warning(         f"Process rank: {training_args.local_process_index}, device: {training_args.device}, n_gpu: {trainin...

[View in documentation](run_fim.py_docs.md)

### `log_level`

Occurrences: 5

Context: ...hould_log:         # The default of training_args.log_level is passive, so we set log level at info here to h...

[View in documentation](run_fim.py_docs.md)

### `log_metrics`

Occurrences: 2

Context: ...ain_samples, len(train_dataset))          trainer.log_metrics("train", metrics)         trainer.save_metrics("t...

[View in documentation](run_fim.py_docs.md)

### `logging`

Occurrences: 11

Context: .... Pointers for this are left as comments.  import logging import math import os import sys from dataclasses...

[View in documentation](run_fim.py_docs.md)

### `main_process_first`

Occurrences: 2

Context: ...  )         return output      with training_args.main_process_first(desc="dataset map tokenization"):         if not ...

[View in documentation](run_fim.py_docs.md)

### `math`

Occurrences: 2

Context: ...this are left as comments.  import logging import math import os import sys from dataclasses import data...

[View in documentation](run_fim.py_docs.md)

### `max_eval_samples`

Occurrences: 9

Context: ...value if set."             )         },     )     max_eval_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_fim.py_docs.md)

### `max_len`

Occurrences: 1

Context: ...k_size) * block_size         # Split by chunks of max_len.         result = {             k: [t[i : i + blo...

[View in documentation](run_fim.py_docs.md)

### `max_position_embeddings`

Occurrences: 3

Context: ...r.model_max_length         if block_size > config.max_position_embeddings:             logger.warning(                 f"Th...

[View in documentation](run_fim.py_docs.md)

### `max_train_samples`

Occurrences: 9

Context: ...ate the perplexity on (a text file)."},     )     max_train_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_fim.py_docs.md)

### `middle_tok_id`

Occurrences: 3

Context: ...ert_tokens_to_ids(data_args.fim_prefix_token)     middle_tok_id = tokenizer.convert_tokens_to_ids(data_args.fim_m...

[View in documentation](run_fim.py_docs.md)

### `model_args`

Occurrences: 52

Context: ...   # let's parse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_fil...

[View in documentation](run_fim.py_docs.md)

### `model_max_length`

Occurrences: 7

Context: ...lock_size is None:         block_size = tokenizer.model_max_length         if block_size > config.max_position_embed...

[View in documentation](run_fim.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...Pretrained config name or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field...

[View in documentation](run_fim.py_docs.md)

### `model_name_or_path`

Occurrences: 11

Context: ...to fine-tune, or train from scratch.     """      model_name_or_path: Optional[str] = field(         default=None,    ...

[View in documentation](run_fim.py_docs.md)

### `model_revision`

Occurrences: 4

Context: ...d by the tokenizers library) or not."},     )     model_revision: str = field(         default="main",         met...

[View in documentation](run_fim.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...AUSAL_LM_MAPPING.keys()) MODEL_TYPES = tuple(conf.model_type for conf in MODEL_CONFIG_CLASSES)   @dataclass cl...

[View in documentation](run_fim.py_docs.md)

### `modifier_rank`

Occurrences: 2

Context: ...ro.GatheredParameters(original_embeddings.weight, modifier_rank=0):             # Get the pre-expansion embedding...

[View in documentation](run_fim.py_docs.md)

### `multivariate_normal`

Occurrences: 2

Context: ...mean)) / n             dist = torch.distributions.multivariate_normal.MultivariateNormal(                 mean,        ...

[View in documentation](run_fim.py_docs.md)

### `n_embd`

Occurrences: 1

Context: ...trained from scratch. Example: "                 "n_embd=10,resid_pdrop=0.2,scale_attn_weights=false,summa...

[View in documentation](run_fim.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}, "         + f"distributed...

[View in documentation](run_fim.py_docs.md)

### `n_params`

Occurrences: 2

Context: ...model_args.attn_implementation,         )         n_params = sum({p.data_ptr(): p.numel() for p in model.par...

[View in documentation](run_fim.py_docs.md)

### `new_token_embeddings`

Occurrences: 4

Context: ...ce_matrix=1e-5 * sigma,             )             new_token_embeddings = torch.stack(                 tuple(dist.sample(...

[View in documentation](run_fim.py_docs.md)

### `np_rng`

Occurrences: 4

Context: ... a numpy random state for FIM transformations     np_rng = np.random.RandomState(seed=training_args.seed) ...

[View in documentation](run_fim.py_docs.md)

### `num_proc`

Occurrences: 3

Context: ...on,                 batched=True,                 num_proc=data_args.preprocessing_num_workers,             ...

[View in documentation](run_fim.py_docs.md)

### `numpy`

Occurrences: 2

Context: ... Optional  import datasets import evaluate import numpy as np import torch from datasets import load_data...

[View in documentation](run_fim.py_docs.md)

### `original_embeddings`

Occurrences: 11

Context: ...izer     tokenizer.add_tokens(special_tokens)     original_embeddings = model.get_input_embeddings()      if is_deepspe...

[View in documentation](run_fim.py_docs.md)

### `overwrite_cache`

Occurrences: 4

Context: ... '<fim_pad>'."             )         },     )     overwrite_cache: bool = field(         default=False, metadata={"...

[View in documentation](run_fim.py_docs.md)

### `pad_factor`

Occurrences: 5

Context: ...ng layer should be padded based on the device     pad_factor = 1     if torch.cuda.is_available():         pad...

[View in documentation](run_fim.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 3

Context: ...t16", "float16", "float32"],         },     )     pad_to_multiple_of: bool = field(         default=False,         met...

[View in documentation](run_fim.py_docs.md)

### `pad_tok_id`

Occurrences: 3

Context: ...ert_tokens_to_ids(data_args.fim_suffix_token)     pad_tok_id = None      # If truncate_or_pad is on, also get ...

[View in documentation](run_fim.py_docs.md)

### `pad_token`

Occurrences: 3

Context: ... token. Defaults to '<fim_suffix>'.")},     )     pad_token: Optional[str] = field(         default="<fim_pad...

[View in documentation](run_fim.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ...         + f"distributed training: {training_args.parallel_mode.value == 'distributed'}, 16-bits training: {train...

[View in documentation](run_fim.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_args_into_dataclasses()      # Setup logging     logging.basicConfig(  ...

[View in documentation](run_fim.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:...

[View in documentation](run_fim.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...may contain extra tensors,                 # like past_key_values, but logits always come first                 log...

[View in documentation](run_fim.py_docs.md)

### `prefix_tok_id`

Occurrences: 3

Context: ... result      # Get the FIM-specific token ids     prefix_tok_id = tokenizer.convert_tokens_to_ids(data_args.fim_p...

[View in documentation](run_fim.py_docs.md)

### `preprocess_logits_for_metrics`

Occurrences: 4

Context: ...aset.select(range(max_eval_samples))          def preprocess_logits_for_metrics(logits, labels):             if isinstance(logits...

[View in documentation](run_fim.py_docs.md)

### `preprocessing_num_workers`

Occurrences: 4

Context: ...there's no validation split"         },     )     preprocessing_num_workers: Optional[int] = field(         default=None,    ...

[View in documentation](run_fim.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...taset if training_args.do_eval else None,         processing_class=tokenizer,         # Data collator will default t...

[View in documentation](run_fim.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ..."] = data_args.dataset_name      if training_args.push_to_hub:         trainer.push_to_hub(**kwargs)     else: ...

[View in documentation](run_fim.py_docs.md)

### `raw_datasets`

Occurrences: 12

Context: ...ading and loading a dataset from the hub.         raw_datasets = load_dataset(             data_args.dataset_nam...

[View in documentation](run_fim.py_docs.md)

### `remove_columns`

Occurrences: 2

Context: ...a_args.preprocessing_num_workers,                 remove_columns=column_names,                 load_from_cache_fil...

[View in documentation](run_fim.py_docs.md)

### `require_version`

Occurrences: 3

Context: ...n_version from transformers.utils.versions import require_version   # Will error if the minimal version of Transfor...

[View in documentation](run_fim.py_docs.md)

### `resid_pdrop`

Occurrences: 1

Context: ...om scratch. Example: "                 "n_embd=10,resid_pdrop=0.2,scale_attn_weights=false,summary_type=cls_ind...

[View in documentation](run_fim.py_docs.md)

### `resize_token_embeddings`

Occurrences: 2

Context: ... and resize the embedding layer             model.resize_token_embeddings(len(tokenizer), pad_to_multiple_of=pad_factor)   ...

[View in documentation](run_fim.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 3

Context: ...       checkpoint = None         if training_args.resume_from_checkpoint is not None:             checkpoint = training_ar...

[View in documentation](run_fim.py_docs.md)

### `save_metrics`

Occurrences: 2

Context: ...ner.log_metrics("train", metrics)         trainer.save_metrics("train", metrics)         trainer.save_state()   ...

[View in documentation](run_fim.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...esume_from_checkpoint=checkpoint)         trainer.save_model()  # Saves the tokenizer too for easy upload     ...

[View in documentation](run_fim.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...er.save_metrics("train", metrics)         trainer.save_state()      # Evaluation     if training_args.do_eval:...

[View in documentation](run_fim.py_docs.md)

### `scale_attn_weights`

Occurrences: 1

Context: ...ple: "                 "n_embd=10,resid_pdrop=0.2,scale_attn_weights=false,summary_type=cls_index"             )      ...

[View in documentation](run_fim.py_docs.md)

### `scratch`

Occurrences: 7

Context: ...okenizer we are going to fine-tune, or train from scratch.     """      model_name_or_path: Optional[str] =...

[View in documentation](run_fim.py_docs.md)

### `set_input_embeddings`

Occurrences: 1

Context: ...el's embeddings with the new embeddings     model.set_input_embeddings(embeddings)      logger.info("Added special token...

[View in documentation](run_fim.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...lt_data_collator,     is_torch_xla_available,     set_seed, ) from transformers.integrations import is_deeps...

[View in documentation](run_fim.py_docs.md)

### `set_verbosity`

Occurrences: 2

Context: ...er.setLevel(log_level)     datasets.utils.logging.set_verbosity(log_level)     transformers.utils.logging.set_ver...

[View in documentation](run_fim.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... that default.         transformers.utils.logging.set_verbosity_info()      log_level = training_args.get_process_log_...

[View in documentation](run_fim.py_docs.md)

### `should_log`

Occurrences: 1

Context: ...Handler(sys.stdout)],     )      if training_args.should_log:         # The default of training_args.log_level...

[View in documentation](run_fim.py_docs.md)

### `special_tokens`

Occurrences: 7

Context: ...tokenizer and resize model's vocab embeddings     special_tokens = [data_args.fim_prefix_token, data_args.fim_midd...

[View in documentation](run_fim.py_docs.md)

### `suffix_tok_id`

Occurrences: 3

Context: ...ert_tokens_to_ids(data_args.fim_middle_token)     suffix_tok_id = tokenizer.convert_tokens_to_ids(data_args.fim_s...

[View in documentation](run_fim.py_docs.md)

### `summary_type`

Occurrences: 1

Context: ..._embd=10,resid_pdrop=0.2,scale_attn_weights=false,summary_type=cls_index"             )         },     )     con...

[View in documentation](run_fim.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...port is_deepspeed_zero3_enabled from transformers.testing_utils import CaptureLogger from transformers.utils impo...

[View in documentation](run_fim.py_docs.md)

### `text_column_name`

Occurrences: 2

Context: ...s = list(raw_datasets["validation"].features)     text_column_name = "text" if "text" in column_names else column_na...

[View in documentation](run_fim.py_docs.md)

### `tok_logger`

Occurrences: 3

Context: ...force logger loading before tokenize_function     tok_logger = transformers.utils.logging.get_logger("transfor...

[View in documentation](run_fim.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...ansformers.utils.logging.get_logger("transformers.tokenization_utils_base")      def tokenize_function(examples):         w...

[View in documentation](run_fim.py_docs.md)

### `tokenize_function`

Occurrences: 4

Context: ...odule error in Hasher force logger loading before tokenize_function     tok_logger = transformers.utils.logging.get_l...

[View in documentation](run_fim.py_docs.md)

### `tokenized_datasets`

Occurrences: 6

Context: ...:         if not data_args.streaming:             tokenized_datasets = raw_datasets.map(                 tokenize_func...

[View in documentation](run_fim.py_docs.md)

### `tokenizer_kwargs`

Occurrences: 3

Context: ...        logger.info(f"New config: {config}")      tokenizer_kwargs = {         "cache_dir": model_args.cache_dir,   ...

[View in documentation](run_fim.py_docs.md)

### `tokenizer_name`

Occurrences: 4

Context: ...or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field(         default=None, met...

[View in documentation](run_fim.py_docs.md)

### `torch`

Occurrences: 9

Context: ... >= 1.4.16", #     "accelerate >= 0.12.0", #     "torch >= 1.3", #     "datasets >= 2.14.0", #     "sente...

[View in documentation](run_fim.py_docs.md)

### `total_length`

Occurrences: 7

Context: ...t(chain(*examples[k])) for k in examples}         total_length = len(concatenated_examples[list(examples.keys())...

[View in documentation](run_fim.py_docs.md)

### `train_dataset`

Occurrences: 8

Context: ...or("--do_train requires a train dataset")         train_dataset = lm_datasets["train"]         if data_args.max_t...

[View in documentation](run_fim.py_docs.md)

### `train_file`

Occurrences: 9

Context: ...et to use (via the datasets library)."}     )     train_file: Optional[str] = field(default=None, metadata={"h...

[View in documentation](run_fim.py_docs.md)

### `train_result`

Occurrences: 2

Context: ...nt = training_args.resume_from_checkpoint         train_result = trainer.train(resume_from_checkpoint=checkpoint...

[View in documentation](run_fim.py_docs.md)

### `train_samples`

Occurrences: 1

Context: ...lse len(train_dataset)         )         metrics["train_samples"] = min(max_train_samples, len(train_dataset))   ...

[View in documentation](run_fim.py_docs.md)

### `training_args`

Occurrences: 29

Context: ... # See all possible arguments in src/transformers/training_args.py     # or by passing the --help flag to this sc...

[View in documentation](run_fim.py_docs.md)

### `transformed_example`

Occurrences: 4

Context: ...refix-Middle (SPM) transformation                 transformed_example = [prefix_tok_id, suffix_tok_id] + suffix + [midd...

[View in documentation](run_fim.py_docs.md)

### `transformers`

Occurrences: 15

Context: ... License.  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_fim.py_docs.md)

### `transformers.integrations`

Occurrences: 1

Context: ...     is_torch_xla_available,     set_seed, ) from transformers.integrations import is_deepspeed_zero3_enabled from transforme...

[View in documentation](run_fim.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...tegrations import is_deepspeed_zero3_enabled from transformers.testing_utils import CaptureLogger from transformers.utils impo...

[View in documentation](run_fim.py_docs.md)

### `transformers.utils`

Occurrences: 7

Context: ...nsformers.testing_utils import CaptureLogger from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_fim.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   # Will error if the mini...

[View in documentation](run_fim.py_docs.md)

### `truncate_or_pad`

Occurrences: 6

Context: ...ns none will."             )         },     )     truncate_or_pad: Optional[bool] = field(         default=True,   ...

[View in documentation](run_fim.py_docs.md)

### `trust_remote_code`

Occurrences: 15

Context: ...uggingface`)."             )         },     )     trust_remote_code: bool = field(         default=False,         met...

[View in documentation](run_fim.py_docs.md)

### `typing`

Occurrences: 1

Context: ...dataclass, field from itertools import chain from typing import Optional  import datasets import evaluate ...

[View in documentation](run_fim.py_docs.md)

### `update_from_string`

Occurrences: 1

Context: ...model_args.config_overrides}")             config.update_from_string(model_args.config_overrides)             logger.i...

[View in documentation](run_fim.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...      "cache_dir": model_args.cache_dir,         "use_fast": model_args.use_fast_tokenizer,         "revisio...

[View in documentation](run_fim.py_docs.md)

### `use_fast_tokenizer`

Occurrences: 2

Context: ...odels downloaded from huggingface.co"},     )     use_fast_tokenizer: bool = field(         default=True,         meta...

[View in documentation](run_fim.py_docs.md)

### `validation_file`

Occurrences: 8

Context: ...he input training data file (a text file)."})     validation_file: Optional[str] = field(         default=None,    ...

[View in documentation](run_fim.py_docs.md)

### `validation_split_percentage`

Occurrences: 6

Context: ...e cached training and evaluation sets"}     )     validation_split_percentage: Optional[int] = field(         default=5,       ...

[View in documentation](run_fim.py_docs.md)

### `xla_spawn`

Occurrences: 1

Context: ...del_card(**kwargs)   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   if __name__ == "__main__":   ...

[View in documentation](run_fim.py_docs.md)

