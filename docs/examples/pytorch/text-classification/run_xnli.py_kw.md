# Keywords: run_xnli.py

**File**: `examples/pytorch/text-classification/run_xnli.py`
**Keywords extracted**: 97

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...mport transformers from transformers import (     AutoConfig,     AutoModelForSequenceClassification,     Auto...

[View in documentation](run_xnli.py_docs.md)

### `AutoModelForSequenceClassification`

Occurrences: 2

Context: ...rs from transformers import (     AutoConfig,     AutoModelForSequenceClassification,     AutoTokenizer,     DataCollatorWithPadding, ...

[View in documentation](run_xnli.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...nfig,     AutoModelForSequenceClassification,     AutoTokenizer,     DataCollatorWithPadding,     EvalPrediction,...

[View in documentation](run_xnli.py_docs.md)

### `DataCollatorWithPadding`

Occurrences: 3

Context: ...ForSequenceClassification,     AutoTokenizer,     DataCollatorWithPadding,     EvalPrediction,     HfArgumentParser,     Tr...

[View in documentation](run_xnli.py_docs.md)

### `DataTrainingArguments`

Occurrences: 2

Context: ... = logging.getLogger(__name__)   @dataclass class DataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](run_xnli.py_docs.md)

### `EvalPrediction`

Occurrences: 3

Context: ...  AutoTokenizer,     DataCollatorWithPadding,     EvalPrediction,     HfArgumentParser,     Trainer,     TrainingA...

[View in documentation](run_xnli.py_docs.md)

### `HfArgumentParser`

Occurrences: 3

Context: ... DataCollatorWithPadding,     EvalPrediction,     HfArgumentParser,     Trainer,     TrainingArguments,     default_...

[View in documentation](run_xnli.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... 2018 The Google AI Language Team Authors and The HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](run_xnli.py_docs.md)

### `ModelArguments`

Occurrences: 2

Context: ...            )         },     )   @dataclass class ModelArguments:     """     Arguments pertaining to which model/...

[View in documentation](run_xnli.py_docs.md)

### `Optional`

Occurrences: 10

Context: ...lasses import dataclass, field from typing import Optional  import datasets import evaluate import numpy as ...

[View in documentation](run_xnli.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )      if training_args.should_...

[View in documentation](run_xnli.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...rediction,     HfArgumentParser,     Trainer,     TrainingArguments,     default_data_collator,     set_seed, ) from ...

[View in documentation](run_xnli.py_docs.md)

### `cache_dir`

Occurrences: 17

Context: ...or path if not the same as model_name"}     )     cache_dir: Optional[str] = field(         default=None,    ...

[View in documentation](run_xnli.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...r,     set_seed, ) from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_xnli.py_docs.md)

### `class`

Occurrences: 3

Context: ...logger = logging.getLogger(__name__)   @dataclass class DataTrainingArguments:     """     Arguments pert...

[View in documentation](run_xnli.py_docs.md)

### `compute_metrics`

Occurrences: 4

Context: ...args.cache_dir)      # You can define your custom compute_metrics function. It takes an `EvalPrediction` object (a ...

[View in documentation](run_xnli.py_docs.md)

### `config_name`

Occurrences: 3

Context: ...fferent from the evaluation language."}     )     config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_xnli.py_docs.md)

### `data_args`

Occurrences: 19

Context: ...ingArguments, TrainingArguments))     model_args, data_args, training_args = parser.parse_args_into_dataclass...

[View in documentation](run_xnli.py_docs.md)

### `data_collator`

Occurrences: 5

Context: ...ding.     if data_args.pad_to_max_length:         data_collator = default_data_collator     elif training_args.fp...

