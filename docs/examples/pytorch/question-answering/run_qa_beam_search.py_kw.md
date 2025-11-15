# Keywords: run_qa_beam_search.py

**File**: `examples/pytorch/question-answering/run_qa_beam_search.py`
**Keywords extracted**: 164

---

## Keyword Index

### `DataCollatorWithPadding`

Occurrences: 2

Context: ...mport transformers from transformers import (     DataCollatorWithPadding,     EvalPrediction,     HfArgumentParser,     Tr...

[View in documentation](run_qa_beam_search.py_docs.md)

### `DataFrame`

Occurrences: 1

Context: ...r custom dataset (from files, python dict, pandas DataFrame, etc) at     # https://huggingface.co/docs/datase...

[View in documentation](run_qa_beam_search.py_docs.md)

### `DataTrainingArguments`

Occurrences: 2

Context: ...            )         },     )   @dataclass class DataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](run_qa_beam_search.py_docs.md)

### `Dataset`

Occurrences: 4

Context: ...es is not None:             # Select samples from Dataset, This will help to decrease processing time      ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `Eval`

Occurrences: 2

Context: ...eval_samples is not None:             # Selecting Eval Samples from Dataset             max_eval_samples...

[View in documentation](run_qa_beam_search.py_docs.md)

### `EvalPrediction`

Occurrences: 3

