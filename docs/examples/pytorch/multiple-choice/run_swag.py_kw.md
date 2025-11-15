# Keywords: run_swag.py

**File**: `examples/pytorch/multiple-choice/run_swag.py`
**Keywords extracted**: 110

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...mport transformers from transformers import (     AutoConfig,     AutoModelForMultipleChoice,     AutoTokenize...

[View in documentation](run_swag.py_docs.md)

### `AutoModelForMultipleChoice`

Occurrences: 2

Context: ...rs from transformers import (     AutoConfig,     AutoModelForMultipleChoice,     AutoTokenizer,     DataCollatorForMultipleCh...

[View in documentation](run_swag.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...  AutoConfig,     AutoModelForMultipleChoice,     AutoTokenizer,     DataCollatorForMultipleChoice,     HfArgumen...

[View in documentation](run_swag.py_docs.md)

### `DataCollatorForMultipleChoice`

Occurrences: 2

Context: ...utoModelForMultipleChoice,     AutoTokenizer,     DataCollatorForMultipleChoice,     HfArgumentParser,     Trainer,     TrainingA...

[View in documentation](run_swag.py_docs.md)

### `DataFrame`

Occurrences: 1

Context: ...r custom dataset (from files, python dict, pandas DataFrame, etc) at     # https://huggingface.co/docs/datase...

[View in documentation](run_swag.py_docs.md)

### `DataTrainingArguments`

Occurrences: 2

Context: ...            )         },     )   @dataclass class DataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](run_swag.py_docs.md)

### `HfArgumentParser`

Occurrences: 2

Context: ...Tokenizer,     DataCollatorForMultipleChoice,     HfArgumentParser,     Trainer,     TrainingArguments,     default_...

[View in documentation](run_swag.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...#!/usr/bin/env python # Copyright The HuggingFace Team and The HuggingFace Inc. team. All rights re...

[View in documentation](run_swag.py_docs.md)

### `ModelArguments`

Occurrences: 2

Context: ... = logging.getLogger(__name__)   @dataclass class ModelArguments:     """     Arguments pertaining to which model/...

[View in documentation](run_swag.py_docs.md)

### `Optional`

Occurrences: 10

Context: ...ld from itertools import chain from typing import Optional  import datasets import numpy as np from datasets...

[View in documentation](run_swag.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )      if training_args.should_...

[View in documentation](run_swag.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...pleChoice,     HfArgumentParser,     Trainer,     TrainingArguments,     default_data_collator,     set_seed, ) from ...

[View in documentation](run_swag.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...if "train" not in raw_datasets:             raise ValueError("--do_train requires a train dataset")         tr...

[View in documentation](run_swag.py_docs.md)

### `__post_init__`

Occurrences: 1

Context: ... if set."             )         },     )      def __post_init__(self):         if self.train_file is not None:   ...

[View in documentation](run_swag.py_docs.md)

### `_mp_fn`

Occurrences: 1

Context: ...        trainer.create_model_card(**kwargs)   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   i...

[View in documentation](run_swag.py_docs.md)

### `block_size`

Occurrences: 3

Context: ...odel_max_length` that is longer than the default `block_size` value"                 " of 1024. If you would l...

[View in documentation](run_swag.py_docs.md)

### `cache_dir`

Occurrences: 11

Context: ...or path if not the same as model_name"}     )     cache_dir: Optional[str] = field(         default=None,    ...

[View in documentation](run_swag.py_docs.md)

### `chain`

Occurrences: 3

Context: ...ses import dataclass, field from itertools import chain from typing import Optional  import datasets impo...

[View in documentation](run_swag.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...r,     set_seed, ) from transformers.utils import check_min_version   # Will error if the minimal version of Transfor...

[View in documentation](run_swag.py_docs.md)

### `class`

Occurrences: 2

Context: ...logger = logging.getLogger(__name__)   @dataclass class ModelArguments:     """     Arguments pertaining ...

[View in documentation](run_swag.py_docs.md)

### `compute_metrics`

Occurrences: 3

Context: ...ensors="pt"         )     )      # Metric     def compute_metrics(eval_predictions):         predictions, label_ids...

