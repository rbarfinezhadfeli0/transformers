# Keywords: run_seq2seq_qa.py

**File**: `examples/pytorch/question-answering/run_seq2seq_qa.py`
**Keywords extracted**: 165

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...mport transformers from transformers import (     AutoConfig,     AutoModelForSeq2SeqLM,     AutoTokenizer,   ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ... (     AutoConfig,     AutoModelForSeq2SeqLM,     AutoTokenizer,     DataCollatorForSeq2Seq,     HfArgumentParser...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `DataFrame`

Occurrences: 1

Context: ...r custom dataset (from files, python dict, pandas DataFrame, etc) at     # https://huggingface.co/docs/datase...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `DataTrainingArguments`

Occurrences: 2

Context: ...            )         },     )   @dataclass class DataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `EvalLoopOutput`

Occurrences: 2

Context: ...et_seed, ) from transformers.trainer_utils import EvalLoopOutput, EvalPrediction from transformers.utils import ch...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `EvalPrediction`

Occurrences: 3

Context: ...transformers.trainer_utils import EvalLoopOutput, EvalPrediction from transformers.utils import check_min_version ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `HfArgumentParser`

Occurrences: 2

Context: ...   AutoTokenizer,     DataCollatorForSeq2Seq,     HfArgumentParser,     Seq2SeqTrainingArguments,     set_seed, ) fr...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2021 The HuggingFace Team All rights reserved. # # Licensed under the ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `ModelArguments`

Occurrences: 2

Context: ... = logging.getLogger(__name__)   @dataclass class ModelArguments:     """     Arguments pertaining to which model/...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `Optional`

Occurrences: 18

Context: ...lasses import dataclass, field from typing import Optional  import datasets import evaluate import numpy as ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `QuestionAnsweringSeq2SeqTrainer`

Occurrences: 2

Context: ...mport load_dataset from trainer_seq2seq_qa import QuestionAnsweringSeq2SeqTrainer  import transformers from transformers import (  ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )      if training_args.should_...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...lf.test_file is None         ):             raise ValueError("Need either a dataset name or a training/validat...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `__post_init__`

Occurrences: 1

Context: ...ss computation or not."         },     )      def __post_init__(self):         if (             self.dataset_name...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `_mp_fn`

Occurrences: 1

Context: ...name          trainer.push_to_hub(**kwargs)   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   i...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `answer_column`

Occurrences: 13

Context: ... questions (for question answering)."},     )     answer_column: Optional[str] = field(         default="answers"...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...r.pad_token_id)         decoded_preds = tokenizer.batch_decode(preds, skip_special_tokens=True)          # Build...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `cache_dir`

Occurrences: 13

Context: ...or path if not the same as model_name"}     )     cache_dir: Optional[str] = field(         default=None,    ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...ut, EvalPrediction from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `class`

Occurrences: 2

Context: ...logger = logging.getLogger(__name__)   @dataclass class ModelArguments:     """     Arguments pertaining ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `column_names`

Occurrences: 18

Context: ...d targets.     if training_args.do_train:         column_names = raw_datasets["train"].column_names     elif tra...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `compute_metrics`

Occurrences: 3

Context: ...d", cache_dir=model_args.cache_dir     )      def compute_metrics(p: EvalPrediction):         return metric.compute...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `config_name`

Occurrences: 3

Context: ...identifier from huggingface.co/models"}     )     config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `context_column`

Occurrences: 12

Context: ...et to use (via the datasets library)."}     )     context_column: Optional[str] = field(         default="context"...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `data_args`

Occurrences: 68

Context: ...arse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_file(json_file...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `data_collator`

Occurrences: 3

Context: ...ad_token_for_loss else tokenizer.pad_token_id     data_collator = DataCollatorForSeq2Seq(         tokenizer,     ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `data_files`

Occurrences: 6

Context: ...gs.trust_remote_code,         )     else:         data_files = {}         if data_args.train_file is not None:...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...ging import os import sys from dataclasses import dataclass, field from typing import Optional  import datase...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...mments.  import logging import os import sys from dataclasses import dataclass, field from typing import Option...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `dataset`

Occurrences: 21

Context: ... default=None, metadata={"help": "The name of the dataset to use (via the datasets library)."}     )     da...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `dataset_args`

