# Keywords: run_glue.py

**File**: `examples/pytorch/text-classification/run_glue.py`
**Keywords extracted**: 144

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...mport transformers from transformers import (     AutoConfig,     AutoModelForSequenceClassification,     Auto...

[View in documentation](run_glue.py_docs.md)

### `AutoModelForSequenceClassification`

Occurrences: 2

Context: ...rs from transformers import (     AutoConfig,     AutoModelForSequenceClassification,     AutoTokenizer,     DataCollatorWithPadding, ...

[View in documentation](run_glue.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...nfig,     AutoModelForSequenceClassification,     AutoTokenizer,     DataCollatorWithPadding,     EvalPrediction,...

[View in documentation](run_glue.py_docs.md)

### `Counter`

Occurrences: 2

Context: ... import random import sys from collections import Counter from dataclasses import dataclass, field from typ...

[View in documentation](run_glue.py_docs.md)

### `DataCollatorWithPadding`

Occurrences: 3

Context: ...ForSequenceClassification,     AutoTokenizer,     DataCollatorWithPadding,     EvalPrediction,     HfArgumentParser,     Pr...

[View in documentation](run_glue.py_docs.md)

### `DataTrainingArguments`

Occurrences: 2

Context: ... = logging.getLogger(__name__)   @dataclass class DataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](run_glue.py_docs.md)

### `EvalPrediction`

Occurrences: 3

Context: ...  AutoTokenizer,     DataCollatorWithPadding,     EvalPrediction,     HfArgumentParser,     PreTrainedConfig,     ...

[View in documentation](run_glue.py_docs.md)

### `HfArgumentParser`

Occurrences: 3

Context: ... DataCollatorWithPadding,     EvalPrediction,     HfArgumentParser,     PreTrainedConfig,     Trainer,     TrainingA...

[View in documentation](run_glue.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2020 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_glue.py_docs.md)

### `ModelArguments`

Occurrences: 2

Context: ...s `train_file`."             )   @dataclass class ModelArguments:     """     Arguments pertaining to which model/...

[View in documentation](run_glue.py_docs.md)

### `Optional`

Occurrences: 13

Context: ...lasses import dataclass, field from typing import Optional  import datasets import evaluate import numpy as ...

[View in documentation](run_glue.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...ng,     EvalPrediction,     HfArgumentParser,     PreTrainedConfig,     Trainer,     TrainingArguments,     default_...

[View in documentation](run_glue.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )      if training_args.should_...

[View in documentation](run_glue.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...entParser,     PreTrainedConfig,     Trainer,     TrainingArguments,     default_data_collator,     set_seed, ) from ...

[View in documentation](run_glue.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...k_name not in task_to_keys:                 raise ValueError("Unknown task, you should pick one in " + ",".joi...

[View in documentation](run_glue.py_docs.md)

### `__post_init__`

Occurrences: 1

Context: ...a json file containing the test data."})      def __post_init__(self):         if self.task_name is not None:    ...

[View in documentation](run_glue.py_docs.md)

### `_mp_fn`

Occurrences: 1

Context: ...        trainer.create_model_card(**kwargs)   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   i...

[View in documentation](run_glue.py_docs.md)

### `cache_dir`

Occurrences: 21

Context: ...or path if not the same as model_name"}     )     cache_dir: Optional[str] = field(         default=None,    ...

[View in documentation](run_glue.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...r,     set_seed, ) from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_glue.py_docs.md)

### `class`

Occurrences: 3

Context: ...logger = logging.getLogger(__name__)   @dataclass class DataTrainingArguments:     """     Arguments pert...

[View in documentation](run_glue.py_docs.md)

### `collections`

Occurrences: 1

Context: ...t logging import os import random import sys from collections import Counter from dataclasses import dataclass,...

[View in documentation](run_glue.py_docs.md)

### `column_names`

Occurrences: 1

Context: ...n_names = [name for name in raw_datasets["train"].column_names if name != "label"]         if "sentence1" in non...

[View in documentation](run_glue.py_docs.md)

### `combined_score`

Occurrences: 1

Context: ...)         if len(result) > 1:             result["combined_score"] = np.mean(list(result.values())).item()        ...

[View in documentation](run_glue.py_docs.md)

### `compute_metrics`

Occurrences: 4

Context: ...args.cache_dir)      # You can define your custom compute_metrics function. It takes an `EvalPrediction` object (a ...

[View in documentation](run_glue.py_docs.md)

### `config_name`

Occurrences: 3

Context: ...identifier from huggingface.co/models"}     )     config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_glue.py_docs.md)

### `create_model_card`

Occurrences: 1

Context: ...r.push_to_hub(**kwargs)     else:         trainer.create_model_card(**kwargs)   def _mp_fn(index):     # For xla_spaw...

[View in documentation](run_glue.py_docs.md)

### `data_args`

Occurrences: 53

Context: ...arse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_file(json_file...

[View in documentation](run_glue.py_docs.md)

### `data_collator`

Occurrences: 5

Context: ...ding.     if data_args.pad_to_max_length:         data_collator = default_data_collator     elif training_args.fp...

[View in documentation](run_glue.py_docs.md)

### `data_files`

Occurrences: 8

Context: ...training and evaluation files are needed.         data_files = {"train": data_args.train_file, "validation": d...

[View in documentation](run_glue.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...ollections import Counter from dataclasses import dataclass, field from typing import Optional  import datase...

[View in documentation](run_glue.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...m import sys from collections import Counter from dataclasses import dataclass, field from typing import Option...

[View in documentation](run_glue.py_docs.md)

### `dataset_args`

Occurrences: 1

Context: ...  kwargs["dataset_tags"] = "glue"         kwargs["dataset_args"] = data_args.task_name         kwargs["dataset"]...

[View in documentation](run_glue.py_docs.md)

### `dataset_config_name`

Occurrences: 2

Context: ...et to use (via the datasets library)."}     )     dataset_config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_glue.py_docs.md)

### `dataset_name`

Occurrences: 4

Context: ...n: " + ", ".join(task_to_keys.keys())},     )     dataset_name: Optional[str] = field(         default=None, met...

[View in documentation](run_glue.py_docs.md)

### `dataset_tags`

Occurrences: 1

Context: ...        kwargs["language"] = "en"         kwargs["dataset_tags"] = "glue"         kwargs["dataset_args"] = data_...

[View in documentation](run_glue.py_docs.md)

### `datasets`

Occurrences: 14

Context: ...ormers.git", #     "accelerate >= 0.12.0", #     "datasets >= 1.8.0", #     "sentencepiece != 0.1.92", #    ...

[View in documentation](run_glue.py_docs.md)

### `default_data_collator`

Occurrences: 2

Context: ...edConfig,     Trainer,     TrainingArguments,     default_data_collator,     set_seed, ) from transformers.utils import c...

[View in documentation](run_glue.py_docs.md)

### `do_eval`

Occurrences: 4

Context: ...ion(train_dataset, "train")      if training_args.do_eval:         if "validation" not in raw_datasets and ...

[View in documentation](run_glue.py_docs.md)

### `do_predict`

Occurrences: 6

Context: ...SON test file (see below)         # when you use `do_predict` without specifying a GLUE benchmark task.       ...

[View in documentation](run_glue.py_docs.md)

### `do_train`

Occurrences: 5

Context: ...nt} ({count / total:.2%})")      if training_args.do_train:         if "train" not in raw_datasets:         ...

[View in documentation](run_glue.py_docs.md)

### `enable_default_handler`

Occurrences: 1

Context: ...rbosity(log_level)     transformers.utils.logging.enable_default_handler()     transformers.utils.logging.enable_explicit_...

[View in documentation](run_glue.py_docs.md)

### `enable_explicit_format`

Occurrences: 1

Context: ..._default_handler()     transformers.utils.logging.enable_explicit_format()      # Log on each process the small summary:  ...

[View in documentation](run_glue.py_docs.md)

### `eval_dataset`

Occurrences: 13

Context: ...--do_eval requires a validation dataset")         eval_dataset = raw_datasets["validation_matched" if data_args....

[View in documentation](run_glue.py_docs.md)

### `eval_datasets`

Occurrences: 3

Context: ...ed)         tasks = [data_args.task_name]         eval_datasets = [eval_dataset]         if data_args.task_name =...

[View in documentation](run_glue.py_docs.md)

### `eval_do_concat_batches`

Occurrences: 1

Context: ...labels = p.label_ids         if not training_args.eval_do_concat_batches:             preds = np.concatenate(preds, axis=0...

[View in documentation](run_glue.py_docs.md)

### `eval_samples`

Occurrences: 1

Context: ...(eval_dataset)             )             metrics["eval_samples"] = min(max_eval_samples, len(eval_dataset))     ...

[View in documentation](run_glue.py_docs.md)

### `evaluate`

Occurrences: 6

Context: ...", #     "protobuf", #     "torch >= 1.3", #     "evaluate", # ] # ///  """Finetuning the library models for...

[View in documentation](run_glue.py_docs.md)

### `finetuned_from`

Occurrences: 1

Context: ...riter.write(f"{index}\t{item}\n")      kwargs = {"finetuned_from": model_args.model_name_or_path, "tasks": "text-c...

[View in documentation](run_glue.py_docs.md)

### `finetuning_task`

Occurrences: 1

Context: ...e_or_path,         num_labels=num_labels,         finetuning_task=data_args.task_name,         cache_dir=model_args...

[View in documentation](run_glue.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...kenizer     #     # In distributed training, the .from_pretrained methods guarantee that only one local process can...

[View in documentation](run_glue.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...d(         model_args.model_name_or_path,         from_tf=bool(".ckpt" in model_args.model_name_or_path),  ...

[View in documentation](run_glue.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...t_verbosity_info()      log_level = training_args.get_process_log_level()     logger.setLevel(log_level)     datasets.uti...

[View in documentation](run_glue.py_docs.md)

### `huggingface.co`

Occurrences: 4

Context: ...Path to pretrained model or model identifier from huggingface.co/models"}     )     config_name: Optional[str] = f...

[View in documentation](run_glue.py_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 3

Context: ...ocal machine."             )         },     )     ignore_mismatched_sizes: bool = field(         default=False,         met...

[View in documentation](run_glue.py_docs.md)

### `into`

Occurrences: 1

Context: ...ing `HfArgumentParser` we can turn this class     into argparse arguments to be able to specify them on ...

[View in documentation](run_glue.py_docs.md)

### `is_regression`

Occurrences: 11

Context: ...s     if data_args.task_name is not None:         is_regression = data_args.task_name == "stsb"         if not is...

[View in documentation](run_glue.py_docs.md)

### `is_world_process_zero`

Occurrences: 1

Context: ...edict_results_{task}.txt")             if trainer.is_world_process_zero():                 with open(output_predict_file,...

[View in documentation](run_glue.py_docs.md)

### `json_file`

Occurrences: 1

Context: ...data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:         m...

[View in documentation](run_glue.py_docs.md)

### `label_counts`

Occurrences: 3

Context: ..._class_distribution(dataset, split_name):         label_counts = Counter(dataset["label"])         total = sum(l...

[View in documentation](run_glue.py_docs.md)

### `label_ids`

Occurrences: 3

Context: ...object (a namedtuple with a     # predictions and label_ids field) and has to return a dictionary string to f...

[View in documentation](run_glue.py_docs.md)

### `label_list`

Occurrences: 11

Context: ... "stsb"         if not is_regression:             label_list = raw_datasets["train"].features["label"].names  ...

[View in documentation](run_glue.py_docs.md)

### `label_name_to_id`

Occurrences: 4

Context: ...ave all caps in their config, some don't.         label_name_to_id = {k.lower(): v for k, v in model.config.label2id...

[View in documentation](run_glue.py_docs.md)

### `label_to_id`

Occurrences: 7

Context: ...bels to use, so let's make sure we do use it.     label_to_id = None     if (         model.config.label2id != ...

[View in documentation](run_glue.py_docs.md)

### `load_dataset`

Occurrences: 6

Context: ... evaluate import numpy as np from datasets import load_dataset  import transformers from transformers import (  ...

[View in documentation](run_glue.py_docs.md)

### `load_from_cache_file`

Occurrences: 1

Context: ...s_function,             batched=True,             load_from_cache_file=not data_args.overwrite_cache,             desc="...

[View in documentation](run_glue.py_docs.md)

### `loading_datasets`

Occurrences: 1

Context: ...set at     # https://huggingface.co/docs/datasets/loading_datasets.      # Labels     if data_args.task_name is not ...

[View in documentation](run_glue.py_docs.md)

### `local`

Occurrences: 7

Context: ...s it will execute code present on the Hub on your local machine."             )         },     )     igno...

[View in documentation](run_glue.py_docs.md)

### `local_process_index`

Occurrences: 1

Context: ...r.warning(         f"Process rank: {training_args.local_process_index}, device: {training_args.device}, n_gpu: {trainin...

[View in documentation](run_glue.py_docs.md)

### `log_level`

Occurrences: 5

Context: ...hould_log:         # The default of training_args.log_level is passive, so we set log level at info here to h...

[View in documentation](run_glue.py_docs.md)

### `log_metrics`

Occurrences: 2

Context: ...he tokenizer too for easy upload          trainer.log_metrics("train", metrics)         trainer.save_metrics("t...

[View in documentation](run_glue.py_docs.md)

### `logging`

Occurrences: 10

Context: .... Pointers for this are left as comments.  import logging import os import random import sys from collectio...

[View in documentation](run_glue.py_docs.md)

### `main_classes`

Occurrences: 1

Context: ...://huggingface.co/docs/datasets/package_reference/main_classes#datasets.Dataset.unique             label_list = ...

[View in documentation](run_glue.py_docs.md)

### `main_process_first`

Occurrences: 1

Context: ..."]]         return result      with training_args.main_process_first(desc="dataset map pre-processing"):         raw_d...

[View in documentation](run_glue.py_docs.md)

### `max_eval_samples`

Occurrences: 13

Context: ...value if set."             )         },     )     max_eval_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_glue.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...f data_args.pad_to_max_length:         padding = "max_length"     else:         # We will pad later, dynamical...

[View in documentation](run_glue.py_docs.md)

### `max_predict_samples`

Occurrences: 5

Context: ...value if set."             )         },     )     max_predict_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_glue.py_docs.md)

### `max_seq_length`

Occurrences: 9

Context: ...et to use (via the datasets library)."}     )     max_seq_length: int = field(         default=128,         metada...

[View in documentation](run_glue.py_docs.md)

### `max_train_samples`

Occurrences: 9

Context: ...in the batch."             )         },     )     max_train_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_glue.py_docs.md)

### `metric_key_prefix`

Occurrences: 1

Context: ...   predictions = trainer.predict(predict_dataset, metric_key_prefix="predict").predictions             predictions = ...

[View in documentation](run_glue.py_docs.md)

### `model_args`

Occurrences: 37

Context: ...   # let's parse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_fil...

[View in documentation](run_glue.py_docs.md)

### `model_max_length`

Occurrences: 4

Context: ...s()}      if data_args.max_seq_length > tokenizer.model_max_length:         logger.warning(             f"The max_se...

[View in documentation](run_glue.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...Pretrained config name or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field...

[View in documentation](run_glue.py_docs.md)

### `model_name_or_path`

Occurrences: 6

Context: ...izer we are going to fine-tune from.     """      model_name_or_path: str = field(         metadata={"help": "Path to ...

[View in documentation](run_glue.py_docs.md)

### `model_revision`

Occurrences: 4

Context: ...d by the tokenizers library) or not."},     )     model_revision: str = field(         default="main",         met...

[View in documentation](run_glue.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}, "         + f"distributed...

[View in documentation](run_glue.py_docs.md)

### `non_label_column_names`

Occurrences: 6

Context: ...don't hesitate to tweak to your use case.         non_label_column_names = [name for name in raw_datasets["train"].column_...

[View in documentation](run_glue.py_docs.md)

### `num_labels`

Occurrences: 9

Context: ...sets["train"].features["label"].names             num_labels = len(label_list)         else:             num_l...

[View in documentation](run_glue.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... Optional  import datasets import evaluate import numpy as np from datasets import load_dataset  import t...

[View in documentation](run_glue.py_docs.md)

### `output_dir`

Occurrences: 1

Context: ... output_predict_file = os.path.join(training_args.output_dir, f"predict_results_{task}.txt")             if tr...

[View in documentation](run_glue.py_docs.md)

### `output_predict_file`

Occurrences: 2

Context: ... else np.argmax(predictions, axis=1)              output_predict_file = os.path.join(training_args.output_dir, f"predic...

[View in documentation](run_glue.py_docs.md)

### `overwrite_cache`

Occurrences: 2

Context: ...ll be padded."             )         },     )     overwrite_cache: bool = field(         default=False, metadata={"...

[View in documentation](run_glue.py_docs.md)

### `package_reference`

Occurrences: 1

Context: ...           # https://huggingface.co/docs/datasets/package_reference/main_classes#datasets.Dataset.unique             ...

[View in documentation](run_glue.py_docs.md)

### `pad_to_max_length`

Occurrences: 3

Context: ... cached preprocessed datasets or not."}     )     pad_to_max_length: bool = field(         default=True,         meta...

[View in documentation](run_glue.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 1

Context: ...ata_collator = DataCollatorWithPadding(tokenizer, pad_to_multiple_of=8)     else:         data_collator = None      # ...

[View in documentation](run_glue.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ...         + f"distributed training: {training_args.parallel_mode.value == 'distributed'}, 16-bits training: {train...

[View in documentation](run_glue.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_args_into_dataclasses()      # Setup logging     logging.basicConfig(  ...

[View in documentation](run_glue.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:...

[View in documentation](run_glue.py_docs.md)

### `predict_dataset`

Occurrences: 10

Context: ...r("--do_predict requires a test dataset")         predict_dataset = raw_datasets["test_matched" if data_args.task_n...

[View in documentation](run_glue.py_docs.md)

### `predict_datasets`

Occurrences: 3

Context: ...ed)         tasks = [data_args.task_name]         predict_datasets = [predict_dataset]         if data_args.task_nam...

[View in documentation](run_glue.py_docs.md)

### `predict_results_`

Occurrences: 1

Context: ...t_file = os.path.join(training_args.output_dir, f"predict_results_{task}.txt")             if trainer.is_world_proce...

[View in documentation](run_glue.py_docs.md)

### `preprocess_function`

Occurrences: 2

Context: ..._seq_length, tokenizer.model_max_length)      def preprocess_function(examples):         # Tokenize the texts         a...

[View in documentation](run_glue.py_docs.md)

### `print_class_distribution`

Occurrences: 4

Context: ...Running tokenizer on dataset",         )      def print_class_distribution(dataset, split_name):         label_counts = Coun...

[View in documentation](run_glue.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...         compute_metrics=compute_metrics,         processing_class=tokenizer,         data_collator=data_collator,  ...

[View in documentation](run_glue.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...ta_args.task_name.upper()}"      if training_args.push_to_hub:         trainer.push_to_hub(**kwargs)     else: ...

[View in documentation](run_glue.py_docs.md)

### `random`

Occurrences: 3

Context: ...eft as comments.  import logging import os import random import sys from collections import Counter from d...

[View in documentation](run_glue.py_docs.md)

### `raw_datasets`

Occurrences: 21

Context: ...ading and loading a dataset from the hub.         raw_datasets = load_dataset(             "nyu-mll/glue",      ...

[View in documentation](run_glue.py_docs.md)

### `remove_columns`

Occurrences: 1

Context: ...at.             predict_dataset = predict_dataset.remove_columns("label")             predictions = trainer.predic...

[View in documentation](run_glue.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   # Will error if the minimal version of Transfor...

[View in documentation](run_glue.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 3

Context: ...       checkpoint = None         if training_args.resume_from_checkpoint is not None:             checkpoint = training_ar...

[View in documentation](run_glue.py_docs.md)

### `save_metrics`

Occurrences: 2

Context: ...ner.log_metrics("train", metrics)         trainer.save_metrics("train", metrics)         trainer.save_state()   ...

[View in documentation](run_glue.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...ain_samples, len(train_dataset))          trainer.save_model()  # Saves the tokenizer too for easy upload     ...

[View in documentation](run_glue.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...er.save_metrics("train", metrics)         trainer.save_state()      # Evaluation     if training_args.do_eval:...

[View in documentation](run_glue.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...TrainingArguments,     default_data_collator,     set_seed, ) from transformers.utils import check_min_versi...

[View in documentation](run_glue.py_docs.md)

### `set_verbosity`

Occurrences: 2

Context: ...er.setLevel(log_level)     datasets.utils.logging.set_verbosity(log_level)     transformers.utils.logging.set_ver...

[View in documentation](run_glue.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... that default.         transformers.utils.logging.set_verbosity_info()      log_level = training_args.get_process_log_...

[View in documentation](run_glue.py_docs.md)

### `should_log`

Occurrences: 1

Context: ...Handler(sys.stdout)],     )      if training_args.should_log:         # The default of training_args.log_level...

[View in documentation](run_glue.py_docs.md)

### `split_name`

Occurrences: 2

Context: ...     )      def print_class_distribution(dataset, split_name):         label_counts = Counter(dataset["label"]...

[View in documentation](run_glue.py_docs.md)

### `task_name`

Occurrences: 27

Context: ...pecify them on     the command line.     """      task_name: Optional[str] = field(         default=None,    ...

[View in documentation](run_glue.py_docs.md)

### `task_to_keys`

Occurrences: 5

Context: ...s/pytorch/text-classification/requirements.txt")  task_to_keys = {     "cola": ("sentence", None),     "mnli": (...

[View in documentation](run_glue.py_docs.md)

### `test_extension`

Occurrences: 2

Context: ...ta_args.train_file.split(".")[-1]                 test_extension = data_args.test_file.split(".")[-1]             ...

[View in documentation](run_glue.py_docs.md)

### `test_file`

Occurrences: 6

Context: ... file containing the validation data."}     )     test_file: Optional[str] = field(default=None, metadata={"h...

[View in documentation](run_glue.py_docs.md)

### `test_matched`

Occurrences: 2

Context: ... None:         if "test" not in raw_datasets and "test_matched" not in raw_datasets:             raise ValueErro...

[View in documentation](run_glue.py_docs.md)

### `test_mismatched`

Occurrences: 1

Context: ...            predict_datasets.append(raw_datasets["test_mismatched"])          for predict_dataset, task in zip(pred...

[View in documentation](run_glue.py_docs.md)

### `tokenizer_name`

Occurrences: 3

Context: ...or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field(         default=None, met...

[View in documentation](run_glue.py_docs.md)

### `train_dataset`

Occurrences: 11

Context: ...or("--do_train requires a train dataset")         train_dataset = raw_datasets["train"]         if data_args.max_...

[View in documentation](run_glue.py_docs.md)

### `train_extension`

Occurrences: 5

Context: ...le or a dataset name.")         else:             train_extension = self.train_file.split(".")[-1]             asse...

[View in documentation](run_glue.py_docs.md)

### `train_file`

Occurrences: 9

Context: ...value if set."             )         },     )     train_file: Optional[str] = field(         default=None, met...

[View in documentation](run_glue.py_docs.md)

### `train_result`

Occurrences: 2

Context: ...nt = training_args.resume_from_checkpoint         train_result = trainer.train(resume_from_checkpoint=checkpoint...

[View in documentation](run_glue.py_docs.md)

### `train_samples`

Occurrences: 1

Context: ...lse len(train_dataset)         )         metrics["train_samples"] = min(max_train_samples, len(train_dataset))   ...

[View in documentation](run_glue.py_docs.md)

### `training_args`

Occurrences: 31

Context: ... # See all possible arguments in src/transformers/training_args.py     # or by passing the --help flag to this sc...

[View in documentation](run_glue.py_docs.md)

### `transformers`

Occurrences: 11

Context: ... License.  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_glue.py_docs.md)

### `transformers.utils`

Occurrences: 6

Context: ...,     default_data_collator,     set_seed, ) from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_glue.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   # Will error if the mini...

[View in documentation](run_glue.py_docs.md)

### `trust_remote_code`

Occurrences: 9

Context: ...uggingface`)."             )         },     )     trust_remote_code: bool = field(         default=False,         met...

[View in documentation](run_glue.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ter from dataclasses import dataclass, field from typing import Optional  import datasets import evaluate ...

[View in documentation](run_glue.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...,         cache_dir=model_args.cache_dir,         use_fast=model_args.use_fast_tokenizer,         revision=m...

[View in documentation](run_glue.py_docs.md)

### `use_fast_tokenizer`

Occurrences: 2

Context: ...odels downloaded from huggingface.co"},     )     use_fast_tokenizer: bool = field(         default=True,         meta...

[View in documentation](run_glue.py_docs.md)

### `valid_mm_dataset`

Occurrences: 5

Context: ...:             tasks.append("mnli-mm")             valid_mm_dataset = raw_datasets["validation_mismatched"]          ...

[View in documentation](run_glue.py_docs.md)

### `validation_extension`

Occurrences: 2

Context: ...ile` should be a csv or a json file."             validation_extension = self.validation_file.split(".")[-1]            ...

[View in documentation](run_glue.py_docs.md)

### `validation_file`

Occurrences: 5

Context: ...on file containing the training data."}     )     validation_file: Optional[str] = field(         default=None, met...

[View in documentation](run_glue.py_docs.md)

### `validation_matched`

Occurrences: 2

Context: ...         if "validation" not in raw_datasets and "validation_matched" not in raw_datasets:             raise ValueErro...

[View in documentation](run_glue.py_docs.md)

### `validation_mismatched`

Occurrences: 1

Context: ...mm")             valid_mm_dataset = raw_datasets["validation_mismatched"]             if data_args.max_eval_samples is no...

[View in documentation](run_glue.py_docs.md)

### `xla_spawn`

Occurrences: 1

Context: ...del_card(**kwargs)   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   if __name__ == "__main__":   ...

[View in documentation](run_glue.py_docs.md)

### `your`

Occurrences: 9

Context: ...n on GLUE.""" # You can also adapt this script on your own text classification task. Pointers for this a...

[View in documentation](run_glue.py_docs.md)