[View in documentation](run_swag.py_docs.md)

### `config_name`

Occurrences: 3

Context: ...identifier from huggingface.co/models"}     )     config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_swag.py_docs.md)

### `context_name`

Occurrences: 2

Context: ...ding_names = [f"ending{i}" for i in range(4)]     context_name = "sent1"     question_header_name = "sent2"     ...

[View in documentation](run_swag.py_docs.md)

### `create_model_card`

Occurrences: 1

Context: ...r.push_to_hub(**kwargs)     else:         trainer.create_model_card(**kwargs)   def _mp_fn(index):     # For xla_spaw...

[View in documentation](run_swag.py_docs.md)

### `data_args`

Occurrences: 28

Context: ...arse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_file(json_file...

[View in documentation](run_swag.py_docs.md)

### `data_collator`

Occurrences: 3

Context: ...ite_cache,             )      # Data collator     data_collator = (         default_data_collator         if data...

[View in documentation](run_swag.py_docs.md)

### `data_files`

Occurrences: 5

Context: ...or data_args.validation_file is not None:         data_files = {}         if data_args.train_file is not None:...

[View in documentation](run_swag.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...ging import os import sys from dataclasses import dataclass, field from itertools import chain from typing im...

[View in documentation](run_swag.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...mments.  import logging import os import sys from dataclasses import dataclass, field from itertools import cha...

[View in documentation](run_swag.py_docs.md)

### `dataset_args`

Occurrences: 1

Context: ...choice",         "dataset_tags": "swag",         "dataset_args": "regular",         "dataset": "SWAG",         "...

[View in documentation](run_swag.py_docs.md)

### `dataset_tags`

Occurrences: 1

Context: ...ath,         "tasks": "multiple-choice",         "dataset_tags": "swag",         "dataset_args": "regular",     ...

[View in documentation](run_swag.py_docs.md)

### `datasets`

Occurrences: 9

Context: ... import chain from typing import Optional  import datasets import numpy as np from datasets import load_data...

[View in documentation](run_swag.py_docs.md)

### `default_data_collator`

Occurrences: 2

Context: ...ntParser,     Trainer,     TrainingArguments,     default_data_collator,     set_seed, ) from transformers.utils import c...

[View in documentation](run_swag.py_docs.md)

### `do_eval`

Occurrences: 4

Context: ...rwrite_cache,             )      if training_args.do_eval:         if "validation" not in raw_datasets:    ...

[View in documentation](run_swag.py_docs.md)

### `do_train`

Occurrences: 4

Context: ...tokenized_examples.items()}      if training_args.do_train:         if "train" not in raw_datasets:         ...

[View in documentation](run_swag.py_docs.md)

### `enable_default_handler`

Occurrences: 1

Context: ...rbosity(log_level)     transformers.utils.logging.enable_default_handler()     transformers.utils.logging.enable_explicit_...

[View in documentation](run_swag.py_docs.md)

### `enable_explicit_format`

Occurrences: 1

Context: ..._default_handler()     transformers.utils.logging.enable_explicit_format()      # Log on each process the small summary:  ...

[View in documentation](run_swag.py_docs.md)

### `ending_names`

Occurrences: 2

Context: ... swag, you will probably need to change this.     ending_names = [f"ending{i}" for i in range(4)]     context_na...

[View in documentation](run_swag.py_docs.md)

### `eval_dataset`

Occurrences: 10

Context: ...--do_eval requires a validation dataset")         eval_dataset = raw_datasets["validation"]         if data_args...

[View in documentation](run_swag.py_docs.md)

### `eval_predictions`

Occurrences: 2

Context: ...    )     )      # Metric     def compute_metrics(eval_predictions):         predictions, label_ids = eval_predictio...

[View in documentation](run_swag.py_docs.md)

### `eval_samples`

Occurrences: 1

Context: ... not None else len(eval_dataset)         metrics["eval_samples"] = min(max_eval_samples, len(eval_dataset))     ...

[View in documentation](run_swag.py_docs.md)

### `files`

Occurrences: 5

