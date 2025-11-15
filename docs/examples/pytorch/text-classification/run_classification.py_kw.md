# Keywords: run_classification.py

**File**: `examples/pytorch/text-classification/run_classification.py`
**Keywords extracted**: 151

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...mport transformers from transformers import (     AutoConfig,     AutoModelForSequenceClassification,     Auto...

[View in documentation](run_classification.py_docs.md)

### `AutoModelForSequenceClassification`

Occurrences: 2

Context: ...rs from transformers import (     AutoConfig,     AutoModelForSequenceClassification,     AutoTokenizer,     DataCollatorWithPadding, ...

[View in documentation](run_classification.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...nfig,     AutoModelForSequenceClassification,     AutoTokenizer,     DataCollatorWithPadding,     EvalPrediction,...

[View in documentation](run_classification.py_docs.md)

### `DataCollatorWithPadding`

Occurrences: 3

Context: ...ForSequenceClassification,     AutoTokenizer,     DataCollatorWithPadding,     EvalPrediction,     HfArgumentParser,     Tr...

[View in documentation](run_classification.py_docs.md)

### `DataTrainingArguments`

Occurrences: 2

Context: ... = logging.getLogger(__name__)   @dataclass class DataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](run_classification.py_docs.md)

### `EvalPrediction`

Occurrences: 2

Context: ...  AutoTokenizer,     DataCollatorWithPadding,     EvalPrediction,     HfArgumentParser,     Trainer,     TrainingA...

[View in documentation](run_classification.py_docs.md)

### `HfArgumentParser`

Occurrences: 3

Context: ... DataCollatorWithPadding,     EvalPrediction,     HfArgumentParser,     Trainer,     TrainingArguments,     default_...

[View in documentation](run_classification.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2020 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_classification.py_docs.md)

### `ModelArguments`

Occurrences: 2

Context: ...s `train_file`."             )   @dataclass class ModelArguments:     """     Arguments pertaining to which model/...

[View in documentation](run_classification.py_docs.md)

### `Optional`

Occurrences: 22

Context: ...lasses import dataclass, field from typing import Optional  import datasets import evaluate import numpy as ...

[View in documentation](run_classification.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )      if training_args.should_...

[View in documentation](run_classification.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...rediction,     HfArgumentParser,     Trainer,     TrainingArguments,     default_data_collator,     set_seed, ) from ...

[View in documentation](run_classification.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...sets[split].cast(features)                 except TypeError as error:                     logger.error(      ...

[View in documentation](run_classification.py_docs.md)

### `Value`

Occurrences: 2

Context: ... evaluate import numpy as np from datasets import Value, load_dataset  import transformers from transform...

[View in documentation](run_classification.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...lf.validation_file is None:                 raise ValueError(" training/validation file or a dataset name.")  ...

[View in documentation](run_classification.py_docs.md)

### `__post_init__`

Occurrences: 1

Context: ...a json file containing the test data."})      def __post_init__(self):         if self.dataset_name is None:     ...

[View in documentation](run_classification.py_docs.md)

### `_mp_fn`

Occurrences: 1

Context: ...        trainer.create_model_card(**kwargs)   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   i...

[View in documentation](run_classification.py_docs.md)

### `cache_dir`

Occurrences: 23

Context: ...or path if not the same as model_name"}     )     cache_dir: Optional[str] = field(         default=None,    ...

[View in documentation](run_classification.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...r,     set_seed, ) from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_classification.py_docs.md)

### `class`

Occurrences: 3

Context: ...logger = logging.getLogger(__name__)   @dataclass class DataTrainingArguments:     """     Arguments pert...

[View in documentation](run_classification.py_docs.md)

### `combined_score`

Occurrences: 1

Context: ...)         if len(result) > 1:             result["combined_score"] = np.mean(list(result.values())).item()        ...

[View in documentation](run_classification.py_docs.md)

### `compute_metrics`

Occurrences: 3

Context: ...ou can use --metric_name to overwrite.")      def compute_metrics(p: EvalPrediction):         preds = p.predictions...

[View in documentation](run_classification.py_docs.md)

### `config_name`

Occurrences: 5

Context: ...identifier from huggingface.co/models"}     )     config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_classification.py_docs.md)

### `create_model_card`

Occurrences: 1

Context: ...r.push_to_hub(**kwargs)     else:         trainer.create_model_card(**kwargs)   def _mp_fn(index):     # For xla_spaw...

[View in documentation](run_classification.py_docs.md)

### `data_args`

Occurrences: 60

Context: ...arse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_file(json_file...

[View in documentation](run_classification.py_docs.md)

### `data_collator`

Occurrences: 5

Context: ...ding.     if data_args.pad_to_max_length:         data_collator = default_data_collator     elif training_args.fp...

[View in documentation](run_classification.py_docs.md)

### `data_files`

Occurrences: 8

Context: ...training and evaluation files are needed.         data_files = {"train": data_args.train_file, "validation": d...

[View in documentation](run_classification.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ... import random import sys from dataclasses import dataclass, field from typing import Optional  import datase...

[View in documentation](run_classification.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...t logging import os import random import sys from dataclasses import dataclass, field from typing import Option...

[View in documentation](run_classification.py_docs.md)

### `dataset_config_name`

Occurrences: 2

Context: ...et to use (via the datasets library)."}     )     dataset_config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_classification.py_docs.md)

### `dataset_name`

Occurrences: 4

Context: ...pecify them on     the command line.     """      dataset_name: Optional[str] = field(         default=None, met...

[View in documentation](run_classification.py_docs.md)

### `datasets`

Occurrences: 13

Context: ...ormers.git", #     "accelerate >= 0.12.0", #     "datasets >= 1.8.0", #     "sentencepiece != 0.1.92", #    ...

[View in documentation](run_classification.py_docs.md)

### `default_data_collator`

Occurrences: 2

Context: ...ntParser,     Trainer,     TrainingArguments,     default_data_collator,     set_seed, ) from transformers.utils import c...

[View in documentation](run_classification.py_docs.md)

### `do_eval`

Occurrences: 5

Context: ...t specified, will use the "validation" split when do_eval is enabled'         },     )     test_split_name:...

[View in documentation](run_classification.py_docs.md)

### `do_predict`

Occurrences: 6

Context: ... If not specified, will use the "test" split when do_predict is enabled'         },     )     remove_splits: O...

[View in documentation](run_classification.py_docs.md)

### `do_regression`

Occurrences: 4

Context: ...et to use (via the datasets library)."}     )     do_regression: bool = field(         default=None,         meta...

[View in documentation](run_classification.py_docs.md)

### `do_train`

Occurrences: 8

Context: ...If not specified, will use the "train" split when do_train is enabled'         },     )     validation_split...

[View in documentation](run_classification.py_docs.md)

### `enable_default_handler`

Occurrences: 1

Context: ...rbosity(log_level)     transformers.utils.logging.enable_default_handler()     transformers.utils.logging.enable_explicit_...

[View in documentation](run_classification.py_docs.md)

### `enable_explicit_format`

Occurrences: 1

Context: ..._default_handler()     transformers.utils.logging.enable_explicit_format()      # Log on each process the small summary:  ...

[View in documentation](run_classification.py_docs.md)

### `eval_dataset`

Occurrences: 11

Context: ...to test dataset for validation.")                 eval_dataset = raw_datasets["test"]         else:             ...

[View in documentation](run_classification.py_docs.md)

### `eval_samples`

Occurrences: 1

Context: ... not None else len(eval_dataset)         metrics["eval_samples"] = min(max_eval_samples, len(eval_dataset))     ...

[View in documentation](run_classification.py_docs.md)

### `evaluate`

Occurrences: 8

Context: ...", #     "protobuf", #     "torch >= 1.3", #     "evaluate", # ] # ///  """Finetuning the library models for...

[View in documentation](run_classification.py_docs.md)

### `finetuned_from`

Occurrences: 1

Context: ...s saved at {output_predict_file}")     kwargs = {"finetuned_from": model_args.model_name_or_path, "tasks": "text-c...

[View in documentation](run_classification.py_docs.md)

### `finetuning_task`

Occurrences: 1

Context: ...e_or_path,         num_labels=num_labels,         finetuning_task="text-classification",         cache_dir=model_ar...

[View in documentation](run_classification.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...and tokenizer     # In distributed training, the .from_pretrained methods guarantee that only one local process can...

[View in documentation](run_classification.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...d(         model_args.model_name_or_path,         from_tf=bool(".ckpt" in model_args.model_name_or_path),  ...

[View in documentation](run_classification.py_docs.md)

### `get_label_list`

Occurrences: 3

Context: ...ose head dimensions are different."},     )   def get_label_list(raw_dataset, split="train") -> list[str]:     """...

[View in documentation](run_classification.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...t_verbosity_info()      log_level = training_args.get_process_log_level()     logger.setLevel(log_level)     datasets.uti...

[View in documentation](run_classification.py_docs.md)

### `huggingface`

Occurrences: 6

Context: ... = [ #     "transformers @ git+https://github.com/huggingface/transformers.git", #     "accelerate >= 0.12.0", ...

[View in documentation](run_classification.py_docs.md)

### `huggingface.co`

Occurrences: 3

Context: ...Path to pretrained model or model identifier from huggingface.co/models"}     )     config_name: Optional[str] = f...

[View in documentation](run_classification.py_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 3

Context: ...ocal machine."             )         },     )     ignore_mismatched_sizes: bool = field(         default=False,         met...

[View in documentation](run_classification.py_docs.md)

### `into`

Occurrences: 3

Context: ...ing `HfArgumentParser` we can turn this class     into argparse arguments to be able to specify them on ...

[View in documentation](run_classification.py_docs.md)

### `is_multi_label`

Occurrences: 9

Context: ...e         else data_args.do_regression     )      is_multi_label = False     if is_regression:         label_list ...

[View in documentation](run_classification.py_docs.md)

### `is_regression`

Occurrences: 9

Context: ...here, don't hesitate to tweak to your needs.      is_regression = (         raw_datasets["train"].features["label...

[View in documentation](run_classification.py_docs.md)

### `is_world_process_zero`

Occurrences: 1

Context: ...ut_dir, "predict_results.txt")         if trainer.is_world_process_zero():             with open(output_predict_file, "w"...

[View in documentation](run_classification.py_docs.md)

### `json_file`

Occurrences: 1

Context: ...data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:         m...

[View in documentation](run_classification.py_docs.md)

### `label_column_name`

Occurrences: 4

Context: ...lumns should be separated by commas."},     )     label_column_name: Optional[str] = field(         default=None,    ...

[View in documentation](run_classification.py_docs.md)

### `label_ids`

Occurrences: 3

Context: ... = metric.compute(predictions=preds, references=p.label_ids)         elif is_multi_label:             preds =...

[View in documentation](run_classification.py_docs.md)

### `label_list`

Occurrences: 18

Context: ...ce(raw_dataset[split]["label"][0], list):         label_list = [label for sample in raw_dataset[split]["label"...

[View in documentation](run_classification.py_docs.md)

### `label_to_id`

Occurrences: 10

Context: ...s_regression:  # classification, training         label_to_id = {v: i for i, v in enumerate(label_list)}       ...

[View in documentation](run_classification.py_docs.md)

### `load_dataset`

Occurrences: 5

Context: ...te import numpy as np from datasets import Value, load_dataset  import transformers from transformers import (  ...

[View in documentation](run_classification.py_docs.md)

### `load_from_cache_file`

Occurrences: 1

Context: ...=data_args.preprocessing_num_workers,             load_from_cache_file=not data_args.overwrite_cache,             desc="...

[View in documentation](run_classification.py_docs.md)

### `loading_datasets`

Occurrences: 1

Context: ...set at     # https://huggingface.co/docs/datasets/loading_datasets.      if data_args.remove_splits is not None:    ...

[View in documentation](run_classification.py_docs.md)

### `local`

Occurrences: 7

Context: ...s it will execute code present on the Hub on your local machine."             )         },     )     igno...

[View in documentation](run_classification.py_docs.md)

### `local_process_index`

Occurrences: 1

Context: ...r.warning(         f"Process rank: {training_args.local_process_index}, device: {training_args.device}, n_gpu: {trainin...

[View in documentation](run_classification.py_docs.md)

### `log_level`

Occurrences: 5

Context: ...hould_log:         # The default of training_args.log_level is passive, so we set log level at info here to h...

[View in documentation](run_classification.py_docs.md)

### `log_metrics`

Occurrences: 2

Context: ...the tokenizer too for easy upload         trainer.log_metrics("train", metrics)         trainer.save_metrics("t...

[View in documentation](run_classification.py_docs.md)

### `logging`

Occurrences: 10

Context: .... Pointers for this are left as comments.  import logging import os import random import sys from dataclass...

[View in documentation](run_classification.py_docs.md)

### `main_process_first`

Occurrences: 1

Context: ...peline on all the datasets     with training_args.main_process_first(desc="dataset map pre-processing"):         raw_d...

[View in documentation](run_classification.py_docs.md)

### `max_eval_samples`

Occurrences: 9

Context: ...value if set."             )         },     )     max_eval_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_classification.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...f data_args.pad_to_max_length:         padding = "max_length"     else:         # We will pad later, dynamical...

[View in documentation](run_classification.py_docs.md)

### `max_predict_samples`

Occurrences: 5

Context: ...value if set."             )         },     )     max_predict_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_classification.py_docs.md)

### `max_seq_length`

Occurrences: 9

Context: ...fication task'             )         },     )     max_seq_length: int = field(         default=128,         metada...

[View in documentation](run_classification.py_docs.md)

### `max_train_samples`

Occurrences: 9

Context: ...be used to shuffle the train dataset."}     )     max_train_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_classification.py_docs.md)

### `metric_key_prefix`

Occurrences: 1

Context: ...   predictions = trainer.predict(predict_dataset, metric_key_prefix="predict").predictions         if is_regression: ...

[View in documentation](run_classification.py_docs.md)

### `metric_name`

Occurrences: 8

Context: ...value if set."             )         },     )     metric_name: Optional[str] = field(default=None, metadata={"h...

[View in documentation](run_classification.py_docs.md)

### `model_args`

Occurrences: 37

Context: ...   # let's parse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_fil...

[View in documentation](run_classification.py_docs.md)

### `model_max_length`

Occurrences: 4

Context: ...None      if data_args.max_seq_length > tokenizer.model_max_length:         logger.warning(             f"The max_se...

[View in documentation](run_classification.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...Pretrained config name or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field...

[View in documentation](run_classification.py_docs.md)

### `model_name_or_path`

Occurrences: 6

Context: ...izer we are going to fine-tune from.     """      model_name_or_path: str = field(         metadata={"help": "Path to ...

[View in documentation](run_classification.py_docs.md)

### `model_revision`

Occurrences: 4

Context: ...d by the tokenizers library) or not."},     )     model_revision: str = field(         default="main",         met...

[View in documentation](run_classification.py_docs.md)

### `multi`

Occurrences: 12

Context: ...cified, will use the "sentence" column for single/multi-label classification task.'             )        ...

[View in documentation](run_classification.py_docs.md)

### `multi_label_classification`

Occurrences: 1

Context: ...if is_multi_label:         config.problem_type = "multi_label_classification"         logger.info("setting problem type to mul...

[View in documentation](run_classification.py_docs.md)

### `multi_labels_to_ids`

Occurrences: 2

Context: ..._seq_length, tokenizer.model_max_length)      def multi_labels_to_ids(labels: list[str]) -> list[float]:         ids = ...

[View in documentation](run_classification.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}, "         + f"distributed...

[View in documentation](run_classification.py_docs.md)

### `num_labels`

Occurrences: 5

Context: ... is_regression:         label_list = None         num_labels = 1         # regression requires float as label ...

[View in documentation](run_classification.py_docs.md)

### `num_proc`

Occurrences: 1

Context: ...s_function,             batched=True,             num_proc=data_args.preprocessing_num_workers,             ...

[View in documentation](run_classification.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... Optional  import datasets import evaluate import numpy as np from datasets import Value, load_dataset  i...

[View in documentation](run_classification.py_docs.md)

### `output_dir`

Occurrences: 1

Context: ... output_predict_file = os.path.join(training_args.output_dir, "predict_results.txt")         if trainer.is_wor...

[View in documentation](run_classification.py_docs.md)

### `output_predict_file`

Occurrences: 3

Context: ...dictions = np.argmax(predictions, axis=1)         output_predict_file = os.path.join(training_args.output_dir, "predict...

[View in documentation](run_classification.py_docs.md)

### `overwrite_cache`

Occurrences: 2

Context: ...cesses to use for the preprocessing."},     )     overwrite_cache: bool = field(         default=False, metadata={"...

[View in documentation](run_classification.py_docs.md)

### `pad_to_max_length`

Occurrences: 3

Context: ... cached preprocessed datasets or not."}     )     pad_to_max_length: bool = field(         default=True,         meta...

[View in documentation](run_classification.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 1

Context: ...ata_collator = DataCollatorWithPadding(tokenizer, pad_to_multiple_of=8)     else:         data_collator = None      # ...

[View in documentation](run_classification.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ...         + f"distributed training: {training_args.parallel_mode.value == 'distributed'}, 16-bits training: {train...

[View in documentation](run_classification.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_args_into_dataclasses()      # Setup logging     logging.basicConfig(  ...

[View in documentation](run_classification.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:...

[View in documentation](run_classification.py_docs.md)

### `predict_dataset`

Occurrences: 8

Context: ...r("--do_predict requires a test dataset")         predict_dataset = raw_datasets["test"]         # remove label col...

[View in documentation](run_classification.py_docs.md)

### `predict_results`

Occurrences: 1

Context: ...ct_file = os.path.join(training_args.output_dir, "predict_results.txt")         if trainer.is_world_process_zero():...

[View in documentation](run_classification.py_docs.md)

### `preprocess_function`

Occurrences: 2

Context: ...l_to_id[label]] = 1.0         return ids      def preprocess_function(examples):         if data_args.text_column_names...

[View in documentation](run_classification.py_docs.md)

### `preprocess_logits_for_metrics`

Occurrences: 1

Context: ... is not applied.             # You can also pass `preprocess_logits_for_metrics=lambda logits, labels: nn.functional.sigmoid(logi...

[View in documentation](run_classification.py_docs.md)

### `preprocessing_num_workers`

Occurrences: 2

Context: ...ll be padded."             )         },     )     preprocessing_num_workers: Optional[int] = field(         default=None,    ...

[View in documentation](run_classification.py_docs.md)

### `problem_type`

Occurrences: 3

Context: ...code,     )      if is_regression:         config.problem_type = "regression"         logger.info("setting probl...

[View in documentation](run_classification.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...         compute_metrics=compute_metrics,         processing_class=tokenizer,         data_collator=data_collator,  ...

[View in documentation](run_classification.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...ks": "text-classification"}      if training_args.push_to_hub:         trainer.push_to_hub(**kwargs)     else: ...

[View in documentation](run_classification.py_docs.md)

### `random`

Occurrences: 3

Context: ...eft as comments.  import logging import os import random import sys from dataclasses import dataclass, fie...

[View in documentation](run_classification.py_docs.md)

### `raw_dataset`

Occurrences: 4

Context: ...ions are different."},     )   def get_label_list(raw_dataset, split="train") -> list[str]:     """Get the list...

[View in documentation](run_classification.py_docs.md)

### `raw_datasets`

Occurrences: 44

Context: ...ading and loading a dataset from the hub.         raw_datasets = load_dataset(             data_args.dataset_nam...

[View in documentation](run_classification.py_docs.md)

### `remove_columns`

Occurrences: 5

Context: ...plits should be separated by commas."},     )     remove_columns: Optional[str] = field(         default=None,    ...

[View in documentation](run_classification.py_docs.md)

### `remove_splits`

Occurrences: 3

Context: ... when do_predict is enabled'         },     )     remove_splits: Optional[str] = field(         default=None,    ...

[View in documentation](run_classification.py_docs.md)

### `rename_column`

Occurrences: 1

Context: ...            raw_datasets[key] = raw_datasets[key].rename_column(data_args.label_column_name, "label")      # Tryi...

[View in documentation](run_classification.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   # Will error if the minimal version of Transfor...

[View in documentation](run_classification.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 3

Context: ...       checkpoint = None         if training_args.resume_from_checkpoint is not None:             checkpoint = training_ar...

[View in documentation](run_classification.py_docs.md)

### `save_metrics`

Occurrences: 2

Context: ...ner.log_metrics("train", metrics)         trainer.save_metrics("train", metrics)         trainer.save_state()   ...

[View in documentation](run_classification.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...rain_samples, len(train_dataset))         trainer.save_model()  # Saves the tokenizer too for easy upload     ...

[View in documentation](run_classification.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...er.save_metrics("train", metrics)         trainer.save_state()      # Evaluation     if training_args.do_eval:...

[View in documentation](run_classification.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...TrainingArguments,     default_data_collator,     set_seed, ) from transformers.utils import check_min_versi...

[View in documentation](run_classification.py_docs.md)

### `set_verbosity`

Occurrences: 2

Context: ...er.setLevel(log_level)     datasets.utils.logging.set_verbosity(log_level)     transformers.utils.logging.set_ver...

[View in documentation](run_classification.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... that default.         transformers.utils.logging.set_verbosity_info()      log_level = training_args.get_process_log_...

[View in documentation](run_classification.py_docs.md)

### `should_log`

Occurrences: 1

Context: ...Handler(sys.stdout)],     )      if training_args.should_log:         # The default of training_args.log_level...

[View in documentation](run_classification.py_docs.md)

### `shuffle_seed`

Occurrences: 2

Context: ... to shuffle the train dataset or not."}     )     shuffle_seed: int = field(         default=42, metadata={"help...

[View in documentation](run_classification.py_docs.md)

### `shuffle_train_dataset`

Occurrences: 2

Context: ...in the batch."             )         },     )     shuffle_train_dataset: bool = field(         default=False, metadata={"...

[View in documentation](run_classification.py_docs.md)

### `single_label_classification`

Occurrences: 1

Context: ...cation")     else:         config.problem_type = "single_label_classification"         logger.info("setting problem type to sin...

[View in documentation](run_classification.py_docs.md)

### `split`

Occurrences: 40

Context: ...data={             "help": 'The name of the train split in the input dataset. If not specified, will use ...

[View in documentation](run_classification.py_docs.md)

### `test_extension`

Occurrences: 2

Context: ...ta_args.train_file.split(".")[-1]                 test_extension = data_args.test_file.split(".")[-1]             ...

[View in documentation](run_classification.py_docs.md)

### `test_file`

Occurrences: 6

Context: ... file containing the validation data."}     )     test_file: Optional[str] = field(default=None, metadata={"h...

[View in documentation](run_classification.py_docs.md)

### `test_matched`

Occurrences: 1

Context: ...s:             if "test" not in raw_datasets and "test_matched" not in raw_datasets:                 raise Value...

[View in documentation](run_classification.py_docs.md)

### `test_split_name`

Occurrences: 5

Context: ...lit when do_eval is enabled'         },     )     test_split_name: Optional[str] = field(         default=None,    ...

[View in documentation](run_classification.py_docs.md)

### `text_column_delimiter`

Occurrences: 2

Context: ...ication task.'             )         },     )     text_column_delimiter: Optional[str] = field(         default=" ", meta...

[View in documentation](run_classification.py_docs.md)

### `text_column_names`

Occurrences: 6

Context: ... inferred from the dataset."         },     )     text_column_names: Optional[str] = field(         default=None,    ...

[View in documentation](run_classification.py_docs.md)

### `tokenizer_name`

Occurrences: 3

Context: ...or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field(         default=None, met...

[View in documentation](run_classification.py_docs.md)

### `train_dataset`

Occurrences: 12

Context: ...r("--do_train requires a train dataset.")         train_dataset = raw_datasets["train"]         if data_args.shuf...

[View in documentation](run_classification.py_docs.md)

### `train_extension`

Occurrences: 5

Context: ...validation file or a dataset name.")              train_extension = self.train_file.split(".")[-1]             asse...

[View in documentation](run_classification.py_docs.md)

### `train_file`

Occurrences: 9

Context: ..."help": "The metric to use for evaluation."})     train_file: Optional[str] = field(         default=None, met...

[View in documentation](run_classification.py_docs.md)

### `train_result`

Occurrences: 2

Context: ...nt = training_args.resume_from_checkpoint         train_result = trainer.train(resume_from_checkpoint=checkpoint...

[View in documentation](run_classification.py_docs.md)

### `train_samples`

Occurrences: 1

Context: ...lse len(train_dataset)         )         metrics["train_samples"] = min(max_train_samples, len(train_dataset))   ...

[View in documentation](run_classification.py_docs.md)

### `train_split_name`

Occurrences: 5

Context: ... text columns into a single sentence."}     )     train_split_name: Optional[str] = field(         default=None,    ...

[View in documentation](run_classification.py_docs.md)

### `training_args`

Occurrences: 31

Context: ... # See all possible arguments in src/transformers/training_args.py     # or by passing the --help flag to this sc...

[View in documentation](run_classification.py_docs.md)

### `transformers`

Occurrences: 11

Context: ... License.  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_classification.py_docs.md)

### `transformers.utils`

Occurrences: 6

Context: ...,     default_data_collator,     set_seed, ) from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_classification.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   # Will error if the mini...

[View in documentation](run_classification.py_docs.md)

### `trust_remote_code`

Occurrences: 9

Context: ...uggingface`)."             )         },     )     trust_remote_code: bool = field(         default=False,         met...

[View in documentation](run_classification.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sys from dataclasses import dataclass, field from typing import Optional  import datasets import evaluate ...

[View in documentation](run_classification.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...,         cache_dir=model_args.cache_dir,         use_fast=model_args.use_fast_tokenizer,         revision=m...

[View in documentation](run_classification.py_docs.md)

### `use_fast_tokenizer`

Occurrences: 2

Context: ...odels downloaded from huggingface.co"},     )     use_fast_tokenizer: bool = field(         default=True,         meta...

[View in documentation](run_classification.py_docs.md)

### `val_or_test_labels`

Occurrences: 2

Context: ...        if split in raw_datasets:                 val_or_test_labels = get_label_list(raw_datasets, split=split)      ...

[View in documentation](run_classification.py_docs.md)

### `validation_extension`

Occurrences: 2

Context: ...ile` should be a csv or a json file."             validation_extension = self.validation_file.split(".")[-1]            ...

[View in documentation](run_classification.py_docs.md)

### `validation_file`

Occurrences: 5

Context: ...on file containing the training data."}     )     validation_file: Optional[str] = field(         default=None, met...

[View in documentation](run_classification.py_docs.md)

### `validation_matched`

Occurrences: 1

Context: ...         if "validation" not in raw_datasets and "validation_matched" not in raw_datasets:             if "test" not i...

[View in documentation](run_classification.py_docs.md)

### `validation_split_name`

Occurrences: 5

Context: ...it when do_train is enabled'         },     )     validation_split_name: Optional[str] = field(         default=None,    ...

[View in documentation](run_classification.py_docs.md)

### `xla_spawn`

Occurrences: 1

Context: ...del_card(**kwargs)   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   if __name__ == "__main__":   ...

[View in documentation](run_classification.py_docs.md)

### `your`

Occurrences: 7

Context: ...ification.""" # You can also adapt this script on your own text classification task. Pointers for this a...

[View in documentation](run_classification.py_docs.md)

