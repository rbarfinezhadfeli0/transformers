# Keywords: run_glue_model_parallelism.py

**File**: `tests/sagemaker/scripts/pytorch/run_glue_model_parallelism.py`
**Keywords extracted**: 122

---

## Keyword Index

### `AutoConfig`

Occurrences: 3

Context: ...mport transformers from transformers import (     AutoConfig,     AutoModelForSequenceClassification,     Auto...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `AutoModelForSequenceClassification`

Occurrences: 2

Context: ...rs from transformers import (     AutoConfig,     AutoModelForSequenceClassification,     AutoTokenizer,     DataCollatorWithPadding, ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...nfig,     AutoModelForSequenceClassification,     AutoTokenizer,     DataCollatorWithPadding,     EvalPrediction,...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `DataCollatorWithPadding`

Occurrences: 3

Context: ...ForSequenceClassification,     AutoTokenizer,     DataCollatorWithPadding,     EvalPrediction,     HfArgumentParser,     Pr...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `DataTrainingArguments`

Occurrences: 2

Context: ... = logging.getLogger(__name__)   @dataclass class DataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `EvalPrediction`

Occurrences: 3

Context: ...  AutoTokenizer,     DataCollatorWithPadding,     EvalPrediction,     HfArgumentParser,     PreTrainedConfig,     ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `HfArgumentParser`

Occurrences: 3

Context: ... DataCollatorWithPadding,     EvalPrediction,     HfArgumentParser,     PreTrainedConfig,     default_data_collator,...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `ModelArguments`

Occurrences: 2

Context: ...s `train_file`."             )   @dataclass class ModelArguments:     """     Arguments pertaining to which model/...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `PreTrainedConfig`

Occurrences: 2

Context: ...ng,     EvalPrediction,     HfArgumentParser,     PreTrainedConfig,     default_data_collator,     set_seed, ) from ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )     logger.setLevel(logging.I...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `Trainer`

Occurrences: 4

Context: ...     set_seed, ) from transformers.trainer import Trainer from transformers.training_args import TrainingAr...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...rt Trainer from transformers.training_args import TrainingArguments from transformers.utils import check_min_version ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...k_name not in task_to_keys:                 raise ValueError("Unknown task, you should pick one in " + ",".joi...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `__post_init__`

Occurrences: 1

Context: ...a json file containing the test data."})      def __post_init__(self):         if self.task_name is not None:    ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `_mp_fn`

Occurrences: 1

Context: ...         writer.write(f"{index}\t{item}\n")   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   i...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `cache_dir`

Occurrences: 7

Context: ...or path if not the same as model_name"}     )     cache_dir: str | None = field(         default=None,       ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ... TrainingArguments from transformers.utils import check_min_version   # Will error if the minimal version of Transfor...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `class`

Occurrences: 3

Context: ...logger = logging.getLogger(__name__)   @dataclass class DataTrainingArguments:     """     Arguments pert...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `column_names`

Occurrences: 1

Context: ...olumn_names = [name for name in datasets["train"].column_names if name != "label"]         if "sentence1" in non...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `combined_score`

Occurrences: 1

Context: ...      if len(result) > 1:                 result["combined_score"] = np.mean(list(result.values())).item()        ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `compute_metrics`

Occurrences: 5

Context: ...an else here and remove special branch from     # compute_metrics      # You can define your custom compute_metrics...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `config_name`

Occurrences: 3

Context: ...identifier from huggingface.co/models"}     )     config_name: str | None = field(         default=None, metada...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `data_args`

Occurrences: 45

Context: ...arse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_file(json_file...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `data_collator`

Occurrences: 5

Context: ...ding.     if data_args.pad_to_max_length:         data_collator = default_data_collator     elif training_args.fp...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `data_files`

Occurrences: 8

Context: ...training and evaluation files are needed.         data_files = {"train": data_args.train_file, "validation": d...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ... import random import sys from dataclasses import dataclass, field  import numpy as np from datasets import l...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...t logging import os import random import sys from dataclasses import dataclass, field  import numpy as np from ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `datasets`

Occurrences: 28

Context: ... import dataclass, field  import numpy as np from datasets import load_dataset, load_metric  import transfor...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `default_data_collator`

Occurrences: 2

Context: ...,     HfArgumentParser,     PreTrainedConfig,     default_data_collator,     set_seed, ) from transformers.trainer import...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `do_eval`

Occurrences: 4

Context: ...ta_args.max_train_samples))      if training_args.do_eval:         if "validation" not in datasets and "val...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `do_predict`

Occurrences: 6

Context: ...SON test file (see below)         # when you use `do_predict` without specifying a GLUE benchmark task.       ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `do_train`

Occurrences: 5

Context: ...t data_args.overwrite_cache)     if training_args.do_train:         if "train" not in datasets:             ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `enable_default_handler`

Occurrences: 1

Context: ...rbosity_info()         transformers.utils.logging.enable_default_handler()         transformers.utils.logging.enable_expli...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `enable_explicit_format`

Occurrences: 1

Context: ...ault_handler()         transformers.utils.logging.enable_explicit_format()     logger.info(f"Training/evaluation parameter...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `eval_dataset`

Occurrences: 11

Context: ...--do_eval requires a validation dataset")         eval_dataset = datasets["validation_matched" if data_args.task...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `eval_datasets`

Occurrences: 3

Context: ...ed)         tasks = [data_args.task_name]         eval_datasets = [eval_dataset]         if data_args.task_name =...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `eval_samples`

Occurrences: 1

Context: ... None else len(eval_dataset)             metrics["eval_samples"] = min(max_val_samples, len(eval_dataset))      ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `finetuning_task`

Occurrences: 1

Context: ...e_or_path,         num_labels=num_labels,         finetuning_task=data_args.task_name,         cache_dir=model_args...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...kenizer     #     # In distributed training, the .from_pretrained methods guarantee that only one local process can...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...d(         model_args.model_name_or_path,         from_tf=bool(".ckpt" in model_args.model_name_or_path),  ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `huggingface.co`

Occurrences: 4

Context: ...Path to pretrained model or model identifier from huggingface.co/models"}     )     config_name: str | None = fiel...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `into`

Occurrences: 1

Context: ...ing `HfArgumentParser` we can turn this class     into argparse arguments to be able to specify them on ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `is_regression`

Occurrences: 10

Context: ...s     if data_args.task_name is not None:         is_regression = data_args.task_name == "stsb"         if not is...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `is_world_process_zero`

Occurrences: 1

Context: ..."test_results_{task}.txt")             if trainer.is_world_process_zero():                 with open(output_test_file, "w...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `json_file`

Occurrences: 1

Context: ...data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:         m...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `label_ids`

Occurrences: 4

Context: ...object (a namedtuple with a     # predictions and label_ids field) and has to return a dictionary string to f...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `label_list`

Occurrences: 10

Context: ... "stsb"         if not is_regression:             label_list = datasets["train"].features["label"].names      ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `label_name_to_id`

Occurrences: 4

Context: ...ave all caps in their config, some don't.         label_name_to_id = {k.lower(): v for k, v in model.config.label2id...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `label_to_id`

Occurrences: 5

Context: ...bels to use, so let's make sure we do use it.     label_to_id = None     if (         model.config.label2id != ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `load_dataset`

Occurrences: 5

Context: ...s, field  import numpy as np from datasets import load_dataset, load_metric  import transformers from transforme...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `load_from_cache_file`

Occurrences: 1

Context: ...= datasets.map(preprocess_function, batched=True, load_from_cache_file=not data_args.overwrite_cache)     if training_ar...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `load_metric`

Occurrences: 2

Context: ...rt numpy as np from datasets import load_dataset, load_metric  import transformers from transformers import (  ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `loading_datasets`

Occurrences: 1

Context: ...set at     # https://huggingface.co/docs/datasets/loading_datasets.      # Labels     if data_args.task_name is not ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `local`

Occurrences: 6

Context: ...the load_dataset function guarantee that only one local process can concurrently     # download the datas...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `local_process_index`

Occurrences: 1

Context: ...r.warning(         f"Process rank: {training_args.local_process_index}, device: {training_args.device}, n_gpu: {trainin...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `log_metrics`

Occurrences: 2

Context: ...he tokenizer too for easy upload          trainer.log_metrics("train", metrics)         trainer.save_metrics("t...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `logging`

Occurrences: 10

Context: .... Pointers for this are left as comments.  import logging import os import random import sys from dataclass...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `main_classes`

Occurrences: 1

Context: ...://huggingface.co/docs/datasets/package_reference/main_classes#datasets.Dataset.unique             label_list = ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...f data_args.pad_to_max_length:         padding = "max_length"     else:         # We will pad later, dynamical...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `max_seq_length`

Occurrences: 9

Context: ...n: " + ", ".join(task_to_keys.keys())},     )     max_seq_length: int = field(         default=128,         metada...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `max_test_samples`

Occurrences: 3

Context: ...value if set."             )         },     )     max_test_samples: int | None = field(         default=None,       ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `max_train_samples`

Occurrences: 7

Context: ...in the batch."             )         },     )     max_train_samples: int | None = field(         default=None,       ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `max_val_samples`

Occurrences: 7

Context: ...value if set."             )         },     )     max_val_samples: int | None = field(         default=None,       ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `model_args`

Occurrences: 20

Context: ...   # let's parse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_fil...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `model_max_length`

Occurrences: 4

Context: ...st)}      if data_args.max_seq_length > tokenizer.model_max_length:         logger.warning(             f"The max_se...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...Pretrained config name or path if not the same as model_name"}     )     tokenizer_name: str | None = field(  ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `model_name_or_path`

Occurrences: 8

Context: ...izer we are going to fine-tune from.     """      model_name_or_path: str = field(         metadata={"help": "Path to ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `model_revision`

Occurrences: 4

Context: ...d by the tokenizers library) or not."},     )     model_revision: str = field(         default="main",         met...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}"         + f"distributed t...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `non_label_column_names`

Occurrences: 6

Context: ...don't hesitate to tweak to your use case.         non_label_column_names = [name for name in datasets["train"].column_name...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `num_labels`

Occurrences: 11

Context: ...sets["train"].features["label"].names             num_labels = len(label_list)         else:             num_l...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... from dataclasses import dataclass, field  import numpy as np from datasets import load_dataset, load_met...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `output_dir`

Occurrences: 1

Context: ...    output_test_file = os.path.join(training_args.output_dir, f"test_results_{task}.txt")             if train...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `output_test_file`

Occurrences: 2

Context: ... else np.argmax(predictions, axis=1)              output_test_file = os.path.join(training_args.output_dir, f"test_r...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `overwrite_cache`

Occurrences: 2

Context: ...ll be padded."             )         },     )     overwrite_cache: bool = field(         default=False, metadata={"...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `package_reference`

Occurrences: 1

Context: ...           # https://huggingface.co/docs/datasets/package_reference/main_classes#datasets.Dataset.unique             ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `pad_to_max_length`

Occurrences: 3

Context: ... cached preprocessed datasets or not."}     )     pad_to_max_length: bool = field(         default=True,         meta...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 1

Context: ...ata_collator = DataCollatorWithPadding(tokenizer, pad_to_multiple_of=8)     else:         data_collator = None      # ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ...    + f"distributed training: {bool(training_args.parallel_mode.value == 'distributed')}, 16-bits training: {trai...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_args_into_dataclasses()      # Setup logging     logging.basicConfig(  ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `preprocess_function`

Occurrences: 2

Context: ..._seq_length, tokenizer.model_max_length)      def preprocess_function(examples):         # Tokenize the texts         a...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...         compute_metrics=compute_metrics,         processing_class=tokenizer,         data_collator=data_collator,  ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `random`

Occurrences: 3

Context: ...eft as comments.  import logging import os import random import sys from dataclasses import dataclass, fie...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `remove_columns`

Occurrences: 1

Context: ...ike that.             test_dataset = test_dataset.remove_columns("label")             predictions = trainer.predic...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 1

Context: ...ame_or_path          train_result = trainer.train(resume_from_checkpoint=checkpoint)         metrics = train_result.metric...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `save_metrics`

Occurrences: 2

Context: ...ner.log_metrics("train", metrics)         trainer.save_metrics("train", metrics)         trainer.save_state()   ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...ain_samples, len(train_dataset))          trainer.save_model()  # Saves the tokenizer too for easy upload     ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...er.save_metrics("train", metrics)         trainer.save_state()      # Evaluation     if training_args.do_eval:...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ... PreTrainedConfig,     default_data_collator,     set_seed, ) from transformers.trainer import Trainer from ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...gs.should_log:         transformers.utils.logging.set_verbosity_info()         transformers.utils.logging.enable_defau...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `should_log`

Occurrences: 2

Context: ...    logger.setLevel(logging.INFO if training_args.should_log else logging.WARN)      # Log on each process the...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `task_name`

Occurrences: 24

Context: ...pecify them on     the command line.     """      task_name: str | None = field(         default=None,       ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `task_to_keys`

Occurrences: 5

Context: ...ve at your own risks. check_min_version("4.4.2")  task_to_keys = {     "cola": ("sentence", None),     "mnli": (...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `test_dataset`

Occurrences: 9

Context: ...r("--do_predict requires a test dataset")         test_dataset = datasets["test_matched" if data_args.task_name ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `test_datasets`

Occurrences: 3

Context: ...ed)         tasks = [data_args.task_name]         test_datasets = [test_dataset]         if data_args.task_name =...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `test_extension`

Occurrences: 2

Context: ...ta_args.train_file.split(".")[-1]                 test_extension = data_args.test_file.split(".")[-1]             ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `test_file`

Occurrences: 6

Context: ... file containing the validation data."}     )     test_file: str | None = field(default=None, metadata={"help...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `test_matched`

Occurrences: 2

Context: ... not None:         if "test" not in datasets and "test_matched" not in datasets:             raise ValueError("-...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `test_mismatched`

Occurrences: 1

Context: ...i-mm")             test_datasets.append(datasets["test_mismatched"])          for test_dataset, task in zip(test_da...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `test_results_`

Occurrences: 1

Context: ...t_file = os.path.join(training_args.output_dir, f"test_results_{task}.txt")             if trainer.is_world_proce...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `that`

Occurrences: 4

Context: ...ted training, the load_dataset function guarantee that only one local process can concurrently     # dow...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `tokenizer_name`

Occurrences: 3

Context: ...or path if not the same as model_name"}     )     tokenizer_name: str | None = field(         default=None, metada...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `train_dataset`

Occurrences: 9

Context: ...or("--do_train requires a train dataset")         train_dataset = datasets["train"]         if data_args.max_trai...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `train_extension`

Occurrences: 5

Context: ...ning/validation file.")         else:             train_extension = self.train_file.split(".")[-1]             asse...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `train_file`

Occurrences: 9

Context: ...value if set."             )         },     )     train_file: str | None = field(         default=None, metada...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `train_result`

Occurrences: 2

Context: ...eckpoint = model_args.model_name_or_path          train_result = trainer.train(resume_from_checkpoint=checkpoint...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `train_samples`

Occurrences: 1

Context: ...lse len(train_dataset)         )         metrics["train_samples"] = min(max_train_samples, len(train_dataset))   ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `training_args`

Occurrences: 26

Context: ...sformers.trainer import Trainer from transformers.training_args import TrainingArguments from transformers.utils ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...datasets import load_dataset, load_metric  import transformers from transformers import (     AutoConfig,     Au...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `transformers.trainer`

Occurrences: 1

Context: ...,     default_data_collator,     set_seed, ) from transformers.trainer import Trainer from transformers.training_args im...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `transformers.training_args`

Occurrences: 1

Context: ..., ) from transformers.trainer import Trainer from transformers.training_args import TrainingArguments from transformers.utils ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `transformers.utils`

Occurrences: 4

Context: ...rmers.training_args import TrainingArguments from transformers.utils import check_min_version   # Will error if the mi...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...,         cache_dir=model_args.cache_dir,         use_fast=model_args.use_fast_tokenizer,         revision=m...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `use_fast_tokenizer`

Occurrences: 2

Context: ...odels downloaded from huggingface.co"},     )     use_fast_tokenizer: bool = field(         default=True,         meta...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `validation_extension`

Occurrences: 2

Context: ...ile` should be a csv or a json file."             validation_extension = self.validation_file.split(".")[-1]            ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `validation_file`

Occurrences: 5

Context: ...on file containing the training data."}     )     validation_file: str | None = field(         default=None, metada...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `validation_matched`

Occurrences: 2

Context: ...val:         if "validation" not in datasets and "validation_matched" not in datasets:             raise ValueError("-...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `validation_mismatched`

Occurrences: 1

Context: ...i-mm")             eval_datasets.append(datasets["validation_mismatched"])          for eval_dataset, task in zip(eval_da...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `xla_spawn`

Occurrences: 1

Context: ...index}\t{item}\n")   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   if __name__ == "__main__":   ...

[View in documentation](run_glue_model_parallelism.py_docs.md)

### `your`

Occurrences: 8

Context: ...n on GLUE.""" # You can also adapt this script on your own text classification task. Pointers for this a...

[View in documentation](run_glue_model_parallelism.py_docs.md)