Context: ...formers import (     DataCollatorWithPadding,     EvalPrediction,     HfArgumentParser,     TrainingArguments,    ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `HfArgumentParser`

Occurrences: 2

Context: ... DataCollatorWithPadding,     EvalPrediction,     HfArgumentParser,     TrainingArguments,     XLNetConfig,     XLNe...

[View in documentation](run_qa_beam_search.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2020 The HuggingFace Team All rights reserved. # # Licensed under the ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `ModelArguments`

Occurrences: 2

Context: ... = logging.getLogger(__name__)   @dataclass class ModelArguments:     """     Arguments pertaining to which model/...

[View in documentation](run_qa_beam_search.py_docs.md)

### `Optional`

Occurrences: 13

Context: ...lasses import dataclass, field from typing import Optional  import datasets import evaluate from datasets im...

[View in documentation](run_qa_beam_search.py_docs.md)

### `QuestionAnsweringTrainer`

Occurrences: 2

Context: ...tasets import load_dataset from trainer_qa import QuestionAnsweringTrainer from utils_qa import postprocess_qa_predictions_w...

[View in documentation](run_qa_beam_search.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )      if training_args.should_...

[View in documentation](run_qa_beam_search.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...ng,     EvalPrediction,     HfArgumentParser,     TrainingArguments,     XLNetConfig,     XLNetForQuestionAnswering, ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...lf.test_file is None         ):             raise ValueError("Need either a dataset name or a training/validat...

[View in documentation](run_qa_beam_search.py_docs.md)

### `__post_init__`

Occurrences: 1

Context: ...another."             )         },     )      def __post_init__(self):         if (             self.dataset_name...

[View in documentation](run_qa_beam_search.py_docs.md)

### `_mp_fn`

Occurrences: 1

Context: ...        trainer.create_model_card(**kwargs)   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   i...

[View in documentation](run_qa_beam_search.py_docs.md)

### `answer_column_name`

Occurrences: 3

Context: ...context" in column_names else column_names[1]     answer_column_name = "answers" if "answers" in column_names else col...

[View in documentation](run_qa_beam_search.py_docs.md)

### `answer_start`

Occurrences: 2

Context: ... cls_index as answer.             if len(answers["answer_start"]) == 0:                 tokenized_examples["star...

[View in documentation](run_qa_beam_search.py_docs.md)

### `bos_token_id`

Occurrences: 4

Context: ...okenizer.cls_token_id)             elif tokenizer.bos_token_id in input_ids:                 cls_index = input_i...

[View in documentation](run_qa_beam_search.py_docs.md)

### `cache_dir`

Occurrences: 13

Context: ...or path if not the same as model_name"}     )     cache_dir: Optional[str] = field(         default=None,    ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...r,     set_seed, ) from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_qa_beam_search.py_docs.md)

### `class`

Occurrences: 2

Context: ...logger = logging.getLogger(__name__)   @dataclass class ModelArguments:     """     Arguments pertaining ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `cls_index`

Occurrences: 19

Context: ..."is_impossible"] = []         tokenized_examples["cls_index"] = []         tokenized_examples["p_mask"] = [] ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `cls_token_id`

Occurrences: 4

Context: ...examples["input_ids"][i]             if tokenizer.cls_token_id in input_ids:                 cls_index = input_i...

[View in documentation](run_qa_beam_search.py_docs.md)

### `column_names`

Occurrences: 15

Context: ...valuation.     if training_args.do_train:         column_names = raw_datasets["train"].column_names     elif tra...

[View in documentation](run_qa_beam_search.py_docs.md)

### `compute_metrics`

Occurrences: 3

Context: ...d", cache_dir=model_args.cache_dir     )      def compute_metrics(p: EvalPrediction):         return metric.compute...

[View in documentation](run_qa_beam_search.py_docs.md)

### `config_name`

Occurrences: 3

Context: ...identifier from huggingface.co/models"}     )     config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_qa_beam_search.py_docs.md)

### `context_column_name`

Occurrences: 5

Context: ...uestion" in column_names else column_names[0]     context_column_name = "context" if "context" in column_names else col...

[View in documentation](run_qa_beam_search.py_docs.md)

### `context_idx`

Occurrences: 7

Context: ...                  sequence_ids[k] = 3             context_idx = 1 if pad_on_right else 0              # Build t...

[View in documentation](run_qa_beam_search.py_docs.md)

### `create_model_card`

Occurrences: 1

Context: ...r.push_to_hub(**kwargs)     else:         trainer.create_model_card(**kwargs)   def _mp_fn(index):     # For xla_spaw...

[View in documentation](run_qa_beam_search.py_docs.md)

### `data_args`

Occurrences: 57

Context: ...arse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_file(json_file...

[View in documentation](run_qa_beam_search.py_docs.md)

### `data_collator`

Occurrences: 3

Context: ...se we need to pad in the data     # collator.     data_collator = (         default_data_collator         if data...

[View in documentation](run_qa_beam_search.py_docs.md)

### `data_files`

Occurrences: 6

Context: ...gs.trust_remote_code,         )     else:         data_files = {}         if data_args.train_file is not None:...

[View in documentation](run_qa_beam_search.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...ging import os import sys from dataclasses import dataclass, field from typing import Optional  import datase...

[View in documentation](run_qa_beam_search.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...mments.  import logging import os import sys from dataclasses import dataclass, field from typing import Option...

[View in documentation](run_qa_beam_search.py_docs.md)

### `dataset`

Occurrences: 20

Context: ... default=None, metadata={"help": "The name of the dataset to use (via the datasets library)."}     )     da...

[View in documentation](run_qa_beam_search.py_docs.md)

### `dataset_args`

Occurrences: 1

Context: ...aset_config_name is not None:             kwargs["dataset_args"] = data_args.dataset_config_name             kwa...

[View in documentation](run_qa_beam_search.py_docs.md)

### `dataset_config_name`

Occurrences: 5

Context: ...et to use (via the datasets library)."}     )     dataset_config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_qa_beam_search.py_docs.md)

### `dataset_name`

Occurrences: 8

Context: ...put our model for training and eval.     """      dataset_name: Optional[str] = field(         default=None, met...

[View in documentation](run_qa_beam_search.py_docs.md)

### `dataset_tags`

Occurrences: 1

Context: ...ta_args.dataset_name is not None:         kwargs["dataset_tags"] = data_args.dataset_name         if data_args.d...

[View in documentation](run_qa_beam_search.py_docs.md)

### `datasets`

Occurrences: 13

Context: ...aclass, field from typing import Optional  import datasets import evaluate from datasets import load_dataset...

[View in documentation](run_qa_beam_search.py_docs.md)

### `default_data_collator`

Occurrences: 2

Context: ...ForQuestionAnswering,     XLNetTokenizerFast,     default_data_collator,     set_seed, ) from transformers.utils import c...

[View in documentation](run_qa_beam_search.py_docs.md)

### `do_eval`

Occurrences: 6

Context: ...sets["train"].column_names     elif training_args.do_eval:         column_names = raw_datasets["validation"...

[View in documentation](run_qa_beam_search.py_docs.md)

### `do_predict`

Occurrences: 3

Context: ...ct(range(max_eval_samples))      if training_args.do_predict:         if "test" not in raw_datasets:          ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `do_train`

Occurrences: 5

Context: ...for training and evaluation.     if training_args.do_train:         column_names = raw_datasets["train"].col...

[View in documentation](run_qa_beam_search.py_docs.md)

### `doc_stride`

Occurrences: 3

Context: ...gative=True`."             )         },     )     doc_stride: int = field(         default=128,         metada...

[View in documentation](run_qa_beam_search.py_docs.md)

### `enable_default_handler`

Occurrences: 1

Context: ...rbosity(log_level)     transformers.utils.logging.enable_default_handler()     transformers.utils.logging.enable_explicit_...

[View in documentation](run_qa_beam_search.py_docs.md)

### `enable_explicit_format`

Occurrences: 1

Context: ..._default_handler()     transformers.utils.logging.enable_explicit_format()      # Log on each process the small summary:  ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `end_char`

Occurrences: 3

Context: ...char = answers["answer_start"][0]                 end_char = start_char + len(answers["text"][0])           ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `end_n_top`

Occurrences: 2

Context: ...start_n_top=model.config.start_n_top,             end_n_top=model.config.end_n_top,             output_dir=tr...

[View in documentation](run_qa_beam_search.py_docs.md)

### `end_positions`

Occurrences: 5

Context: ...        # help us compute the start_positions and end_positions.         offset_mapping = tokenized_examples.pop(...

[View in documentation](run_qa_beam_search.py_docs.md)

### `eval_dataset`

Occurrences: 8

Context: ...idation dataset map pre-processing"):             eval_dataset = eval_examples.map(                 prepare_vali...

[View in documentation](run_qa_beam_search.py_docs.md)

### `eval_examples`

Occurrences: 7

Context: ...--do_eval requires a validation dataset")         eval_examples = raw_datasets["validation"]         if data_args...

[View in documentation](run_qa_beam_search.py_docs.md)

### `eval_samples`

Occurrences: 1

Context: ... not None else len(eval_dataset)         metrics["eval_samples"] = min(max_eval_samples, len(eval_dataset))     ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `evaluate`

Occurrences: 4

Context: ...om typing import Optional  import datasets import evaluate from datasets import load_dataset from trainer_qa...

[View in documentation](run_qa_beam_search.py_docs.md)

### `example_id`

Occurrences: 3

Context: ...e context, so we keep the         # corresponding example_id and we will store the offset mappings.         to...

[View in documentation](run_qa_beam_search.py_docs.md)

### `files`

Occurrences: 4

Context: ...en to use as HTTP bearer authorization for remote files. If not specified, will use the token "          ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `finetuned_from`

Occurrences: 1

Context: ....save_metrics("predict", metrics)      kwargs = {"finetuned_from": model_args.model_name_or_path, "tasks": "questi...

[View in documentation](run_qa_beam_search.py_docs.md)

### `formatted_predictions`

Occurrences: 3

Context: ...if data_args.version_2_with_negative:             formatted_predictions = [                 {"id": k, "prediction_text": ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...izer     #     # Distributed training:     # The .from_pretrained methods guarantee that only one local process can...

[View in documentation](run_qa_beam_search.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...d(         model_args.model_name_or_path,         from_tf=bool(".ckpt" in model_args.model_name_or_path),  ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...t_verbosity_info()      log_level = training_args.get_process_log_level()     logger.setLevel(log_level)     datasets.uti...

[View in documentation](run_qa_beam_search.py_docs.md)

### `huggingface.co`

Occurrences: 4

Context: ...Path to pretrained model or model identifier from huggingface.co/models"}     )     config_name: Optional[str] = f...

[View in documentation](run_qa_beam_search.py_docs.md)

### `input_ids`

Occurrences: 13

Context: ...wers with the index of the CLS token.             input_ids = tokenized_examples["input_ids"][i]             ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `is_impossible`

Occurrences: 5

Context: ..."end_positions"] = []         tokenized_examples["is_impossible"] = []         tokenized_examples["cls_index"] = ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `json_file`

Occurrences: 1

Context: ...data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:         m...

[View in documentation](run_qa_beam_search.py_docs.md)

### `label_ids`

Occurrences: 2

Context: ...EvalPrediction(predictions=formatted_predictions, label_ids=references)      metric = evaluate.load(         ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...ort datasets import evaluate from datasets import load_dataset from trainer_qa import QuestionAnsweringTrainer f...

[View in documentation](run_qa_beam_search.py_docs.md)

### `load_from_cache_file`

Occurrences: 3

Context: ...     remove_columns=column_names,                 load_from_cache_file=not data_args.overwrite_cache,                 de...

[View in documentation](run_qa_beam_search.py_docs.md)

### `loading_datasets`

Occurrences: 1

Context: ...tc) at     # https://huggingface.co/docs/datasets/loading_datasets.      # Load pretrained model and tokenizer     #...

[View in documentation](run_qa_beam_search.py_docs.md)

### `local_process_index`

Occurrences: 1

Context: ...r.warning(         f"Process rank: {training_args.local_process_index}, device: {training_args.device}, n_gpu: {trainin...

[View in documentation](run_qa_beam_search.py_docs.md)

### `log_level`

Occurrences: 7

Context: ...hould_log:         # The default of training_args.log_level is passive, so we set log level at info here to h...

[View in documentation](run_qa_beam_search.py_docs.md)

### `log_metrics`

Occurrences: 3

Context: ...ain_samples, len(train_dataset))          trainer.log_metrics("train", metrics)         trainer.save_metrics("t...

[View in documentation](run_qa_beam_search.py_docs.md)

### `logging`

Occurrences: 10

Context: .... Pointers for this are left as comments.  import logging import os import sys from dataclasses import data...

[View in documentation](run_qa_beam_search.py_docs.md)

### `main_process_first`

Occurrences: 3

Context: ...eate Training Features         with training_args.main_process_first(desc="train dataset map pre-processing"):        ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `max_answer_length`

Occurrences: 3

Context: ...generate when looking for an answer."},     )     max_answer_length: int = field(         default=30,         metadat...

[View in documentation](run_qa_beam_search.py_docs.md)

### `max_eval_samples`

Occurrences: 13

Context: ...value if set."             )         },     )     max_eval_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...d" if pad_on_right else "only_first",             max_length=max_seq_length,             stride=data_args.doc_...

[View in documentation](run_qa_beam_search.py_docs.md)

### `max_predict_samples`

Occurrences: 11

Context: ...value if set."             )         },     )     max_predict_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `max_seq_length`

Occurrences: 10

Context: ...cesses to use for the preprocessing."},     )     max_seq_length: int = field(         default=384,         metada...

[View in documentation](run_qa_beam_search.py_docs.md)

### `max_train_samples`

Occurrences: 13

Context: ...ower on TPU)."             )         },     )     max_train_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `model_args`

Occurrences: 25

Context: ...   # let's parse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_fil...

[View in documentation](run_qa_beam_search.py_docs.md)

### `model_max_length`

Occurrences: 4

Context: ...ght"      if data_args.max_seq_length > tokenizer.model_max_length:         logger.warning(             f"The max_se...

[View in documentation](run_qa_beam_search.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...Pretrained config name or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field...

[View in documentation](run_qa_beam_search.py_docs.md)

### `model_name_or_path`

Occurrences: 6

Context: ...izer we are going to fine-tune from.     """      model_name_or_path: str = field(         metadata={"help": "Path to ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `model_revision`

Occurrences: 4

Context: ...odels downloaded from huggingface.co"},     )     model_revision: str = field(         default="main",         met...

[View in documentation](run_qa_beam_search.py_docs.md)

### `n_best_size`

Occurrences: 3

Context: ... much stride to take between chunks."},     )     n_best_size: int = field(         default=20,         metadat...

[View in documentation](run_qa_beam_search.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}, "         + f"distributed...

[View in documentation](run_qa_beam_search.py_docs.md)

### `no_answer_probability`

Occurrences: 1

Context: ...                 {"id": k, "prediction_text": v, "no_answer_probability": scores_diff_json[k]}                 for k, v i...

[View in documentation](run_qa_beam_search.py_docs.md)

### `null_score_diff_threshold`

Occurrences: 1

Context: ...f the examples do not have an answer."}     )     null_score_diff_threshold: float = field(         default=0.0,         meta...

[View in documentation](run_qa_beam_search.py_docs.md)

### `num_proc`

Occurrences: 3

Context: ...es,                 batched=True,                 num_proc=data_args.preprocessing_num_workers,             ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `offset_mapping`

Occurrences: 6

Context: ...te the start_positions and end_positions.         offset_mapping = tokenized_examples.pop("offset_mapping")       ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `only_first`

Occurrences: 2

Context: ...   truncation="only_second" if pad_on_right else "only_first",             max_length=max_seq_length,         ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `only_second`

Occurrences: 2

Context: ...se question_column_name],             truncation="only_second" if pad_on_right else "only_first",             m...

[View in documentation](run_qa_beam_search.py_docs.md)

### `output_dir`

Occurrences: 2

Context: ...    end_n_top=model.config.end_n_top,             output_dir=training_args.output_dir,             log_level=l...

[View in documentation](run_qa_beam_search.py_docs.md)

### `overflow_to_sample_mapping`

Occurrences: 2

Context: ...         sample_mapping = tokenized_examples.pop("overflow_to_sample_mapping")         # The offset mappings will give us a ma...

[View in documentation](run_qa_beam_search.py_docs.md)

### `overwrite_cache`

Occurrences: 4

Context: ...est the perplexity on (a text file)."},     )     overwrite_cache: bool = field(         default=False, metadata={"...

[View in documentation](run_qa_beam_search.py_docs.md)

### `p_mask`

Occurrences: 9

Context: ...      # The special tokens will help us build the p_mask (which indicates the tokens that can't be in answ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `pad_on_right`

Occurrences: 9

Context: ... do (question|context) or (context|question).     pad_on_right = tokenizer.padding_side == "right"      if data_...

[View in documentation](run_qa_beam_search.py_docs.md)

### `pad_to_max_length`

Occurrences: 2

Context: ...ll be padded."             )         },     )     pad_to_max_length: bool = field(         default=True,         meta...

[View in documentation](run_qa_beam_search.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 1

Context: ...h         else DataCollatorWithPadding(tokenizer, pad_to_multiple_of=8 if training_args.fp16 else None)     )      # P...

[View in documentation](run_qa_beam_search.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ... (context|question).     pad_on_right = tokenizer.padding_side == "right"      if data_args.max_seq_length > tok...

[View in documentation](run_qa_beam_search.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ...         + f"distributed training: {training_args.parallel_mode.value == 'distributed'}, 16-bits training: {train...

[View in documentation](run_qa_beam_search.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_args_into_dataclasses()      # Setup logging     logging.basicConfig(  ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:...

[View in documentation](run_qa_beam_search.py_docs.md)

### `post_process_function`

Occurrences: 1

Context: ...zer,         data_collator=data_collator,         post_process_function=post_processing_function,         compute_metrics...

[View in documentation](run_qa_beam_search.py_docs.md)

### `post_processing_function`

Occurrences: 2

Context: ... else None)     )      # Post-processing:     def post_processing_function(examples, features, predictions, stage="eval"):  ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `postprocess_qa_predictions_with_beam_search`

Occurrences: 2

Context: ...ort QuestionAnsweringTrainer from utils_qa import postprocess_qa_predictions_with_beam_search  import transformers from transformers import (  ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `predict_dataset`

Occurrences: 7

Context: ...diction dataset map pre-processing"):             predict_dataset = predict_examples.map(                 prepare_v...

[View in documentation](run_qa_beam_search.py_docs.md)

### `predict_examples`

Occurrences: 5

Context: ...r("--do_predict requires a test dataset")         predict_examples = raw_datasets["test"]         if data_args.max_p...

[View in documentation](run_qa_beam_search.py_docs.md)

### `predict_samples`

Occurrences: 1

Context: ...e len(predict_dataset)         )         metrics["predict_samples"] = min(max_predict_samples, len(predict_dataset)...

[View in documentation](run_qa_beam_search.py_docs.md)

### `prediction_text`

Occurrences: 2

Context: ...matted_predictions = [                 {"id": k, "prediction_text": v, "no_answer_probability": scores_diff_json[k]...

[View in documentation](run_qa_beam_search.py_docs.md)

### `prepare_train_features`

Occurrences: 2

Context: ...max_length)      # Training preprocessing     def prepare_train_features(examples):         # Some of the questions have l...

[View in documentation](run_qa_beam_search.py_docs.md)

### `prepare_validation_features`

Occurrences: 3

Context: ...samples))      # Validation preprocessing     def prepare_validation_features(examples):         # Tokenize our examples with t...

[View in documentation](run_qa_beam_search.py_docs.md)

### `preprocessing_num_workers`

Occurrences: 4

Context: ...e cached training and evaluation sets"}     )     preprocessing_num_workers: Optional[int] = field(         default=None,    ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...mples if training_args.do_eval else None,         processing_class=tokenizer,         data_collator=data_collator,  ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ..."] = data_args.dataset_name      if training_args.push_to_hub:         trainer.push_to_hub(**kwargs)     else: ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `question_column_name`

Occurrences: 7

Context: ...umn_names = raw_datasets["test"].column_names     question_column_name = "question" if "question" in column_names else c...

[View in documentation](run_qa_beam_search.py_docs.md)

### `raw_datasets`

Occurrences: 11

Context: ...ading and loading a dataset from the hub.         raw_datasets = load_dataset(             data_args.dataset_nam...

[View in documentation](run_qa_beam_search.py_docs.md)

### `remove_columns`

Occurrences: 3

Context: ...a_args.preprocessing_num_workers,                 remove_columns=column_names,                 load_from_cache_fil...

[View in documentation](run_qa_beam_search.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   # Will error if the minimal version of Transfor...

[View in documentation](run_qa_beam_search.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 3

Context: ...       checkpoint = None         if training_args.resume_from_checkpoint is not None:             checkpoint = training_ar...

[View in documentation](run_qa_beam_search.py_docs.md)

### `return_offsets_mapping`

Occurrences: 2

Context: ...      return_overflowing_tokens=True,             return_offsets_mapping=True,             return_special_tokens_mask=True...

[View in documentation](run_qa_beam_search.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 2

Context: ...         stride=data_args.doc_stride,             return_overflowing_tokens=True,             return_offsets_mapping=True,   ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 2

Context: ...         return_offsets_mapping=True,             return_special_tokens_mask=True,             return_token_type_ids=True,    ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `return_token_type_ids`

Occurrences: 2

Context: ...     return_special_tokens_mask=True,             return_token_type_ids=True,             padding="max_length",         )...

[View in documentation](run_qa_beam_search.py_docs.md)

### `sample_index`

Occurrences: 4

Context: ...example containing this span of text.             sample_index = sample_mapping[i]             answers = example...

[View in documentation](run_qa_beam_search.py_docs.md)

### `sample_mapping`

Occurrences: 4

Context: ...ing example. This key gives us just that.         sample_mapping = tokenized_examples.pop("overflow_to_sample_mapp...

[View in documentation](run_qa_beam_search.py_docs.md)

### `save_metrics`

Occurrences: 3

Context: ...ner.log_metrics("train", metrics)         trainer.save_metrics("train", metrics)         trainer.save_state()   ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...esume_from_checkpoint=checkpoint)         trainer.save_model()  # Saves the tokenizer too for easy upload     ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...er.save_metrics("train", metrics)         trainer.save_state()      # Evaluation     if training_args.do_eval:...

[View in documentation](run_qa_beam_search.py_docs.md)

### `scores_diff_json`

Occurrences: 2

Context: ...ers in the original context.         predictions, scores_diff_json = postprocess_qa_predictions_with_beam_search(   ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `sequence_ids`

Occurrences: 9

Context: ...he context and what is the question).             sequence_ids = tokenized_examples["token_type_ids"][i]        ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...LNetTokenizerFast,     default_data_collator,     set_seed, ) from transformers.utils import check_min_versi...

[View in documentation](run_qa_beam_search.py_docs.md)

### `set_verbosity`

Occurrences: 2

Context: ...er.setLevel(log_level)     datasets.utils.logging.set_verbosity(log_level)     transformers.utils.logging.set_ver...

[View in documentation](run_qa_beam_search.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... that default.         transformers.utils.logging.set_verbosity_info()      log_level = training_args.get_process_log_...

[View in documentation](run_qa_beam_search.py_docs.md)

### `should_log`

Occurrences: 1

Context: ...Handler(sys.stdout)],     )      if training_args.should_log:         # The default of training_args.log_level...

[View in documentation](run_qa_beam_search.py_docs.md)

### `special_tokens`

Occurrences: 6

Context: ...tes the tokens that can't be in answers).         special_tokens = tokenized_examples.pop("special_tokens_mask")  ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `special_tokens_mask`

Occurrences: 2

Context: ...         special_tokens = tokenized_examples.pop("special_tokens_mask")          # Let's label those examples!         ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `start_char`

Occurrences: 4

Context: ... index of the answer in the text.                 start_char = answers["answer_start"][0]                 end_...

[View in documentation](run_qa_beam_search.py_docs.md)

### `start_n_top`

Occurrences: 2

Context: ...r_length=data_args.max_answer_length,             start_n_top=model.config.start_n_top,             end_n_top=m...

[View in documentation](run_qa_beam_search.py_docs.md)

### `start_positions`

Occurrences: 5

Context: ... context. This will         # help us compute the start_positions and end_positions.         offset_mapping = token...

[View in documentation](run_qa_beam_search.py_docs.md)

### `test_file`

Occurrences: 8

Context: ...ate the perplexity on (a text file)."},     )     test_file: Optional[str] = field(         default=None,    ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `token`

Occurrences: 21

Context: ...branch name, tag name or commit id)."},     )     token: str = field(         default=None,         metad...

[View in documentation](run_qa_beam_search.py_docs.md)

### `token_end_index`

Occurrences: 8

Context: ... of the current span in the text.                 token_end_index = len(input_ids) - 1                 while sequen...

[View in documentation](run_qa_beam_search.py_docs.md)

### `token_start_index`

Occurrences: 9

Context: ... of the current span in the text.                 token_start_index = 0                 while sequence_ids[token_star...

[View in documentation](run_qa_beam_search.py_docs.md)

### `token_type_ids`

Occurrences: 2

Context: ...).             sequence_ids = tokenized_examples["token_type_ids"][i]             for k, s in enumerate(special_to...

[View in documentation](run_qa_beam_search.py_docs.md)

### `tokenized_examples`

Occurrences: 37

Context: ... bit the context of the previous feature.         tokenized_examples = tokenizer(             examples[question_column...

[View in documentation](run_qa_beam_search.py_docs.md)

### `tokenizer_name`

Occurrences: 3

Context: ...or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field(         default=None, met...

[View in documentation](run_qa_beam_search.py_docs.md)

### `train_dataset`

Occurrences: 13

Context: ...or("--do_train requires a train dataset")         train_dataset = raw_datasets["train"]         if data_args.max_...

[View in documentation](run_qa_beam_search.py_docs.md)

### `train_file`

Occurrences: 8

Context: ...ocal machine."             )         },     )     train_file: Optional[str] = field(default=None, metadata={"h...

[View in documentation](run_qa_beam_search.py_docs.md)

### `train_result`

Occurrences: 2

Context: ...nt = training_args.resume_from_checkpoint         train_result = trainer.train(resume_from_checkpoint=checkpoint...

[View in documentation](run_qa_beam_search.py_docs.md)

### `train_samples`

Occurrences: 1

Context: ...lse len(train_dataset)         )         metrics["train_samples"] = min(max_train_samples, len(train_dataset))   ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `trainer_qa`

Occurrences: 1

Context: ...t evaluate from datasets import load_dataset from trainer_qa import QuestionAnsweringTrainer from utils_qa imp...

[View in documentation](run_qa_beam_search.py_docs.md)

### `training_args`

Occurrences: 33

Context: ... # See all possible arguments in src/transformers/training_args.py     # or by passing the --help flag to this sc...

[View in documentation](run_qa_beam_search.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...stprocess_qa_predictions_with_beam_search  import transformers from transformers import (     DataCollatorWithPa...

[View in documentation](run_qa_beam_search.py_docs.md)

### `transformers.utils`

Occurrences: 6

Context: ...,     default_data_collator,     set_seed, ) from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_qa_beam_search.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   # Will error if the mini...

[View in documentation](run_qa_beam_search.py_docs.md)

### `trust_remote_code`

Occurrences: 3

Context: ...et to use (via the datasets library)."}     )     trust_remote_code: bool = field(         default=False,         met...

[View in documentation](run_qa_beam_search.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sys from dataclasses import dataclass, field from typing import Optional  import datasets import evaluate ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `utils_qa`

Occurrences: 1

Context: ...m trainer_qa import QuestionAnsweringTrainer from utils_qa import postprocess_qa_predictions_with_beam_searc...

[View in documentation](run_qa_beam_search.py_docs.md)

### `validation_file`

Occurrences: 8

Context: ...he input training data file (a text file)."})     validation_file: Optional[str] = field(         default=None,    ...

[View in documentation](run_qa_beam_search.py_docs.md)

### `whole`

Occurrences: 1

Context: ...ot None:             # We will select sample from whole data             predict_examples = predict_examp...

[View in documentation](run_qa_beam_search.py_docs.md)

### `xla_spawn`

Occurrences: 1

Context: ...del_card(**kwargs)   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   if __name__ == "__main__":   ...

[View in documentation](run_qa_beam_search.py_docs.md)

