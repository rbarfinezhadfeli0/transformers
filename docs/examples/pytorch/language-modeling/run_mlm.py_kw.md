# Keywords: run_mlm.py

**File**: `examples/pytorch/language-modeling/run_mlm.py`
**Keywords extracted**: 141

---

## Keyword Index

### `AutoConfig`

Occurrences: 3

Context: ...FIG_MAPPING,     MODEL_FOR_MASKED_LM_MAPPING,     AutoConfig,     AutoModelForMaskedLM,     AutoTokenizer,    ...

[View in documentation](run_mlm.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...NG,     AutoConfig,     AutoModelForMaskedLM,     AutoTokenizer,     DataCollatorForLanguageModeling,     HfArgum...

[View in documentation](run_mlm.py_docs.md)

### `DataCollatorForLanguageModeling`

Occurrences: 4

Context: ...     AutoModelForMaskedLM,     AutoTokenizer,     DataCollatorForLanguageModeling,     HfArgumentParser,     Trainer,     TrainingA...

[View in documentation](run_mlm.py_docs.md)

### `DataFrame`

Occurrences: 1

Context: ...r custom dataset (from files, python dict, pandas DataFrame, etc) at     # https://huggingface.co/docs/datase...

[View in documentation](run_mlm.py_docs.md)

### `DataTrainingArguments`

Occurrences: 2

Context: ...el_name_or_path"             )   @dataclass class DataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](run_mlm.py_docs.md)

### `HfArgumentParser`

Occurrences: 2

Context: ...kenizer,     DataCollatorForLanguageModeling,     HfArgumentParser,     Trainer,     TrainingArguments,     is_torch...

[View in documentation](run_mlm.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2020 The HuggingFace Team All rights reserved. # # Licensed under the ...

[View in documentation](run_mlm.py_docs.md)

### `ModelArguments`

Occurrences: 2

Context: ... conf in MODEL_CONFIG_CLASSES)   @dataclass class ModelArguments:     """     Arguments pertaining to which model/...

[View in documentation](run_mlm.py_docs.md)

### `Optional`

Occurrences: 17

Context: ...ld from itertools import chain from typing import Optional  import datasets import evaluate import torch fro...

[View in documentation](run_mlm.py_docs.md)

### `OverflowError`

Occurrences: 1

Context: ...y = math.exp(metrics["eval_loss"])         except OverflowError:             perplexity = float("inf")         me...

[View in documentation](run_mlm.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )      if training_args.should_...

[View in documentation](run_mlm.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...eModeling,     HfArgumentParser,     Trainer,     TrainingArguments,     is_torch_xla_available,     set_seed, ) from...

[View in documentation](run_mlm.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...odel_name_or_path is not None):             raise ValueError(                 "--config_overrides can't be use...

[View in documentation](run_mlm.py_docs.md)

### `__post_init__`

Occurrences: 2

Context: ... "float16", "float32"],         },     )      def __post_init__(self):         if self.config_overrides is not No...

[View in documentation](run_mlm.py_docs.md)

### `_mp_fn`

Occurrences: 1

Context: ...        trainer.create_model_card(**kwargs)   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   i...

[View in documentation](run_mlm.py_docs.md)

### `another`

Occurrences: 1

Context: ...by this script. "             "You can do it from another script, save it, and load it from here, using --t...

[View in documentation](run_mlm.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ... those groups of 1,000 texts. You can adjust that batch_size here but a higher value         # might be slower...

[View in documentation](run_mlm.py_docs.md)

### `block_size`

Occurrences: 3

Context: ...odel_max_length` that is longer than the default `block_size` value"                 " of 1024. If you would l...

[View in documentation](run_mlm.py_docs.md)

### `cache_dir`

Occurrences: 21

Context: ...or path if not the same as model_name"}     )     cache_dir: Optional[str] = field(         default=None,    ...

[View in documentation](run_mlm.py_docs.md)

### `chain`

Occurrences: 2

Context: ...ses import dataclass, field from itertools import chain from typing import Optional  import datasets impo...

[View in documentation](run_mlm.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...e,     set_seed, ) from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_mlm.py_docs.md)

### `class`

Occurrences: 2

Context: ...pe for conf in MODEL_CONFIG_CLASSES)   @dataclass class ModelArguments:     """     Arguments pertaining ...

[View in documentation](run_mlm.py_docs.md)

### `cls_index`

Occurrences: 1

Context: ...d_pdrop=0.2,scale_attn_weights=false,summary_type=cls_index"             )         },     )     config_name: ...

[View in documentation](run_mlm.py_docs.md)

### `column_names`

Occurrences: 6

Context: ...the texts.     if training_args.do_train:         column_names = list(raw_datasets["train"].features)     else: ...

[View in documentation](run_mlm.py_docs.md)

### `compute_metrics`

Occurrences: 3

Context: ...cy", cache_dir=model_args.cache_dir)          def compute_metrics(eval_preds):             preds, labels = eval_pre...

[View in documentation](run_mlm.py_docs.md)

### `concatenated_examples`

Occurrences: 3

Context: ...             # Concatenate all texts.             concatenated_examples = {k: list(chain(*examples[k])) for k in examples...

[View in documentation](run_mlm.py_docs.md)

### `config_kwargs`

Occurrences: 3

Context: ...an concurrently     # download model & vocab.     config_kwargs = {         "cache_dir": model_args.cache_dir,   ...

[View in documentation](run_mlm.py_docs.md)

### `config_name`

Occurrences: 5

Context: ...ype=cls_index"             )         },     )     config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_mlm.py_docs.md)

### `config_overrides`

Occurrences: 6

Context: ... the list: " + ", ".join(MODEL_TYPES)},     )     config_overrides: Optional[str] = field(         default=None,    ...

[View in documentation](run_mlm.py_docs.md)

### `create_model_card`

Occurrences: 1

Context: ...r.push_to_hub(**kwargs)     else:         trainer.create_model_card(**kwargs)   def _mp_fn(index):     # For xla_spaw...

[View in documentation](run_mlm.py_docs.md)

### `data_args`

Occurrences: 55

Context: ...arse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_file(json_file...

[View in documentation](run_mlm.py_docs.md)

### `data_collator`

Occurrences: 3

Context: ...args.fp16 and not data_args.pad_to_max_length     data_collator = DataCollatorForLanguageModeling(         tokeni...

[View in documentation](run_mlm.py_docs.md)

### `data_files`

Occurrences: 9

Context: ...rust_remote_code,             )     else:         data_files = {}         if data_args.train_file is not None:...

[View in documentation](run_mlm.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...math import os import sys from dataclasses import dataclass, field from itertools import chain from typing im...

[View in documentation](run_mlm.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ort logging import math import os import sys from dataclasses import dataclass, field from itertools import cha...

[View in documentation](run_mlm.py_docs.md)

### `dataset_args`

Occurrences: 1

Context: ...aset_config_name is not None:             kwargs["dataset_args"] = data_args.dataset_config_name             kwa...

[View in documentation](run_mlm.py_docs.md)

### `dataset_config_name`

Occurrences: 7

Context: ...et to use (via the datasets library)."}     )     dataset_config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_mlm.py_docs.md)

### `dataset_name`

Occurrences: 10

Context: ...put our model for training and eval.     """      dataset_name: Optional[str] = field(         default=None, met...

[View in documentation](run_mlm.py_docs.md)

### `dataset_tags`

Occurrences: 1

Context: ...ta_args.dataset_name is not None:         kwargs["dataset_tags"] = data_args.dataset_name         if data_args.d...

[View in documentation](run_mlm.py_docs.md)

### `datasets`

Occurrences: 17

Context: ...celerate >= 0.12.0", #     "torch >= 1.3", #     "datasets >= 2.14.0", #     "sentencepiece != 0.1.92", #   ...

[View in documentation](run_mlm.py_docs.md)

### `do_eval`

Occurrences: 6

Context: ...t(range(max_train_samples))      if training_args.do_eval:         if "validation" not in tokenized_dataset...

[View in documentation](run_mlm.py_docs.md)

### `do_train`

Occurrences: 5

Context: ...t we tokenize all the texts.     if training_args.do_train:         column_names = list(raw_datasets["train"...

[View in documentation](run_mlm.py_docs.md)

### `embedding_size`

Occurrences: 2

Context: ...t a smaller embedding size, remove this test.     embedding_size = model.get_input_embeddings().weight.shape[0]   ...

[View in documentation](run_mlm.py_docs.md)

### `enable_default_handler`

Occurrences: 1

Context: ...rbosity(log_level)     transformers.utils.logging.enable_default_handler()     transformers.utils.logging.enable_explicit_...

[View in documentation](run_mlm.py_docs.md)

### `enable_explicit_format`

Occurrences: 1

Context: ..._default_handler()     transformers.utils.logging.enable_explicit_format()      # Log on each process the small summary:  ...

[View in documentation](run_mlm.py_docs.md)

### `eval_dataset`

Occurrences: 8

Context: ...--do_eval requires a validation dataset")         eval_dataset = tokenized_datasets["validation"]         if dat...

[View in documentation](run_mlm.py_docs.md)

### `eval_loss`

Occurrences: 1

Context: ...  try:             perplexity = math.exp(metrics["eval_loss"])         except OverflowError:             perp...

[View in documentation](run_mlm.py_docs.md)

### `eval_preds`

Occurrences: 2

Context: ...odel_args.cache_dir)          def compute_metrics(eval_preds):             preds, labels = eval_preds         ...

[View in documentation](run_mlm.py_docs.md)

### `eval_samples`

Occurrences: 1

Context: ... not None else len(eval_dataset)         metrics["eval_samples"] = min(max_eval_samples, len(eval_dataset))     ...

[View in documentation](run_mlm.py_docs.md)

### `evaluate`

Occurrences: 5

Context: ...entencepiece != 0.1.92", #     "protobuf", #     "evaluate", #     "scikit-learn", # ] # ///  """ Fine-tunin...

[View in documentation](run_mlm.py_docs.md)

### `files`

Occurrences: 4

Context: ...en to use as HTTP bearer authorization for remote files. If not specified, will use the token "          ...

[View in documentation](run_mlm.py_docs.md)

### `finetuned_from`

Occurrences: 1

Context: ...ner.save_metrics("eval", metrics)      kwargs = {"finetuned_from": model_args.model_name_or_path, "tasks": "fill-m...

[View in documentation](run_mlm.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...om scratch")         model = AutoModelForMaskedLM.from_config(config, trust_remote_code=model_args.trust_remote...

[View in documentation](run_mlm.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...izer     #     # Distributed training:     # The .from_pretrained methods guarantee that only one local process can...

[View in documentation](run_mlm.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...       model_args.model_name_or_path,             from_tf=bool(".ckpt" in model_args.model_name_or_path),  ...

[View in documentation](run_mlm.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ize, remove this test.     embedding_size = model.get_input_embeddings().weight.shape[0]     if len(tokenizer) > embeddi...

[View in documentation](run_mlm.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...t_verbosity_info()      log_level = training_args.get_process_log_level()     logger.setLevel(log_level)     datasets.uti...

[View in documentation](run_mlm.py_docs.md)

### `group_texts`

Occurrences: 4

Context: ...e chunks of         # max_seq_length.         def group_texts(examples):             # Concatenate all texts.  ...

[View in documentation](run_mlm.py_docs.md)

### `here`

Occurrences: 3

Context: ...log_level is passive, so we set log level at info here to have that default.         transformers.utils....

[View in documentation](run_mlm.py_docs.md)

### `huggingface.co`

Occurrences: 5

Context: ...ub that can be fine-tuned by this script: https://huggingface.co/models?filter=fill-mask """ # You can also adapt ...

[View in documentation](run_mlm.py_docs.md)

### `is_torch_xla_available`

Occurrences: 3

Context: ...ntParser,     Trainer,     TrainingArguments,     is_torch_xla_available,     set_seed, ) from transformers.utils import c...

[View in documentation](run_mlm.py_docs.md)

### `itertools`

Occurrences: 1

Context: ...sys from dataclasses import dataclass, field from itertools import chain from typing import Optional  import ...

[View in documentation](run_mlm.py_docs.md)

### `json_file`

Occurrences: 1

Context: ...data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:         m...

[View in documentation](run_mlm.py_docs.md)

### `line_by_line`

Occurrences: 5

Context: ...ask for masked language modeling loss"}     )     line_by_line: bool = field(         default=False,         met...

[View in documentation](run_mlm.py_docs.md)

### `load_dataset`

Occurrences: 8

Context: ...import evaluate import torch from datasets import load_dataset  import transformers from transformers import (  ...

[View in documentation](run_mlm.py_docs.md)

### `load_from_cache_file`

Occurrences: 3

Context: ...e_columns=[text_column_name],                     load_from_cache_file=not data_args.overwrite_cache,                   ...

[View in documentation](run_mlm.py_docs.md)

### `loading_datasets`

Occurrences: 1

Context: ...tc) at     # https://huggingface.co/docs/datasets/loading_datasets.      # Load pretrained model and tokenizer     #...

[View in documentation](run_mlm.py_docs.md)

### `local_process_index`

Occurrences: 1

Context: ...r.warning(         f"Process rank: {training_args.local_process_index}, device: {training_args.device}, n_gpu: {trainin...

[View in documentation](run_mlm.py_docs.md)

### `log_level`

Occurrences: 5

Context: ...hould_log:         # The default of training_args.log_level is passive, so we set log level at info here to h...

[View in documentation](run_mlm.py_docs.md)

### `log_metrics`

Occurrences: 2

Context: ...ain_samples, len(train_dataset))          trainer.log_metrics("train", metrics)         trainer.save_metrics("t...

[View in documentation](run_mlm.py_docs.md)

### `logging`

Occurrences: 10

Context: .... Pointers for this are left as comments.  import logging import math import os import sys from dataclasses...

[View in documentation](run_mlm.py_docs.md)

### `main_process_first`

Occurrences: 3

Context: ...k=True,             )          with training_args.main_process_first(desc="dataset map tokenization"):             if ...

[View in documentation](run_mlm.py_docs.md)

### `math`

Occurrences: 2

Context: ...this are left as comments.  import logging import math import os import sys from dataclasses import data...

[View in documentation](run_mlm.py_docs.md)

### `max_eval_samples`

Occurrences: 9

Context: ...value if set."             )         },     )     max_eval_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_mlm.py_docs.md)

### `max_len`

Occurrences: 1

Context: ...* max_seq_length             # Split by chunks of max_len.             result = {                 k: [t[i :...

[View in documentation](run_mlm.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...t tokenize each nonempty line.         padding = "max_length" if data_args.pad_to_max_length else False       ...

[View in documentation](run_mlm.py_docs.md)

### `max_seq_length`

Occurrences: 20

Context: ...there's no validation split"         },     )     max_seq_length: Optional[int] = field(         default=None,    ...

[View in documentation](run_mlm.py_docs.md)

### `max_train_samples`

Occurrences: 9

Context: ...in the batch."             )         },     )     max_train_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_mlm.py_docs.md)

### `mlm_probability`

Occurrences: 3

Context: ...cesses to use for the preprocessing."},     )     mlm_probability: float = field(         default=0.15, metadata={"...

[View in documentation](run_mlm.py_docs.md)

### `model_args`

Occurrences: 51

Context: ...   # let's parse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_fil...

[View in documentation](run_mlm.py_docs.md)

### `model_max_length`

Occurrences: 7

Context: ...ength is None:         max_seq_length = tokenizer.model_max_length         if max_seq_length > 1024:             log...

[View in documentation](run_mlm.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...Pretrained config name or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field...

[View in documentation](run_mlm.py_docs.md)

### `model_name_or_path`

Occurrences: 11

Context: ...to fine-tune, or train from scratch.     """      model_name_or_path: Optional[str] = field(         default=None,    ...

[View in documentation](run_mlm.py_docs.md)

### `model_revision`

Occurrences: 4

Context: ...d by the tokenizers library) or not."},     )     model_revision: str = field(         default="main",         met...

[View in documentation](run_mlm.py_docs.md)

### `model_type`

Occurrences: 3

Context: ...ASKED_LM_MAPPING.keys()) MODEL_TYPES = tuple(conf.model_type for conf in MODEL_CONFIG_CLASSES)   @dataclass cl...

[View in documentation](run_mlm.py_docs.md)

### `n_embd`

Occurrences: 1

Context: ...trained from scratch. Example: "                 "n_embd=10,resid_pdrop=0.2,scale_attn_weights=false,summa...

[View in documentation](run_mlm.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}, "         + f"distributed...

[View in documentation](run_mlm.py_docs.md)

### `num_proc`

Occurrences: 3

Context: ...                batched=True,                     num_proc=data_args.preprocessing_num_workers,             ...

[View in documentation](run_mlm.py_docs.md)

### `overwrite_cache`

Occurrences: 4

Context: ...ate the perplexity on (a text file)."},     )     overwrite_cache: bool = field(         default=False, metadata={"...

[View in documentation](run_mlm.py_docs.md)

### `pad_to_max_length`

Occurrences: 3

Context: ...to be handled as distinct sequences."},     )     pad_to_max_length: bool = field(         default=False,         met...

[View in documentation](run_mlm.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 1

Context: ...lm_probability=data_args.mlm_probability,         pad_to_multiple_of=8 if pad_to_multiple_of_8 else None,     )      #...

[View in documentation](run_mlm.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ...         + f"distributed training: {training_args.parallel_mode.value == 'distributed'}, 16-bits training: {train...

[View in documentation](run_mlm.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_args_into_dataclasses()      # Setup logging     logging.basicConfig(  ...

[View in documentation](run_mlm.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:...

[View in documentation](run_mlm.py_docs.md)

### `past_key_values`

Occurrences: 1

Context: ...may contain extra tensors,                 # like past_key_values, but logits always come first                 log...

[View in documentation](run_mlm.py_docs.md)

### `preprocess_logits_for_metrics`

Occurrences: 4

Context: ...aset.select(range(max_eval_samples))          def preprocess_logits_for_metrics(logits, labels):             if isinstance(logits...

[View in documentation](run_mlm.py_docs.md)

### `preprocessing_num_workers`

Occurrences: 4

Context: ...be truncated."             )         },     )     preprocessing_num_workers: Optional[int] = field(         default=None,    ...

[View in documentation](run_mlm.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...taset if training_args.do_eval else None,         processing_class=tokenizer,         data_collator=data_collator,  ...

[View in documentation](run_mlm.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ..."] = data_args.dataset_name      if training_args.push_to_hub:         trainer.push_to_hub(**kwargs)     else: ...

[View in documentation](run_mlm.py_docs.md)

### `raw_datasets`

Occurrences: 14

Context: ...ading and loading a dataset from the hub.         raw_datasets = load_dataset(             data_args.dataset_nam...

[View in documentation](run_mlm.py_docs.md)

### `remove_columns`

Occurrences: 4

Context: ...gs.preprocessing_num_workers,                     remove_columns=[text_column_name],                     load_from...

[View in documentation](run_mlm.py_docs.md)

### `require_version`

Occurrences: 3

Context: ...n_version from transformers.utils.versions import require_version   # Will error if the minimal version of Transfor...

[View in documentation](run_mlm.py_docs.md)

### `resid_pdrop`

Occurrences: 1

Context: ...om scratch. Example: "                 "n_embd=10,resid_pdrop=0.2,scale_attn_weights=false,summary_type=cls_ind...

[View in documentation](run_mlm.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...if len(tokenizer) > embedding_size:         model.resize_token_embeddings(len(tokenizer))      # Preprocessing the datasets...

[View in documentation](run_mlm.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 3

Context: ...       checkpoint = None         if training_args.resume_from_checkpoint is not None:             checkpoint = training_ar...

[View in documentation](run_mlm.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 3

Context: ...ceives the `special_tokens_mask`.                 return_special_tokens_mask=True,             )          with training_args.m...

[View in documentation](run_mlm.py_docs.md)

### `save_metrics`

Occurrences: 2

Context: ...ner.log_metrics("train", metrics)         trainer.save_metrics("train", metrics)         trainer.save_state()   ...

[View in documentation](run_mlm.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...esume_from_checkpoint=checkpoint)         trainer.save_model()  # Saves the tokenizer too for easy upload     ...

[View in documentation](run_mlm.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...er.save_metrics("train", metrics)         trainer.save_state()      # Evaluation     if training_args.do_eval:...

[View in documentation](run_mlm.py_docs.md)

### `scale_attn_weights`

Occurrences: 1

Context: ...ple: "                 "n_embd=10,resid_pdrop=0.2,scale_attn_weights=false,summary_type=cls_index"             )      ...

[View in documentation](run_mlm.py_docs.md)

### `scratch`

Occurrences: 8

Context: ...okenizer we are going to fine-tune, or train from scratch.     """      model_name_or_path: Optional[str] =...

[View in documentation](run_mlm.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...rainingArguments,     is_torch_xla_available,     set_seed, ) from transformers.utils import check_min_versi...

[View in documentation](run_mlm.py_docs.md)

### `set_verbosity`

Occurrences: 2

Context: ...er.setLevel(log_level)     datasets.utils.logging.set_verbosity(log_level)     transformers.utils.logging.set_ver...

[View in documentation](run_mlm.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... that default.         transformers.utils.logging.set_verbosity_info()      log_level = training_args.get_process_log_...

[View in documentation](run_mlm.py_docs.md)

### `should_log`

Occurrences: 1

Context: ...Handler(sys.stdout)],     )      if training_args.should_log:         # The default of training_args.log_level...

[View in documentation](run_mlm.py_docs.md)

### `special_tokens_mask`

Occurrences: 2

Context: ...efficient when it                 # receives the `special_tokens_mask`.                 return_special_tokens_mask=True...

[View in documentation](run_mlm.py_docs.md)

### `summary_type`

Occurrences: 1

Context: ..._embd=10,resid_pdrop=0.2,scale_attn_weights=false,summary_type=cls_index"             )         },     )     con...

[View in documentation](run_mlm.py_docs.md)

### `text_column_name`

Occurrences: 7

Context: ...s = list(raw_datasets["validation"].features)     text_column_name = "text" if "text" in column_names else column_na...

[View in documentation](run_mlm.py_docs.md)

### `tokenize_function`

Occurrences: 6

Context: ...ta_args.pad_to_max_length else False          def tokenize_function(examples):             # Remove empty lines      ...

[View in documentation](run_mlm.py_docs.md)

### `tokenized_datasets`

Occurrences: 12

Context: ...      if not data_args.streaming:                 tokenized_datasets = raw_datasets.map(                     tokenize_...

[View in documentation](run_mlm.py_docs.md)

### `tokenizer_kwargs`

Occurrences: 3

Context: ...        logger.info(f"New config: {config}")      tokenizer_kwargs = {         "cache_dir": model_args.cache_dir,   ...

[View in documentation](run_mlm.py_docs.md)

### `tokenizer_name`

Occurrences: 4

Context: ...or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field(         default=None, met...

[View in documentation](run_mlm.py_docs.md)

### `torch`

Occurrences: 4

Context: ... >= 1.4.16", #     "accelerate >= 0.12.0", #     "torch >= 1.3", #     "datasets >= 2.14.0", #     "sente...

[View in documentation](run_mlm.py_docs.md)

### `total_length`

Occurrences: 5

Context: ...ain(*examples[k])) for k in examples}             total_length = len(concatenated_examples[list(examples.keys())...

[View in documentation](run_mlm.py_docs.md)

### `train_dataset`

Occurrences: 8

Context: ...or("--do_train requires a train dataset")         train_dataset = tokenized_datasets["train"]         if data_arg...

[View in documentation](run_mlm.py_docs.md)

### `train_file`

Occurrences: 8

Context: ...et to use (via the datasets library)."}     )     train_file: Optional[str] = field(default=None, metadata={"h...

[View in documentation](run_mlm.py_docs.md)

### `train_result`

Occurrences: 2

Context: ...nt = training_args.resume_from_checkpoint         train_result = trainer.train(resume_from_checkpoint=checkpoint...

[View in documentation](run_mlm.py_docs.md)

### `train_samples`

Occurrences: 1

Context: ...lse len(train_dataset)         )         metrics["train_samples"] = min(max_train_samples, len(train_dataset))   ...

[View in documentation](run_mlm.py_docs.md)

### `training_args`

Occurrences: 30

Context: ... # See all possible arguments in src/transformers/training_args.py     # or by passing the --help flag to this sc...

[View in documentation](run_mlm.py_docs.md)

### `transformers`

Occurrences: 11

Context: ... License.  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_mlm.py_docs.md)

### `transformers.utils`

Occurrences: 6

Context: ...     is_torch_xla_available,     set_seed, ) from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_mlm.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   # Will error if the mini...

[View in documentation](run_mlm.py_docs.md)

### `trust_remote_code`

Occurrences: 15

Context: ...uggingface`)."             )         },     )     trust_remote_code: bool = field(         default=False,         met...

[View in documentation](run_mlm.py_docs.md)

### `typing`

Occurrences: 1

Context: ...dataclass, field from itertools import chain from typing import Optional  import datasets import evaluate ...

[View in documentation](run_mlm.py_docs.md)

### `update_from_string`

Occurrences: 1

Context: ...model_args.config_overrides}")             config.update_from_string(model_args.config_overrides)             logger.i...

[View in documentation](run_mlm.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...      "cache_dir": model_args.cache_dir,         "use_fast": model_args.use_fast_tokenizer,         "revisio...

[View in documentation](run_mlm.py_docs.md)

### `use_fast_tokenizer`

Occurrences: 2

Context: ...odels downloaded from huggingface.co"},     )     use_fast_tokenizer: bool = field(         default=True,         meta...

[View in documentation](run_mlm.py_docs.md)

### `validation_file`

Occurrences: 8

Context: ...he input training data file (a text file)."})     validation_file: Optional[str] = field(         default=None,    ...

[View in documentation](run_mlm.py_docs.md)

### `validation_split_percentage`

Occurrences: 6

Context: ...e cached training and evaluation sets"}     )     validation_split_percentage: Optional[int] = field(         default=5,       ...

[View in documentation](run_mlm.py_docs.md)

### `xla_spawn`

Occurrences: 1

Context: ...del_card(**kwargs)   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   if __name__ == "__main__":   ...

[View in documentation](run_mlm.py_docs.md)