[View in documentation](run_xnli.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ... import random import sys from dataclasses import dataclass, field from typing import Optional  import datase...

[View in documentation](run_xnli.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...t logging import os import random import sys from dataclasses import dataclass, field from typing import Option...

[View in documentation](run_xnli.py_docs.md)

### `datasets`

Occurrences: 7

Context: ...ormers.git", #     "accelerate >= 0.12.0", #     "datasets >= 1.8.0", #     "sentencepiece != 0.1.92", #    ...

[View in documentation](run_xnli.py_docs.md)

### `default_data_collator`

Occurrences: 2

Context: ...ntParser,     Trainer,     TrainingArguments,     default_data_collator,     set_seed, ) from transformers.utils import c...

[View in documentation](run_xnli.py_docs.md)

### `do_eval`

Occurrences: 4

Context: ...set.features["label"].names      if training_args.do_eval:         eval_dataset = load_dataset(            ...

[View in documentation](run_xnli.py_docs.md)

### `do_lower_case`

Occurrences: 3

Context: ...odels downloaded from huggingface.co"},     )     do_lower_case: Optional[bool] = field(         default=False,  ...

[View in documentation](run_xnli.py_docs.md)

### `do_predict`

Occurrences: 3

Context: ...set.features["label"].names      if training_args.do_predict:         predict_dataset = load_dataset(         ...

[View in documentation](run_xnli.py_docs.md)

### `do_train`

Occurrences: 4

Context: ...g xnli dataset from the hub.     if training_args.do_train:         if model_args.train_language is None:   ...

[View in documentation](run_xnli.py_docs.md)

### `enable_default_handler`

Occurrences: 1

Context: ...rbosity(log_level)     transformers.utils.logging.enable_default_handler()     transformers.utils.logging.enable_explicit_...

[View in documentation](run_xnli.py_docs.md)

### `enable_explicit_format`

Occurrences: 1

Context: ..._default_handler()     transformers.utils.logging.enable_explicit_format()      # Log on each process the small summary:  ...

[View in documentation](run_xnli.py_docs.md)

### `eval_dataset`

Occurrences: 13

Context: ...el"].names      if training_args.do_eval:         eval_dataset = load_dataset(             "xnli",             m...

[View in documentation](run_xnli.py_docs.md)

### `eval_samples`

Occurrences: 1

Context: ... not None else len(eval_dataset)         metrics["eval_samples"] = min(max_eval_samples, len(eval_dataset))     ...

[View in documentation](run_xnli.py_docs.md)

### `evaluate`

Occurrences: 4

Context: ...", #     "protobuf", #     "torch >= 1.3", #     "evaluate", # ] # ///  """Finetuning multi-lingual models o...

[View in documentation](run_xnli.py_docs.md)

### `finetuning_task`

Occurrences: 1

Context: ...i for i, label in enumerate(label_list)},         finetuning_task="xnli",         cache_dir=model_args.cache_dir,  ...

[View in documentation](run_xnli.py_docs.md)

### `from_pretrained`

Occurrences: 5

Context: ...f tokenizer should do lower case in AutoTokenizer.from_pretrained()"},     )     use_fast_tokenizer: bool = field( ...

[View in documentation](run_xnli.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...d(         model_args.model_name_or_path,         from_tf=bool(".ckpt" in model_args.model_name_or_path),  ...

[View in documentation](run_xnli.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...t_verbosity_info()      log_level = training_args.get_process_log_level()     logger.setLevel(log_level)     datasets.uti...

[View in documentation](run_xnli.py_docs.md)

### `huggingface.co`

Occurrences: 2

Context: ...Path to pretrained model or model identifier from huggingface.co/models"}     )     language: str = field(        ...

[View in documentation](run_xnli.py_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 3

Context: ...ocal machine."             )         },     )     ignore_mismatched_sizes: bool = field(         default=False,         met...

[View in documentation](run_xnli.py_docs.md)

### `into`

Occurrences: 1

Context: ...ing `HfArgumentParser` we can turn this class     into argparse arguments to be able to specify them on ...

[View in documentation](run_xnli.py_docs.md)

### `is_world_process_zero`

Occurrences: 1

Context: ...output_dir, "predictions.txt")         if trainer.is_world_process_zero():             with open(output_predict_file, "w"...

[View in documentation](run_xnli.py_docs.md)

### `label_ids`

Occurrences: 2

Context: ...object (a namedtuple with a     # predictions and label_ids field) and has to return a dictionary string to f...

[View in documentation](run_xnli.py_docs.md)

### `label_list`

Occurrences: 7

Context: ...    token=model_args.token,             )         label_list = train_dataset.features["label"].names      if t...

[View in documentation](run_xnli.py_docs.md)

### `load_dataset`

Occurrences: 6

Context: ... evaluate import numpy as np from datasets import load_dataset  import transformers from transformers import (  ...

[View in documentation](run_xnli.py_docs.md)

### `load_from_cache_file`

Occurrences: 3

Context: ...on,                 batched=True,                 load_from_cache_file=not data_args.overwrite_cache,                 de...

[View in documentation](run_xnli.py_docs.md)

### `local_process_index`

Occurrences: 1

Context: ...r.warning(         f"Process rank: {training_args.local_process_index}, device: {training_args.device}, n_gpu: {trainin...

[View in documentation](run_xnli.py_docs.md)

### `log_level`

Occurrences: 5

Context: ...hould_log:         # The default of training_args.log_level is passive, so we set log level at info here to h...

[View in documentation](run_xnli.py_docs.md)

### `log_metrics`

Occurrences: 3

Context: ...he tokenizer too for easy upload          trainer.log_metrics("train", metrics)         trainer.save_metrics("t...

[View in documentation](run_xnli.py_docs.md)

### `logging`

Occurrences: 10

Context: ...mples/text-classification/run_glue.py`"""  import logging import os import random import sys from dataclass...

[View in documentation](run_xnli.py_docs.md)

### `main_process_first`

Occurrences: 3

Context: ...ge(max_train_samples))         with training_args.main_process_first(desc="train dataset map pre-processing"):        ...

[View in documentation](run_xnli.py_docs.md)

### `max_eval_samples`

Occurrences: 9

Context: ...value if set."             )         },     )     max_eval_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_xnli.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...f data_args.pad_to_max_length:         padding = "max_length"     else:         # We will pad later, dynamical...

[View in documentation](run_xnli.py_docs.md)

### `max_predict_samples`

Occurrences: 9

Context: ...value if set."             )         },     )     max_predict_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_xnli.py_docs.md)

### `max_seq_length`

Occurrences: 3

Context: ...pecify them on     the command line.     """      max_seq_length: Optional[int] = field(         default=128,     ...

[View in documentation](run_xnli.py_docs.md)

### `max_train_samples`

Occurrences: 9

Context: ...in the batch."             )         },     )     max_train_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_xnli.py_docs.md)

### `metric_key_prefix`

Occurrences: 1

Context: ...abels, metrics = trainer.predict(predict_dataset, metric_key_prefix="predict")          max_predict_samples = (      ...

[View in documentation](run_xnli.py_docs.md)

### `model_args`

Occurrences: 38

Context: ...s, DataTrainingArguments, TrainingArguments))     model_args, data_args, training_args = parser.parse_args_int...

[View in documentation](run_xnli.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...Pretrained config name or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field...

[View in documentation](run_xnli.py_docs.md)

### `model_name_or_path`

Occurrences: 5

Context: ...izer we are going to fine-tune from.     """      model_name_or_path: str = field(         default=None, metadata={"he...

[View in documentation](run_xnli.py_docs.md)

### `model_revision`

Occurrences: 4

Context: ...d by the tokenizers library) or not."},     )     model_revision: str = field(         default="main",         met...

[View in documentation](run_xnli.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}, "         + f"distributed...

[View in documentation](run_xnli.py_docs.md)

### `num_labels`

Occurrences: 3

Context: ...dataset.features["label"].names      # Labels     num_labels = len(label_list)      # Load pretrained model an...

[View in documentation](run_xnli.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... Optional  import datasets import evaluate import numpy as np from datasets import load_dataset  import t...

[View in documentation](run_xnli.py_docs.md)

### `output_dir`

Occurrences: 1

Context: ... output_predict_file = os.path.join(training_args.output_dir, "predictions.txt")         if trainer.is_world_p...

[View in documentation](run_xnli.py_docs.md)

### `output_predict_file`

Occurrences: 2

Context: ...dictions = np.argmax(predictions, axis=1)         output_predict_file = os.path.join(training_args.output_dir, "predict...

[View in documentation](run_xnli.py_docs.md)

### `overwrite_cache`

Occurrences: 4

Context: ...ll be padded."             )         },     )     overwrite_cache: bool = field(         default=False, metadata={"...

[View in documentation](run_xnli.py_docs.md)

### `pad_to_max_length`

Occurrences: 3

Context: ... cached preprocessed datasets or not."}     )     pad_to_max_length: bool = field(         default=True,         meta...

[View in documentation](run_xnli.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 1

Context: ...ata_collator = DataCollatorWithPadding(tokenizer, pad_to_multiple_of=8)     else:         data_collator = None      # ...

[View in documentation](run_xnli.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ...         + f"distributed training: {training_args.parallel_mode.value == 'distributed'}, 16-bits training: {train...

[View in documentation](run_xnli.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_args_into_dataclasses()      # Setup logging     logging.basicConfig(  ...

[View in documentation](run_xnli.py_docs.md)

### `predict_dataset`

Occurrences: 10

Context: ...].names      if training_args.do_predict:         predict_dataset = load_dataset(             "xnli",             m...

[View in documentation](run_xnli.py_docs.md)

### `predict_samples`

Occurrences: 1

Context: ...e len(predict_dataset)         )         metrics["predict_samples"] = min(max_predict_samples, len(predict_dataset)...

[View in documentation](run_xnli.py_docs.md)

### `preprocess_function`

Occurrences: 4

Context: ...th in each batch         padding = False      def preprocess_function(examples):         # Tokenize the texts         r...

[View in documentation](run_xnli.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...         compute_metrics=compute_metrics,         processing_class=tokenizer,         data_collator=data_collator,  ...

[View in documentation](run_xnli.py_docs.md)

### `random`

Occurrences: 3

Context: .../run_glue.py`"""  import logging import os import random import sys from dataclasses import dataclass, fie...

[View in documentation](run_xnli.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   # Will error if the minimal version of Transfor...

[View in documentation](run_xnli.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 3

Context: ...       checkpoint = None         if training_args.resume_from_checkpoint is not None:             checkpoint = training_ar...

[View in documentation](run_xnli.py_docs.md)

### `run_glue`

Occurrences: 1

Context: ... XLM). Adapted from `examples/text-classification/run_glue.py`"""  import logging import os import random im...

[View in documentation](run_xnli.py_docs.md)

### `save_metrics`

Occurrences: 3

Context: ...ner.log_metrics("train", metrics)         trainer.save_metrics("train", metrics)         trainer.save_state()   ...

[View in documentation](run_xnli.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...ain_samples, len(train_dataset))          trainer.save_model()  # Saves the tokenizer too for easy upload     ...

[View in documentation](run_xnli.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...er.save_metrics("train", metrics)         trainer.save_state()      # Evaluation     if training_args.do_eval:...

[View in documentation](run_xnli.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...TrainingArguments,     default_data_collator,     set_seed, ) from transformers.utils import check_min_versi...

[View in documentation](run_xnli.py_docs.md)

### `set_verbosity`

Occurrences: 2

Context: ...er.setLevel(log_level)     datasets.utils.logging.set_verbosity(log_level)     transformers.utils.logging.set_ver...

[View in documentation](run_xnli.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... that default.         transformers.utils.logging.set_verbosity_info()      log_level = training_args.get_process_log_...

[View in documentation](run_xnli.py_docs.md)

### `should_log`

Occurrences: 1

Context: ...Handler(sys.stdout)],     )      if training_args.should_log:         # The default of training_args.log_level...

[View in documentation](run_xnli.py_docs.md)

### `tokenizer_name`

Occurrences: 3

Context: ...or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field(         default=None, met...

[View in documentation](run_xnli.py_docs.md)

### `train_dataset`

Occurrences: 14

Context: ...if model_args.train_language is None:             train_dataset = load_dataset(                 "xnli",          ...

[View in documentation](run_xnli.py_docs.md)

### `train_language`

Occurrences: 4

Context: ...p": "Evaluation language. Also train language if `train_language` is set to None."}     )     train_language: Opti...

[View in documentation](run_xnli.py_docs.md)

### `train_result`

Occurrences: 2

Context: ...nt = training_args.resume_from_checkpoint         train_result = trainer.train(resume_from_checkpoint=checkpoint...

[View in documentation](run_xnli.py_docs.md)

### `train_samples`

Occurrences: 1

Context: ...lse len(train_dataset)         )         metrics["train_samples"] = min(max_train_samples, len(train_dataset))   ...

[View in documentation](run_xnli.py_docs.md)

### `training_args`

Occurrences: 31

Context: ... # See all possible arguments in src/transformers/training_args.py     # or by passing the --help flag to this sc...

[View in documentation](run_xnli.py_docs.md)

### `transformers`

Occurrences: 11

Context: ... License.  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_xnli.py_docs.md)

### `transformers.utils`

Occurrences: 6

Context: ...,     default_data_collator,     set_seed, ) from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_xnli.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   # Will error if the mini...

[View in documentation](run_xnli.py_docs.md)

### `trust_remote_code`

Occurrences: 7

Context: ...uggingface`)."             )         },     )     trust_remote_code: bool = field(         default=False,         met...

[View in documentation](run_xnli.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sys from dataclasses import dataclass, field from typing import Optional  import datasets import evaluate ...

[View in documentation](run_xnli.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...,         cache_dir=model_args.cache_dir,         use_fast=model_args.use_fast_tokenizer,         revision=m...

[View in documentation](run_xnli.py_docs.md)

### `use_fast_tokenizer`

Occurrences: 2

Context: ...e in AutoTokenizer.from_pretrained()"},     )     use_fast_tokenizer: bool = field(         default=True,         meta...

[View in documentation](run_xnli.py_docs.md)