Occurrences: 1

Context: ..._config_name is not None:                 kwargs["dataset_args"] = data_args.dataset_config_name                ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `dataset_columns`

Occurrences: 7

Context: ...     # Get the column names for input/target.     dataset_columns = question_answering_column_name_mapping.get(data...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `dataset_config_name`

Occurrences: 5

Context: ...et to use (via the datasets library)."}     )     dataset_config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `dataset_name`

Occurrences: 9

Context: ...put our model for training and eval.     """      dataset_name: Optional[str] = field(         default=None, met...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `dataset_tags`

Occurrences: 1

Context: ...rgs.dataset_name is not None:             kwargs["dataset_tags"] = data_args.dataset_name             if data_ar...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `datasets`

Occurrences: 18

Context: ...aclass, field from typing import Optional  import datasets import evaluate import numpy as np from datasets ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `decoded_preds`

Occurrences: 2

Context: ...s != -100, preds, tokenizer.pad_token_id)         decoded_preds = tokenizer.batch_decode(preds, skip_special_toke...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `decoder_start_token_id`

Occurrences: 2

Context: ...n_embeddings(len(tokenizer))      if model.config.decoder_start_token_id is None:         raise ValueError("Make sure that...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `do_eval`

Occurrences: 7

Context: ...sets["train"].column_names     elif training_args.do_eval:         column_names = raw_datasets["validation"...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `do_predict`

Occurrences: 5

Context: ..."validation"].column_names     elif training_args.do_predict:         column_names = raw_datasets["test"].colu...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `do_train`

Occurrences: 6

Context: ...tokenize inputs and targets.     if training_args.do_train:         column_names = raw_datasets["train"].col...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `doc_stride`

Occurrences: 1

Context: ...gative=True`."             )         },     )     doc_stride: int = field(         default=128,         metada...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `embedding_size`

Occurrences: 2

Context: ...t a smaller embedding size, remove this test.     embedding_size = model.get_input_embeddings().weight.shape[0]   ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `enable_default_handler`

Occurrences: 1

Context: ...rbosity(log_level)     transformers.utils.logging.enable_default_handler()     transformers.utils.logging.enable_explicit_...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `enable_explicit_format`

Occurrences: 1

Context: ..._default_handler()     transformers.utils.logging.enable_explicit_format()      # Log on each process the small summary:  ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `eval_dataset`

Occurrences: 8

Context: ...idation dataset map pre-processing"):             eval_dataset = eval_examples.map(                 preprocess_v...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `eval_examples`

Occurrences: 7

Context: ...--do_eval requires a validation dataset")         eval_examples = raw_datasets["validation"]         if data_args...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `eval_samples`

Occurrences: 1

Context: ... not None else len(eval_dataset)         metrics["eval_samples"] = min(max_eval_samples, len(eval_dataset))     ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `evaluate`

Occurrences: 7

Context: ...om typing import Optional  import datasets import evaluate import numpy as np from datasets import load_data...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `example_id`

Occurrences: 4

Context: ...e context, so we keep the         # corresponding example_id and we will store the offset mappings.         mo...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `example_id_to_index`

Occurrences: 2

Context: ...ap example to its corresponding features.         example_id_to_index = {k: i for i, k in enumerate(examples["id"])}   ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `example_index`

Occurrences: 2

Context: ...  # Let's loop over all the examples!         for example_index, example in enumerate(examples):             # Th...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `feature_index`

Occurrences: 2

Context: ...re associated to the current example.             feature_index = feature_per_example[example_index]             ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `feature_per_example`

Occurrences: 2

Context: ... i for i, k in enumerate(examples["id"])}         feature_per_example = {example_id_to_index[feature["example_id"]]: i ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `files`

Occurrences: 4

Context: ...en to use as HTTP bearer authorization for remote files. If not specified, will use the token "          ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `finetuned_from`

Occurrences: 1

Context: ... if training_args.push_to_hub:         kwargs = {"finetuned_from": model_args.model_name_or_path, "tasks": "questi...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `formatted_predictions`

Occurrences: 3

Context: ...if data_args.version_2_with_negative:             formatted_predictions = [                 {"id": k, "prediction_text": ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...izer     #     # Distributed training:     # The .from_pretrained methods guarantee that only one local process can...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...d(         model_args.model_name_or_path,         from_tf=bool(".ckpt" in model_args.model_name_or_path),  ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `generate_input`

Occurrences: 2

Context: ...   answers = examples[answer_column]          def generate_input(_question, _context):             return " ".join...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `generation_max_length`

Occurrences: 2

Context: ...lts = {}     max_length = (         training_args.generation_max_length         if training_args.generation_max_length is...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `generation_num_beams`

Occurrences: 1

Context: ...ata_args.num_beams is not None else training_args.generation_num_beams     if training_args.do_eval:         logger.info...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ize, remove this test.     embedding_size = model.get_input_embeddings().weight.shape[0]     if len(tokenizer) > embeddi...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...t_verbosity_info()      log_level = training_args.get_process_log_level()     logger.setLevel(log_level)     datasets.uti...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `huggingface.co`

Occurrences: 4

Context: ...Path to pretrained model or model identifier from huggingface.co/models"}     )     config_name: Optional[str] = f...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `ignore_pad_token_for_loss`

Occurrences: 4

Context: ... ``predict``."             )         },     )     ignore_pad_token_for_loss: bool = field(         default=True,         meta...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `input_ids`

Occurrences: 7

Context: ...gs.ignore_pad_token_for_loss:             labels["input_ids"] = [                 [(l if l != tokenizer.pad_t...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `json_file`

Occurrences: 1

Context: ...data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:         m...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `label_ids`

Occurrences: 2

Context: ...c.compute(predictions=p.predictions, references=p.label_ids)      # Post-processing:     def post_processing_...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `label_pad_token_id`

Occurrences: 3

Context: ...ge(max_predict_samples))      # Data collator     label_pad_token_id = -100 if data_args.ignore_pad_token_for_loss els...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `label_smoothing`

Occurrences: 1

Context: ...om_labels"):         logger.warning(             "label_smoothing is enabled but the `prepare_decoder_input_ids_fro...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `label_smoothing_factor`

Occurrences: 1

Context: ...ad_to_max_length else False      if training_args.label_smoothing_factor > 0 and not hasattr(model, "prepare_decoder_input...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `labels_out`

Occurrences: 3

Context: ...ment the overflowing tokens to the labels         labels_out = []          for i in range(len(model_inputs["in...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ... evaluate import numpy as np from datasets import load_dataset from trainer_seq2seq_qa import QuestionAnsweringS...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `load_from_cache_file`

Occurrences: 3

Context: ...     remove_columns=column_names,                 load_from_cache_file=not data_args.overwrite_cache,                 de...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `loading_datasets`

Occurrences: 1

Context: ...tc) at     # https://huggingface.co/docs/datasets/loading_datasets.      # Load pretrained model and tokenizer     #...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `local_process_index`

Occurrences: 1

Context: ...r.warning(         f"Process rank: {training_args.local_process_index}, device: {training_args.device}, n_gpu: {trainin...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `log_level`

Occurrences: 5

Context: ...hould_log:         # The default of training_args.log_level is passive, so we set log level at info here to h...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `log_metrics`

Occurrences: 3

Context: ...ain_samples, len(train_dataset))          trainer.log_metrics("train", metrics)         trainer.save_metrics("t...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `logging`

Occurrences: 10

Context: .... Pointers for this are left as comments.  import logging import os import sys from dataclasses import data...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `main_process_first`

Occurrences: 3

Context: ...n feature from dataset         with training_args.main_process_first(desc="train dataset map pre-processing"):        ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `max_answer_length`

Occurrences: 8

Context: ...ll be padded."             )         },     )     max_answer_length: int = field(         default=30,         metadat...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `max_eval_samples`

Occurrences: 13

Context: ...value if set."             )         },     )     max_eval_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `max_length`

Occurrences: 11

Context: ...    "This argument is also used to override the ``max_length`` param of ``model.generate``, which is used "   ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `max_predict_samples`

Occurrences: 11

Context: ...value if set."             )         },     )     max_predict_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `max_seq_length`

Occurrences: 10

Context: ...cesses to use for the preprocessing."},     )     max_seq_length: int = field(         default=384,         metada...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `max_train_samples`

Occurrences: 13

Context: ...ower on TPU)."             )         },     )     max_train_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `metric_key_prefix`

Occurrences: 1

Context: ...luate(max_length=max_length, num_beams=num_beams, metric_key_prefix="eval")          max_eval_samples = data_args.max...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `model_args`

Occurrences: 30

Context: ...   # let's parse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_fil...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `model_inputs`

Occurrences: 10

Context: ...n_column, context_column, answer_column)          model_inputs = tokenizer(inputs, max_length=max_seq_length, pa...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `model_max_length`

Occurrences: 4

Context: ...   )      if data_args.max_seq_length > tokenizer.model_max_length:         logger.warning(             f"The max_se...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...Pretrained config name or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `model_name_or_path`

Occurrences: 6

Context: ...izer we are going to fine-tune from.     """      model_name_or_path: str = field(         metadata={"help": "Path to ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `model_revision`

Occurrences: 4

Context: ...d by the tokenizers library) or not."},     )     model_revision: str = field(         default="main",         met...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `n_best_size`

Occurrences: 1

Context: ... much stride to take between chunks."},     )     n_best_size: int = field(         default=20,         metadat...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}, "         + f"distributed...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `no_answer_probability`

Occurrences: 1

Context: ...                 {"id": k, "prediction_text": v, "no_answer_probability": 0.0} for k, v in predictions.items()           ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `null_score_diff_threshold`

Occurrences: 1

Context: ...f the examples do not have an answer."}     )     null_score_diff_threshold: float = field(         default=0.0,         meta...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `num_beams`

Occurrences: 6

Context: ...generate when looking for an answer."},     )     num_beams: Optional[int] = field(         default=None,    ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `num_proc`

Occurrences: 3

Context: ...on,                 batched=True,                 num_proc=data_args.preprocessing_num_workers,             ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... Optional  import datasets import evaluate import numpy as np from datasets import load_dataset from trai...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `overflow_to_sample_mapping`

Occurrences: 1

Context: ... that.         sample_mapping = model_inputs.pop("overflow_to_sample_mapping")          # For evaluation, we will need to conv...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `overwrite_cache`

Occurrences: 4

Context: ...ate the perplexity on (a text file)."},     )     overwrite_cache: bool = field(         default=False, metadata={"...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `pad_to_max_length`

Occurrences: 2

Context: ... ``predict``."             )         },     )     pad_to_max_length: bool = field(         default=True,         meta...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 1

Context: ...   label_pad_token_id=label_pad_token_id,         pad_to_multiple_of=8 if training_args.fp16 else None,     )      met...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `pad_token_id`

