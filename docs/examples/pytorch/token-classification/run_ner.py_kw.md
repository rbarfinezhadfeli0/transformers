# Keywords: run_ner.py

**File**: `examples/pytorch/token-classification/run_ner.py`
**Keywords extracted**: 142

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...mport transformers from transformers import (     AutoConfig,     AutoModelForTokenClassification,     AutoTok...

[View in documentation](run_ner.py_docs.md)

### `AutoModelForTokenClassification`

Occurrences: 2

Context: ...rs from transformers import (     AutoConfig,     AutoModelForTokenClassification,     AutoTokenizer,     DataCollatorForTokenClass...

[View in documentation](run_ner.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...oConfig,     AutoModelForTokenClassification,     AutoTokenizer,     DataCollatorForTokenClassification,     HfAr...

[View in documentation](run_ner.py_docs.md)

### `ClassLabel`

Occurrences: 4

Context: ... evaluate import numpy as np from datasets import ClassLabel, load_dataset  import transformers from transform...

[View in documentation](run_ner.py_docs.md)

### `DataCollatorForTokenClassification`

Occurrences: 2

Context: ...delForTokenClassification,     AutoTokenizer,     DataCollatorForTokenClassification,     HfArgumentParser,     PreTrainedConfig,     ...

[View in documentation](run_ner.py_docs.md)

### `DataFrame`

Occurrences: 1

Context: ...r custom dataset (from files, python dict, pandas DataFrame, etc) at     # https://huggingface.co/docs/datase...

[View in documentation](run_ner.py_docs.md)

### `DataTrainingArguments`

Occurrences: 2

Context: ...nsions are different."},     )   @dataclass class DataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](run_ner.py_docs.md)

### `HfArgumentParser`

Occurrences: 2

Context: ...izer,     DataCollatorForTokenClassification,     HfArgumentParser,     PreTrainedConfig,     PreTrainedTokenizerFas...

[View in documentation](run_ner.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2020 The HuggingFace Team All rights reserved. # # Licensed under the ...

[View in documentation](run_ner.py_docs.md)

### `ModelArguments`

Occurrences: 2

Context: ... = logging.getLogger(__name__)   @dataclass class ModelArguments:     """     Arguments pertaining to which model/...

[View in documentation](run_ner.py_docs.md)

### `Optional`

Occurrences: 16

Context: ...lasses import dataclass, field from typing import Optional  import datasets import evaluate import numpy as ...

[View in documentation](run_ner.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...ForTokenClassification,     HfArgumentParser,     PreTrainedConfig,     PreTrainedTokenizerFast,     Trainer,     Tr...

[View in documentation](run_ner.py_docs.md)

### `PreTrainedTokenizerFast`

Occurrences: 2

Context: ...,     HfArgumentParser,     PreTrainedConfig,     PreTrainedTokenizerFast,     Trainer,     TrainingArguments,     set_seed...

[View in documentation](run_ner.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )      if training_args.should_...

[View in documentation](run_ner.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...ig,     PreTrainedTokenizerFast,     Trainer,     TrainingArguments,     set_seed, ) from transformers.utils import c...

[View in documentation](run_ner.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...okenizer, PreTrainedTokenizerFast):         raise TypeError(             "This example script only works for ...

[View in documentation](run_ner.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...d self.validation_file is None:             raise ValueError("Need either a dataset name or a training/validat...

[View in documentation](run_ner.py_docs.md)

### `__post_init__`

Occurrences: 1

Context: ...ation or just the overall ones."},     )      def __post_init__(self):         if self.dataset_name is None and s...

[View in documentation](run_ner.py_docs.md)

### `_mp_fn`

Occurrences: 1

Context: ...        trainer.create_model_card(**kwargs)   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   i...

[View in documentation](run_ner.py_docs.md)

### `add_prefix_space`

Occurrences: 1

Context: ...te_code=model_args.trust_remote_code,             add_prefix_space=True,         )     else:         tokenizer = Aut...

[View in documentation](run_ner.py_docs.md)

### `b_to_i_label`

Occurrences: 4

Context: ...at sends B-Xxx label to its I-Xxx counterpart     b_to_i_label = []     for idx, label in enumerate(label_list):...

[View in documentation](run_ner.py_docs.md)

### `batch_index`

Occurrences: 1

Context: ...             word_ids = tokenized_inputs.word_ids(batch_index=i)             previous_word_idx = None          ...

[View in documentation](run_ner.py_docs.md)

### `cache_dir`

Occurrences: 15

Context: ...or path if not the same as model_name"}     )     cache_dir: Optional[str] = field(         default=None,    ...

[View in documentation](run_ner.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...s,     set_seed, ) from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_ner.py_docs.md)

### `class`

Occurrences: 2

Context: ...logger = logging.getLogger(__name__)   @dataclass class ModelArguments:     """     Arguments pertaining ...

[View in documentation](run_ner.py_docs.md)

### `column_names`

Occurrences: 8

Context: ...datasets.      if training_args.do_train:         column_names = raw_datasets["train"].column_names         feat...

[View in documentation](run_ner.py_docs.md)

### `compute_metrics`

Occurrences: 3

Context: ...eqeval", cache_dir=model_args.cache_dir)      def compute_metrics(p):         predictions, labels = p         if no...

[View in documentation](run_ner.py_docs.md)

### `config_name`

Occurrences: 3

Context: ...identifier from huggingface.co/models"}     )     config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_ner.py_docs.md)

### `create_model_card`

Occurrences: 1

Context: ...r.push_to_hub(**kwargs)     else:         trainer.create_model_card(**kwargs)   def _mp_fn(index):     # For xla_spaw...

[View in documentation](run_ner.py_docs.md)

### `data_args`

Occurrences: 48

Context: ...arse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_file(json_file...

[View in documentation](run_ner.py_docs.md)

### `data_collator`

Occurrences: 3

Context: ... dataset",             )      # Data collator     data_collator = DataCollatorForTokenClassification(tokenizer, p...

[View in documentation](run_ner.py_docs.md)

### `data_files`

Occurrences: 6

Context: ...gs.trust_remote_code,         )     else:         data_files = {}         if data_args.train_file is not None:...

[View in documentation](run_ner.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...ging import os import sys from dataclasses import dataclass, field from typing import Optional  import datase...

[View in documentation](run_ner.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...mments.  import logging import os import sys from dataclasses import dataclass, field from typing import Option...

[View in documentation](run_ner.py_docs.md)

### `dataset_args`

Occurrences: 1

Context: ...aset_config_name is not None:             kwargs["dataset_args"] = data_args.dataset_config_name             kwa...

[View in documentation](run_ner.py_docs.md)

### `dataset_config_name`

Occurrences: 5

Context: ...et to use (via the datasets library)."}     )     dataset_config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_ner.py_docs.md)

### `dataset_name`

Occurrences: 8

Context: ...elp": "The name of the task (ner, pos...)."})     dataset_name: Optional[str] = field(         default=None, met...

[View in documentation](run_ner.py_docs.md)

### `dataset_tags`

Occurrences: 1

Context: ...ta_args.dataset_name is not None:         kwargs["dataset_tags"] = data_args.dataset_name         if data_args.d...

[View in documentation](run_ner.py_docs.md)

### `datasets`

Occurrences: 14

Context: ...  "accelerate >= 0.12.0", #     "seqeval", #     "datasets >= 1.8.0", #     "torch >= 1.3", #     "evaluate"...

[View in documentation](run_ner.py_docs.md)

### `do_eval`

Occurrences: 4

Context: ...ain dataset",             )      if training_args.do_eval:         if "validation" not in raw_datasets:    ...

[View in documentation](run_ner.py_docs.md)

### `do_predict`

Occurrences: 3

Context: ...ion dataset",             )      if training_args.do_predict:         if "test" not in raw_datasets:          ...

[View in documentation](run_ner.py_docs.md)

### `do_train`

Occurrences: 5

Context: .../datasets/loading_datasets.      if training_args.do_train:         column_names = raw_datasets["train"].col...

[View in documentation](run_ner.py_docs.md)

### `enable_default_handler`

Occurrences: 1

Context: ...rbosity(log_level)     transformers.utils.logging.enable_default_handler()     transformers.utils.logging.enable_explicit_...

[View in documentation](run_ner.py_docs.md)

### `enable_explicit_format`

Occurrences: 1

Context: ..._default_handler()     transformers.utils.logging.enable_explicit_format()      # Log on each process the small summary:  ...

[View in documentation](run_ner.py_docs.md)

### `eval_dataset`

Occurrences: 10

Context: ...--do_eval requires a validation dataset")         eval_dataset = raw_datasets["validation"]         if data_args...

[View in documentation](run_ner.py_docs.md)

### `eval_do_concat_batches`

Occurrences: 1

Context: ...dictions, labels = p         if not training_args.eval_do_concat_batches:             predictions = np.hstack(predictions)...

[View in documentation](run_ner.py_docs.md)

### `eval_samples`

Occurrences: 1

Context: ... not None else len(eval_dataset)         metrics["eval_samples"] = min(max_eval_samples, len(eval_dataset))     ...

[View in documentation](run_ner.py_docs.md)

### `evaluate`

Occurrences: 5

Context: ..."datasets >= 1.8.0", #     "torch >= 1.3", #     "evaluate", # ] # ///  """ Fine-tuning the library models f...

[View in documentation](run_ner.py_docs.md)

### `files`

Occurrences: 4

Context: ...en to use as HTTP bearer authorization for remote files. If not specified, will use the token "          ...

[View in documentation](run_ner.py_docs.md)

### `final_results`

Occurrences: 4

Context: ...         # Unpack nested dictionaries             final_results = {}             for key, value in results.items(...

[View in documentation](run_ner.py_docs.md)

### `finetuned_from`

Occurrences: 1

Context: ...r prediction in true_predictions)      kwargs = {"finetuned_from": model_args.model_name_or_path, "tasks": "token-...

[View in documentation](run_ner.py_docs.md)

### `finetuning_task`

Occurrences: 1

Context: ...e_or_path,         num_labels=num_labels,         finetuning_task=data_args.task_name,         cache_dir=model_args...

[View in documentation](run_ner.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...izer     #     # Distributed training:     # The .from_pretrained methods guarantee that only one local process can...

[View in documentation](run_ner.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...d(         model_args.model_name_or_path,         from_tf=bool(".ckpt" in model_args.model_name_or_path),  ...

[View in documentation](run_ner.py_docs.md)

### `get_label_list`

Occurrences: 2

Context: ...e dataset to get the     # unique labels.     def get_label_list(labels):         unique_labels = set()         fo...

[View in documentation](run_ner.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...t_verbosity_info()      log_level = training_args.get_process_log_level()     logger.setLevel(log_level)     datasets.uti...

[View in documentation](run_ner.py_docs.md)

### `huggingface.co`

Occurrences: 5

Context: ...Path to pretrained model or model identifier from huggingface.co/models"}     )     config_name: Optional[str] = f...

[View in documentation](run_ner.py_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 3

Context: ...ocal machine."             )         },     )     ignore_mismatched_sizes: bool = field(         default=False,         met...

[View in documentation](run_ner.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...f words (with a label for each word).             is_split_into_words=True,         )         labels = []         for i...

[View in documentation](run_ner.py_docs.md)

### `is_world_process_zero`

Occurrences: 1

Context: ...output_dir, "predictions.txt")         if trainer.is_world_process_zero():             with open(output_predictions_file,...

[View in documentation](run_ner.py_docs.md)

### `json_file`

Occurrences: 1

Context: ...data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:         m...

[View in documentation](run_ner.py_docs.md)

### `label_all_tokens`

Occurrences: 3

Context: ...value if set."             )         },     )     label_all_tokens: bool = field(         default=False,         met...

[View in documentation](run_ner.py_docs.md)

### `label_column_name`

Occurrences: 10

Context: ...put in the file (a csv or JSON file)."}     )     label_column_name: Optional[str] = field(         default=None, met...

[View in documentation](run_ner.py_docs.md)

### `label_ids`

Occurrences: 6

Context: ...             previous_word_idx = None             label_ids = []             for word_idx in word_ids:       ...

[View in documentation](run_ner.py_docs.md)

### `label_list`

Occurrences: 23

Context: ...nique_labels = unique_labels | set(label)         label_list = list(unique_labels)         label_list.sort()  ...

[View in documentation](run_ner.py_docs.md)

### `label_to_id`

Occurrences: 6

Context: ...features[label_column_name].feature.names         label_to_id = {i: i for i in range(len(label_list))}     else...

[View in documentation](run_ner.py_docs.md)

### `labels_are_int`

Occurrences: 3

Context: ..., we have to get the list of labels manually.     labels_are_int = isinstance(features[label_column_name].feature,...

[View in documentation](run_ner.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...port numpy as np from datasets import ClassLabel, load_dataset  import transformers from transformers import (  ...

[View in documentation](run_ner.py_docs.md)

### `load_from_cache_file`

Occurrences: 3

Context: ...a_args.preprocessing_num_workers,                 load_from_cache_file=not data_args.overwrite_cache,                 de...

[View in documentation](run_ner.py_docs.md)

### `loading_datasets`

Occurrences: 1

Context: ...tc) at     # https://huggingface.co/docs/datasets/loading_datasets.      if training_args.do_train:         column_n...

[View in documentation](run_ner.py_docs.md)

### `local_process_index`

Occurrences: 1

Context: ...r.warning(         f"Process rank: {training_args.local_process_index}, device: {training_args.device}, n_gpu: {trainin...

[View in documentation](run_ner.py_docs.md)

### `log_level`

Occurrences: 5

Context: ...hould_log:         # The default of training_args.log_level is passive, so we set log level at info here to h...

[View in documentation](run_ner.py_docs.md)

### `log_metrics`

Occurrences: 3

Context: ...ain_samples, len(train_dataset))          trainer.log_metrics("train", metrics)         trainer.save_metrics("t...

[View in documentation](run_ner.py_docs.md)

### `logging`

Occurrences: 10

Context: ...Pointers for this are left as # comments.  import logging import os import sys from dataclasses import data...

[View in documentation](run_ner.py_docs.md)

### `main_process_first`

Occurrences: 3

Context: ...ge(max_train_samples))         with training_args.main_process_first(desc="train dataset map pre-processing"):        ...

[View in documentation](run_ner.py_docs.md)

### `max_eval_samples`

Occurrences: 9

Context: ...value if set."             )         },     )     max_eval_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_ner.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...the dataset     # Padding strategy     padding = "max_length" if data_args.pad_to_max_length else False      #...

[View in documentation](run_ner.py_docs.md)

### `max_predict_samples`

Occurrences: 5

Context: ...value if set."             )         },     )     max_predict_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_ner.py_docs.md)

### `max_seq_length`

Occurrences: 2

Context: ...cesses to use for the preprocessing."},     )     max_seq_length: int = field(         default=None,         metad...

[View in documentation](run_ner.py_docs.md)

### `max_train_samples`

Occurrences: 9

Context: ... bad for TPU."             )         },     )     max_train_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_ner.py_docs.md)

### `metric_key_prefix`

Occurrences: 1

Context: ...abels, metrics = trainer.predict(predict_dataset, metric_key_prefix="predict")         predictions = np.argmax(predic...

[View in documentation](run_ner.py_docs.md)

### `model_args`

Occurrences: 33

Context: ...   # let's parse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_fil...

[View in documentation](run_ner.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...Pretrained config name or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field...

[View in documentation](run_ner.py_docs.md)

### `model_name_or_path`

Occurrences: 6

Context: ...izer we are going to fine-tune from.     """      model_name_or_path: str = field(         metadata={"help": "Path to ...

[View in documentation](run_ner.py_docs.md)

### `model_revision`

Occurrences: 5

Context: ...odels downloaded from huggingface.co"},     )     model_revision: str = field(         default="main",         met...

[View in documentation](run_ner.py_docs.md)

### `model_type`

Occurrences: 1

Context: ... else model_args.model_name_or_path     if config.model_type in {"bloom", "gpt2", "roberta", "deberta"}:      ...

[View in documentation](run_ner.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}, "         + f"distributed...

[View in documentation](run_ner.py_docs.md)

### `num_labels`

Occurrences: 7

Context: ...d = {l: i for i, l in enumerate(label_list)}      num_labels = len(label_list)      # Load pretrained model an...

[View in documentation](run_ner.py_docs.md)

### `num_proc`

Occurrences: 3

Context: ...ls,                 batched=True,                 num_proc=data_args.preprocessing_num_workers,             ...

[View in documentation](run_ner.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... Optional  import datasets import evaluate import numpy as np from datasets import ClassLabel, load_datas...

[View in documentation](run_ner.py_docs.md)

### `output_dir`

Occurrences: 1

Context: ...put_predictions_file = os.path.join(training_args.output_dir, "predictions.txt")         if trainer.is_world_p...

[View in documentation](run_ner.py_docs.md)

### `output_predictions_file`

Occurrences: 2

Context: ...ct", metrics)          # Save predictions         output_predictions_file = os.path.join(training_args.output_dir, "predict...

[View in documentation](run_ner.py_docs.md)

### `overall_accuracy`

Occurrences: 1

Context: ...verall_f1"],                 "accuracy": results["overall_accuracy"],             }      # Initialize our Trainer   ...

[View in documentation](run_ner.py_docs.md)

### `overall_precision`

Occurrences: 1

Context: ...   return {                 "precision": results["overall_precision"],                 "recall": results["overall_rec...

[View in documentation](run_ner.py_docs.md)

### `overall_recall`

Occurrences: 1

Context: ...l_precision"],                 "recall": results["overall_recall"],                 "f1": results["overall_f1"],  ...

[View in documentation](run_ner.py_docs.md)

### `overwrite_cache`

Occurrences: 4

Context: ...put in the file (a csv or JSON file)."}     )     overwrite_cache: bool = field(         default=False, metadata={"...

[View in documentation](run_ner.py_docs.md)

### `pad_to_max_length`

Occurrences: 2

Context: ...ll be padded."             )         },     )     pad_to_max_length: bool = field(         default=False,         met...

[View in documentation](run_ner.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 1

Context: ...r = DataCollatorForTokenClassification(tokenizer, pad_to_multiple_of=8 if training_args.fp16 else None)      # Metrics...

[View in documentation](run_ner.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ...         + f"distributed training: {training_args.parallel_mode.value == 'distributed'}, 16-bits training: {train...

[View in documentation](run_ner.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_args_into_dataclasses()      # Setup logging     logging.basicConfig(  ...

[View in documentation](run_ner.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:...

[View in documentation](run_ner.py_docs.md)

### `predict_dataset`

Occurrences: 7

Context: ...r("--do_predict requires a test dataset")         predict_dataset = raw_datasets["test"]         if data_args.max_p...

[View in documentation](run_ner.py_docs.md)

### `preprocessing_num_workers`

Occurrences: 4

Context: ...e cached training and evaluation sets"}     )     preprocessing_num_workers: Optional[int] = field(         default=None,    ...

[View in documentation](run_ner.py_docs.md)

### `previous_word_idx`

Occurrences: 3

Context: ...enized_inputs.word_ids(batch_index=i)             previous_word_idx = None             label_ids = []             for...

[View in documentation](run_ner.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...taset if training_args.do_eval else None,         processing_class=tokenizer,         data_collator=data_collator,  ...

[View in documentation](run_ner.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ..."] = data_args.dataset_name      if training_args.push_to_hub:         trainer.push_to_hub(**kwargs)     else: ...

[View in documentation](run_ner.py_docs.md)

### `raw_datasets`

Occurrences: 13

Context: ...ading and loading a dataset from the hub.         raw_datasets = load_dataset(             data_args.dataset_nam...

[View in documentation](run_ner.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   # Will error if the minimal version of Transfor...

[View in documentation](run_ner.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 3

Context: ...       checkpoint = None         if training_args.resume_from_checkpoint is not None:             checkpoint = training_ar...

[View in documentation](run_ner.py_docs.md)

### `return_entity_level_metrics`

Occurrences: 2

Context: ...dding index)."             )         },     )     return_entity_level_metrics: bool = field(         default=False,         met...

[View in documentation](run_ner.py_docs.md)

### `save_metrics`

Occurrences: 3

Context: ...ner.log_metrics("train", metrics)         trainer.save_metrics("train", metrics)         trainer.save_state()   ...

[View in documentation](run_ner.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...   metrics = train_result.metrics         trainer.save_model()  # Saves the tokenizer too for easy upload     ...

[View in documentation](run_ner.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...er.save_metrics("train", metrics)         trainer.save_state()      # Evaluation     if training_args.do_eval:...

[View in documentation](run_ner.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...izerFast,     Trainer,     TrainingArguments,     set_seed, ) from transformers.utils import check_min_versi...

[View in documentation](run_ner.py_docs.md)

### `set_verbosity`

Occurrences: 2

Context: ...er.setLevel(log_level)     datasets.utils.logging.set_verbosity(log_level)     transformers.utils.logging.set_ver...

[View in documentation](run_ner.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... that default.         transformers.utils.logging.set_verbosity_info()      log_level = training_args.get_process_log_...

[View in documentation](run_ner.py_docs.md)

### `should_log`

Occurrences: 1

Context: ...Handler(sys.stdout)],     )      if training_args.should_log:         # The default of training_args.log_level...

[View in documentation](run_ner.py_docs.md)

### `task_name`

Occurrences: 6

Context: ...put our model for training and eval.     """      task_name: Optional[str] = field(default="ner", metadata={"...

[View in documentation](run_ner.py_docs.md)

### `test_file`

Occurrences: 4

Context: ...to evaluate on (a csv or JSON file)."},     )     test_file: Optional[str] = field(         default=None,    ...

[View in documentation](run_ner.py_docs.md)

### `text_column_name`

Occurrences: 7

Context: ... to predict on (a csv or JSON file)."},     )     text_column_name: Optional[str] = field(         default=None, met...

[View in documentation](run_ner.py_docs.md)

### `tokenize_and_align_labels`

Occurrences: 4

Context: ...all texts and align the labels with them.     def tokenize_and_align_labels(examples):         tokenized_inputs = tokenizer( ...

[View in documentation](run_ner.py_docs.md)

### `tokenized_inputs`

Occurrences: 4

Context: ... def tokenize_and_align_labels(examples):         tokenized_inputs = tokenizer(             examples[text_column_nam...

[View in documentation](run_ner.py_docs.md)

### `tokenizer_name`

Occurrences: 3

Context: ...or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field(         default=None, met...

[View in documentation](run_ner.py_docs.md)

### `tokenizer_name_or_path`

Occurrences: 3

Context: ...ote_code=model_args.trust_remote_code,     )      tokenizer_name_or_path = model_args.tokenizer_name if model_args.tokeniz...

[View in documentation](run_ner.py_docs.md)

### `train_dataset`

Occurrences: 10

Context: ...or("--do_train requires a train dataset")         train_dataset = raw_datasets["train"]         if data_args.max_...

[View in documentation](run_ner.py_docs.md)

### `train_file`

Occurrences: 8

Context: ...et to use (via the datasets library)."}     )     train_file: Optional[str] = field(         default=None, met...

[View in documentation](run_ner.py_docs.md)

### `train_result`

Occurrences: 2

Context: ...nt = training_args.resume_from_checkpoint         train_result = trainer.train(resume_from_checkpoint=checkpoint...

[View in documentation](run_ner.py_docs.md)

### `train_samples`

Occurrences: 1

Context: ...lse len(train_dataset)         )         metrics["train_samples"] = min(max_train_samples, len(train_dataset))   ...

[View in documentation](run_ner.py_docs.md)

### `training_args`

Occurrences: 32

Context: ... # See all possible arguments in src/transformers/training_args.py     # or by passing the --help flag to this sc...

[View in documentation](run_ner.py_docs.md)

### `transformers`

Occurrences: 12

Context: ... License.  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_ner.py_docs.md)

### `transformers.utils`

Occurrences: 6

Context: ...iner,     TrainingArguments,     set_seed, ) from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_ner.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   # Will error if the mini...

[View in documentation](run_ner.py_docs.md)

### `true_labels`

Occurrences: 2

Context: ...bel in zip(predictions, labels)         ]         true_labels = [             [label_list[l] for (p, l) in zip(...

[View in documentation](run_ner.py_docs.md)

### `true_predictions`

Occurrences: 4

Context: ...  # Remove ignored index (special tokens)         true_predictions = [             [label_list[p] for (p, l) in zip(...

[View in documentation](run_ner.py_docs.md)

### `trust_remote_code`

Occurrences: 11

Context: ...uggingface`)."             )         },     )     trust_remote_code: bool = field(         default=False,         met...

[View in documentation](run_ner.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sys from dataclasses import dataclass, field from typing import Optional  import datasets import evaluate ...

[View in documentation](run_ner.py_docs.md)

### `unique_labels`

Occurrences: 4

Context: ...e labels.     def get_label_list(labels):         unique_labels = set()         for label in labels:             ...

[View in documentation](run_ner.py_docs.md)

### `use_fast`

Occurrences: 2

Context: ...      cache_dir=model_args.cache_dir,             use_fast=True,             revision=model_args.model_revis...

[View in documentation](run_ner.py_docs.md)

### `validation_file`

Occurrences: 8

Context: ...ining data file (a csv or JSON file)."}     )     validation_file: Optional[str] = field(         default=None,    ...

[View in documentation](run_ner.py_docs.md)

### `word_ids`

Occurrences: 3

Context: ...umerate(examples[label_column_name]):             word_ids = tokenized_inputs.word_ids(batch_index=i)       ...

[View in documentation](run_ner.py_docs.md)

### `word_idx`

Occurrences: 6

Context: ...= None             label_ids = []             for word_idx in word_ids:                 # Special tokens hav...

[View in documentation](run_ner.py_docs.md)

### `xla_spawn`

Occurrences: 1

Context: ...del_card(**kwargs)   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   if __name__ == "__main__":   ...

[View in documentation](run_ner.py_docs.md)