Context: ...en to use as HTTP bearer authorization for remote files. If not specified, will use the token "          ...

[View in documentation](run_swag.py_docs.md)

### `finetuned_from`

Occurrences: 1

Context: ...metrics("eval", metrics)      kwargs = {         "finetuned_from": model_args.model_name_or_path,         "tasks":...

[View in documentation](run_swag.py_docs.md)

### `first_sentences`

Occurrences: 4

Context: ...s.     def preprocess_function(examples):         first_sentences = [[context] * 4 for context in examples[context_...

[View in documentation](run_swag.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...tokenizer      # Distributed training:     # The .from_pretrained methods guarantee that only one local process can...

[View in documentation](run_swag.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...d(         model_args.model_name_or_path,         from_tf=bool(".ckpt" in model_args.model_name_or_path),  ...

[View in documentation](run_swag.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...t_verbosity_info()      log_level = training_args.get_process_log_level()     logger.setLevel(log_level)     datasets.uti...

[View in documentation](run_swag.py_docs.md)

### `huggingface.co`

Occurrences: 4

Context: ...Path to pretrained model or model identifier from huggingface.co/models"}     )     config_name: Optional[str] = f...

[View in documentation](run_swag.py_docs.md)

### `itertools`

Occurrences: 1

Context: ...sys from dataclasses import dataclass, field from itertools import chain from typing import Optional  import ...

[View in documentation](run_swag.py_docs.md)

### `json_file`

Occurrences: 1

Context: ...data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:         m...

[View in documentation](run_swag.py_docs.md)

### `label_ids`

Occurrences: 2

Context: ...e_metrics(eval_predictions):         predictions, label_ids = eval_predictions         preds = np.argmax(pred...

[View in documentation](run_swag.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ... datasets import numpy as np from datasets import load_dataset  import transformers from transformers import (  ...

[View in documentation](run_swag.py_docs.md)

### `load_from_cache_file`

Occurrences: 2

Context: ...a_args.preprocessing_num_workers,                 load_from_cache_file=not data_args.overwrite_cache,             )     ...

[View in documentation](run_swag.py_docs.md)

### `loading_datasets`

Occurrences: 1

Context: ...tc) at     # https://huggingface.co/docs/datasets/loading_datasets.      # Load pretrained model and tokenizer      ...

[View in documentation](run_swag.py_docs.md)

### `local_process_index`

Occurrences: 1

Context: ...r.warning(         f"Process rank: {training_args.local_process_index}, device: {training_args.device}, n_gpu: {trainin...

[View in documentation](run_swag.py_docs.md)

### `log_level`

Occurrences: 5

Context: ...hould_log:         # The default of training_args.log_level is passive, so we set log level at info here to h...

[View in documentation](run_swag.py_docs.md)

### `log_metrics`

Occurrences: 2

Context: ...ain_samples, len(train_dataset))          trainer.log_metrics("train", metrics)         trainer.save_metrics("t...

[View in documentation](run_swag.py_docs.md)

### `logging`

Occurrences: 10

Context: .... Pointers for this are left as comments.  import logging import os import sys from dataclasses import data...

[View in documentation](run_swag.py_docs.md)

### `main_process_first`

Occurrences: 2

Context: ...ge(max_train_samples))         with training_args.main_process_first(desc="train dataset map pre-processing"):        ...

[View in documentation](run_swag.py_docs.md)

### `max_eval_samples`

Occurrences: 9

Context: ...value if set."             )         },     )     max_eval_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_swag.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...ntences,             truncation=True,             max_length=max_seq_length,             padding="max_length" ...

[View in documentation](run_swag.py_docs.md)

### `max_seq_length`

Occurrences: 12

Context: ...cesses to use for the preprocessing."},     )     max_seq_length: Optional[int] = field(         default=None,    ...

[View in documentation](run_swag.py_docs.md)

### `max_train_samples`

Occurrences: 9

Context: ... bad for TPU."             )         },     )     max_train_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_swag.py_docs.md)

### `model_args`

Occurrences: 28

Context: ...   # let's parse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_fil...

[View in documentation](run_swag.py_docs.md)

### `model_max_length`

Occurrences: 7

Context: ...ength is None:         max_seq_length = tokenizer.model_max_length         if max_seq_length > 1024:             log...

[View in documentation](run_swag.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...Pretrained config name or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field...

[View in documentation](run_swag.py_docs.md)

### `model_name_or_path`

Occurrences: 6

Context: ...izer we are going to fine-tune from.     """      model_name_or_path: str = field(         metadata={"help": "Path to ...

[View in documentation](run_swag.py_docs.md)

### `model_revision`

Occurrences: 4

Context: ...d by the tokenizers library) or not."},     )     model_revision: str = field(         default="main",         met...

[View in documentation](run_swag.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}, "         + f"distributed...

[View in documentation](run_swag.py_docs.md)

### `num_proc`

Occurrences: 2

Context: ...on,                 batched=True,                 num_proc=data_args.preprocessing_num_workers,             ...

[View in documentation](run_swag.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...om typing import Optional  import datasets import numpy as np from datasets import load_dataset  import t...

[View in documentation](run_swag.py_docs.md)

### `overwrite_cache`

Occurrences: 3

Context: ...ate the perplexity on (a text file)."},     )     overwrite_cache: bool = field(         default=False, metadata={"...

[View in documentation](run_swag.py_docs.md)

### `pad_to_max_length`

Occurrences: 3

Context: ...ll be padded."             )         },     )     pad_to_max_length: bool = field(         default=False,         met...

[View in documentation](run_swag.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 1

Context: ...rMultipleChoice(             tokenizer=tokenizer, pad_to_multiple_of=8 if training_args.fp16 else None, return_tensors...

[View in documentation](run_swag.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ...         + f"distributed training: {training_args.parallel_mode.value == 'distributed'}, 16-bits training: {train...

[View in documentation](run_swag.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_args_into_dataclasses()      # Setup logging     logging.basicConfig(  ...

[View in documentation](run_swag.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:...

[View in documentation](run_swag.py_docs.md)

### `preprocess_function`

Occurrences: 3

Context: ...ength)      # Preprocessing the datasets.     def preprocess_function(examples):         first_sentences = [[context] *...

[View in documentation](run_swag.py_docs.md)

### `preprocessing_num_workers`

Occurrences: 3

Context: ...e cached training and evaluation sets"}     )     preprocessing_num_workers: Optional[int] = field(         default=None,    ...

[View in documentation](run_swag.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...taset if training_args.do_eval else None,         processing_class=tokenizer,         data_collator=data_collator,  ...

[View in documentation](run_swag.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...    "language": "en",     }      if training_args.push_to_hub:         trainer.push_to_hub(**kwargs)     else: ...

[View in documentation](run_swag.py_docs.md)

### `question_header_name`

Occurrences: 2

Context: ...for i in range(4)]     context_name = "sent1"     question_header_name = "sent2"      if data_args.max_seq_length is Non...

[View in documentation](run_swag.py_docs.md)

### `question_headers`

Occurrences: 2

Context: ... 4 for context in examples[context_name]]         question_headers = examples[question_header_name]         second_s...

[View in documentation](run_swag.py_docs.md)

### `raw_datasets`

Occurrences: 6

Context: ... data_args.validation_file.split(".")[-1]         raw_datasets = load_dataset(             extension,           ...

[View in documentation](run_swag.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 3

Context: ...       checkpoint = None         if training_args.resume_from_checkpoint is not None:             checkpoint = training_ar...

[View in documentation](run_swag.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...to_multiple_of=8 if training_args.fp16 else None, return_tensors="pt"         )     )      # Metric     def comput...

[View in documentation](run_swag.py_docs.md)

### `save_metrics`

Occurrences: 2

Context: ...ner.log_metrics("train", metrics)         trainer.save_metrics("train", metrics)         trainer.save_state()   ...

[View in documentation](run_swag.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...esume_from_checkpoint=checkpoint)         trainer.save_model()  # Saves the tokenizer too for easy upload     ...

[View in documentation](run_swag.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...er.save_metrics("train", metrics)         trainer.save_state()      # Evaluation     if training_args.do_eval:...

[View in documentation](run_swag.py_docs.md)

### `second_sentences`

Occurrences: 4

Context: ..._headers = examples[question_header_name]         second_sentences = [             [f"{header} {examples[end][i]}" f...

[View in documentation](run_swag.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...TrainingArguments,     default_data_collator,     set_seed, ) from transformers.utils import check_min_versi...

[View in documentation](run_swag.py_docs.md)

### `set_verbosity`

Occurrences: 2

Context: ...er.setLevel(log_level)     datasets.utils.logging.set_verbosity(log_level)     transformers.utils.logging.set_ver...

[View in documentation](run_swag.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... that default.         transformers.utils.logging.set_verbosity_info()      log_level = training_args.get_process_log_...

[View in documentation](run_swag.py_docs.md)

### `should_log`

Occurrences: 1

Context: ...Handler(sys.stdout)],     )      if training_args.should_log:         # The default of training_args.log_level...

[View in documentation](run_swag.py_docs.md)

### `swag`

Occurrences: 4

Context: ...)     else:         # Downloading and loading the swag dataset from the hub.         raw_datasets = load...

[View in documentation](run_swag.py_docs.md)

### `tokenized_examples`

Occurrences: 2

Context: ...n(*second_sentences))          # Tokenize         tokenized_examples = tokenizer(             first_sentences,        ...

[View in documentation](run_swag.py_docs.md)

### `tokenizer_name`

Occurrences: 3

Context: ...or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field(         default=None, met...

[View in documentation](run_swag.py_docs.md)

### `train_dataset`

Occurrences: 10

Context: ...or("--do_train requires a train dataset")         train_dataset = raw_datasets["train"]         if data_args.max_...

[View in documentation](run_swag.py_docs.md)

### `train_file`

Occurrences: 8

Context: ...put our model for training and eval.     """      train_file: Optional[str] = field(default=None, metadata={"h...

[View in documentation](run_swag.py_docs.md)

### `train_result`

Occurrences: 2

Context: ...nt = training_args.resume_from_checkpoint         train_result = trainer.train(resume_from_checkpoint=checkpoint...

[View in documentation](run_swag.py_docs.md)

### `train_samples`

Occurrences: 1

Context: ...lse len(train_dataset)         )         metrics["train_samples"] = min(max_train_samples, len(train_dataset))   ...

[View in documentation](run_swag.py_docs.md)

### `training_args`

Occurrences: 26

Context: ... # See all possible arguments in src/transformers/training_args.py     # or by passing the --help flag to this sc...

[View in documentation](run_swag.py_docs.md)

### `transformers`

Occurrences: 10

Context: ... License.  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_swag.py_docs.md)

### `transformers.utils`

Occurrences: 5

Context: ...,     default_data_collator,     set_seed, ) from transformers.utils import check_min_version   # Will error if the mi...

[View in documentation](run_swag.py_docs.md)

### `trust_remote_code`

Occurrences: 7

Context: ...uggingface`)."             )         },     )     trust_remote_code: bool = field(         default=False,         met...

[View in documentation](run_swag.py_docs.md)

### `typing`

Occurrences: 1

Context: ...dataclass, field from itertools import chain from typing import Optional  import datasets import numpy as ...

[View in documentation](run_swag.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...,         cache_dir=model_args.cache_dir,         use_fast=model_args.use_fast_tokenizer,         revision=m...

[View in documentation](run_swag.py_docs.md)

### `use_fast_tokenizer`

Occurrences: 2

Context: ...odels downloaded from huggingface.co"},     )     use_fast_tokenizer: bool = field(         default=True,         meta...

[View in documentation](run_swag.py_docs.md)

### `validation_file`

Occurrences: 8

Context: ...he input training data file (a text file)."})     validation_file: Optional[str] = field(         default=None,    ...

[View in documentation](run_swag.py_docs.md)

### `xla_spawn`

Occurrences: 1

Context: ...del_card(**kwargs)   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   if __name__ == "__main__":   ...

[View in documentation](run_swag.py_docs.md)