Occurrences: 6

Context: ...  # If we are padding here, replace all tokenizer.pad_token_id in the labels by -100 when we want to ignore     ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ...         + f"distributed training: {training_args.parallel_mode.value == 'distributed'}, 16-bits training: {train...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_args_into_dataclasses()      # Setup logging     logging.basicConfig(  ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `post_process_function`

Occurrences: 1

Context: ...ing_args.predict_with_generate else None,         post_process_function=post_processing_function,     )      # Training  ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `post_processing_function`

Occurrences: 2

Context: ...nces=p.label_ids)      # Post-processing:     def post_processing_function(         examples: datasets.Dataset, features: da...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `predict_dataset`

Occurrences: 7

Context: ...diction dataset map pre-processing"):             predict_dataset = predict_examples.map(                 preproces...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `predict_examples`

Occurrences: 5

Context: ...r("--do_predict requires a test dataset")         predict_examples = raw_datasets["test"]         if data_args.max_p...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `predict_samples`

Occurrences: 1

Context: ...e len(predict_dataset)         )         metrics["predict_samples"] = min(max_predict_samples, len(predict_dataset)...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `predict_with_generate`

Occurrences: 1

Context: ... compute_metrics=compute_metrics if training_args.predict_with_generate else None,         post_process_function=post_pro...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `prediction_text`

Occurrences: 2

Context: ...matted_predictions = [                 {"id": k, "prediction_text": v, "no_answer_probability": 0.0} for k, v in pr...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 2

Context: ...abel_smoothing_factor > 0 and not hasattr(model, "prepare_decoder_input_ids_from_labels"):         logger.warning(             "label_smo...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `preprocess_function`

Occurrences: 2

Context: ... answers]         return inputs, targets      def preprocess_function(examples):         inputs, targets = preprocess_s...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `preprocess_squad_batch`

Occurrences: 3

Context: ..._seq_length, tokenizer.model_max_length)      def preprocess_squad_batch(         examples,         question_column: str, ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `preprocess_validation_function`

Occurrences: 3

Context: ...el_inputs      # Validation preprocessing     def preprocess_validation_function(examples):         inputs, targets = preprocess_s...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `preprocessing_num_workers`

Occurrences: 4

Context: ...e cached training and evaluation sets"}     )     preprocessing_num_workers: Optional[int] = field(         default=None,    ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...mples if training_args.do_eval else None,         processing_class=tokenizer,         data_collator=data_collator,  ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...metrics("predict", metrics)      if training_args.push_to_hub:         kwargs = {"finetuned_from": model_args.m...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `question_answering_column_name_mapping`

Occurrences: 2

Context: ....val_max_answer_length = self.max_answer_length   question_answering_column_name_mapping = {     "squad_v2": ("question", "context", "answ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `question_column`

Occurrences: 12

Context: ...e contexts (for question answering)."},     )     question_column: Optional[str] = field(         default="question...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `raw_datasets`

Occurrences: 11

Context: ...ading and loading a dataset from the hub.         raw_datasets = load_dataset(             data_args.dataset_nam...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `remove_columns`

Occurrences: 3

Context: ...a_args.preprocessing_num_workers,                 remove_columns=column_names,                 load_from_cache_fil...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   # Will error if the minimal version of Transfor...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...if len(tokenizer) > embedding_size:         model.resize_token_embeddings(len(tokenizer))      if model.config.decoder_star...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 3

Context: ...       checkpoint = None         if training_args.resume_from_checkpoint is not None:             checkpoint = training_ar...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `return_offsets_mapping`

Occurrences: 1

Context: ...      return_overflowing_tokens=True,             return_offsets_mapping=True,         )         # Tokenize targets with t...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 1

Context: ...padding,             truncation=True,             return_overflowing_tokens=True,             return_offsets_mapping=True,   ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `sample_index`

Occurrences: 3

Context: ...example containing this span of text.             sample_index = sample_mapping[i]             model_inputs["exa...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `sample_mapping`

Occurrences: 2

Context: ...ing example. This key gives us just that.         sample_mapping = model_inputs.pop("overflow_to_sample_mapping") ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `save_metrics`

Occurrences: 3

Context: ...ner.log_metrics("train", metrics)         trainer.save_metrics("train", metrics)         trainer.save_state()   ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...esume_from_checkpoint=checkpoint)         trainer.save_model()  # Saves the tokenizer too for easy upload     ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...er.save_metrics("train", metrics)         trainer.save_state()      # Evaluation     results = {}     max_leng...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `scratch`

Occurrences: 1

Context: ...id index errors. If you are creating a model from scratch     # on a small vocab and want a smaller embeddi...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...ArgumentParser,     Seq2SeqTrainingArguments,     set_seed, ) from transformers.trainer_utils import EvalLoo...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `set_verbosity`

Occurrences: 2

Context: ...er.setLevel(log_level)     datasets.utils.logging.set_verbosity(log_level)     transformers.utils.logging.set_ver...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... that default.         transformers.utils.logging.set_verbosity_info()      log_level = training_args.get_process_log_...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `should_log`

Occurrences: 1

Context: ...Handler(sys.stdout)],     )      if training_args.should_log:         # The default of training_args.log_level...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `skip_special_tokens`

Occurrences: 1

Context: ...    decoded_preds = tokenizer.batch_decode(preds, skip_special_tokens=True)          # Build a map example to its corre...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `test_file`

Occurrences: 9

Context: ...ate the perplexity on (a text file)."},     )     test_file: Optional[str] = field(         default=None,    ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `text_target`

Occurrences: 4

Context: ... truncation=True)         # Tokenize targets with text_target=...         labels = tokenizer(text_target=target...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `tokenizer_name`

Occurrences: 3

Context: ...or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field(         default=None, met...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `train_dataset`

Occurrences: 13

Context: ...or("--do_train requires a train dataset")         train_dataset = raw_datasets["train"]         if data_args.max_...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `train_file`

Occurrences: 8

Context: ...he answers (for question answering)."},     )     train_file: Optional[str] = field(default=None, metadata={"h...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `train_result`

Occurrences: 2

Context: ...nt = training_args.resume_from_checkpoint         train_result = trainer.train(resume_from_checkpoint=checkpoint...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `train_samples`

Occurrences: 1

Context: ...lse len(train_dataset)         )         metrics["train_samples"] = min(max_train_samples, len(train_dataset))   ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `trainer_seq2seq_qa`

Occurrences: 1

Context: ...umpy as np from datasets import load_dataset from trainer_seq2seq_qa import QuestionAnsweringSeq2SeqTrainer  import tr...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ...iningArguments,     set_seed, ) from transformers.trainer_utils import EvalLoopOutput, EvalPrediction from transf...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `training_args`

Occurrences: 38

Context: ... # See all possible arguments in src/transformers/training_args.py     # or by passing the --help flag to this sc...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `transformers`

Occurrences: 10

Context: ...qa import QuestionAnsweringSeq2SeqTrainer  import transformers from transformers import (     AutoConfig,     Au...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `transformers.trainer_utils`

Occurrences: 1

Context: ...   Seq2SeqTrainingArguments,     set_seed, ) from transformers.trainer_utils import EvalLoopOutput, EvalPrediction from transf...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `transformers.utils`

Occurrences: 6

Context: ..._utils import EvalLoopOutput, EvalPrediction from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_seq2seq_qa.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   # Will error if the mini...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `trust_remote_code`

Occurrences: 9

Context: ...uggingface`)."             )         },     )     trust_remote_code: bool = field(         default=False,         met...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sys from dataclasses import dataclass, field from typing import Optional  import datasets import evaluate ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...,         cache_dir=model_args.cache_dir,         use_fast=model_args.use_fast_tokenizer,         revision=m...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `use_fast_tokenizer`

Occurrences: 2

Context: ...odels downloaded from huggingface.co"},     )     use_fast_tokenizer: bool = field(         default=True,         meta...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `val_max_answer_length`

Occurrences: 4

Context: ... one another."             )         },     )     val_max_answer_length: Optional[int] = field(         default=None,    ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `validation_file`

Occurrences: 8

Context: ...he input training data file (a text file)."})     validation_file: Optional[str] = field(         default=None,    ...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `whole`

Occurrences: 3

Context: ...ot None:             # We will select sample from whole data if argument is specified             max_tra...

[View in documentation](run_seq2seq_qa.py_docs.md)

### `xla_spawn`

Occurrences: 1

Context: ...h_to_hub(**kwargs)   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   if __name__ == "__main__":   ...

[View in documentation](run_seq2seq_qa.py_docs.md)

