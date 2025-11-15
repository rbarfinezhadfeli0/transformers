# Keywords: run_summarization.py

**File**: `examples/pytorch/summarization/run_summarization.py`
**Keywords extracted**: 175

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...mport transformers from transformers import (     AutoConfig,     AutoModelForSeq2SeqLM,     AutoTokenizer,   ...

[View in documentation](run_summarization.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ... (     AutoConfig,     AutoModelForSeq2SeqLM,     AutoTokenizer,     DataCollatorForSeq2Seq,     HfArgumentParser...

[View in documentation](run_summarization.py_docs.md)

### `DataFrame`

Occurrences: 1

Context: ...r custom dataset (from files, python dict, pandas DataFrame, etc) at     # https://huggingface.co/docs/datase...

[View in documentation](run_summarization.py_docs.md)

### `DataTrainingArguments`

Occurrences: 2

Context: ...            )         },     )   @dataclass class DataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](run_summarization.py_docs.md)

### `FileLock`

Occurrences: 2

Context: ...datasets import load_dataset from filelock import FileLock  import transformers from transformers import (  ...

[View in documentation](run_summarization.py_docs.md)

### `HfArgumentParser`

Occurrences: 2

Context: ...   AutoTokenizer,     DataCollatorForSeq2Seq,     HfArgumentParser,     MBart50Tokenizer,     MBart50TokenizerFast, ...

[View in documentation](run_summarization.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](run_summarization.py_docs.md)

### `LookupError`

Occurrences: 2

Context: ...y:     nltk.data.find("tokenizers/punkt") except (LookupError, OSError):     if is_offline_mode():         rais...

[View in documentation](run_summarization.py_docs.md)

### `ModelArguments`

Occurrences: 2

Context: ...kenizer, MBart50TokenizerFast]   @dataclass class ModelArguments:     """     Arguments pertaining to which model/...

[View in documentation](run_summarization.py_docs.md)

### `Optional`

Occurrences: 23

Context: ...lasses import dataclass, field from typing import Optional  import datasets import evaluate import nltk  # H...

[View in documentation](run_summarization.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )      if training_args.should_...

[View in documentation](run_summarization.py_docs.md)

### `ValueError`

Occurrences: 8

Context: ...lf.test_file is None         ):             raise ValueError("Need either a dataset name or a training, valida...

[View in documentation](run_summarization.py_docs.md)

### `__post_init__`

Occurrences: 1

Context: ...e token)"             )         },     )      def __post_init__(self):         if (             self.dataset_name...

[View in documentation](run_summarization.py_docs.md)

### `_mp_fn`

Occurrences: 1

Context: ...te_model_card(**kwargs)      return results   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   i...

[View in documentation](run_summarization.py_docs.md)

### `amazon_reviews_multi`

Occurrences: 1

Context: ...rget_length   summarization_name_mapping = {     "amazon_reviews_multi": ("review_body", "review_title"),     "big_paten...

[View in documentation](run_summarization.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...r.pad_token_id)         decoded_preds = tokenizer.batch_decode(preds, skip_special_tokens=True)         labels =...

[View in documentation](run_summarization.py_docs.md)

### `big_patent`

Occurrences: 1

Context: ...ews_multi": ("review_body", "review_title"),     "big_patent": ("description", "abstract"),     "cnn_dailymail...

[View in documentation](run_summarization.py_docs.md)

### `cache_dir`

Occurrences: 13

Context: ...or path if not the same as model_name"}     )     cache_dir: Optional[str] = field(         default=None,    ...

[View in documentation](run_summarization.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...s,     set_seed, ) from transformers.utils import check_min_version, is_offline_mode from transformers.utils.versions...

[View in documentation](run_summarization.py_docs.md)

### `class`

Occurrences: 2

Context: ...rt50Tokenizer, MBart50TokenizerFast]   @dataclass class ModelArguments:     """     Arguments pertaining ...

[View in documentation](run_summarization.py_docs.md)

### `clean_up_tokenization_spaces`

Occurrences: 1

Context: ...           predictions, skip_special_tokens=True, clean_up_tokenization_spaces=True                 )                 prediction...

[View in documentation](run_summarization.py_docs.md)

### `cnn_dailymail`

Occurrences: 1

Context: ...  "big_patent": ("description", "abstract"),     "cnn_dailymail": ("article", "highlights"),     "orange_sum": ("...

[View in documentation](run_summarization.py_docs.md)

### `column_names`

Occurrences: 15

Context: ...or("--do_train requires a train dataset")         column_names = raw_datasets["train"].column_names     elif tra...

[View in documentation](run_summarization.py_docs.md)

### `compute_metrics`

Occurrences: 3

Context: ...in labels]          return preds, labels      def compute_metrics(eval_preds):         preds, labels = eval_preds  ...

[View in documentation](run_summarization.py_docs.md)

### `config_name`

Occurrences: 3

Context: ...identifier from huggingface.co/models"}     )     config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_summarization.py_docs.md)

### `convert_tokens_to_ids`

Occurrences: 1

Context: ...  model.config.decoder_start_token_id = tokenizer.convert_tokens_to_ids(data_args.lang)      if model.config.decoder_star...

[View in documentation](run_summarization.py_docs.md)

### `count_nonzero`

Occurrences: 1

Context: ... in result.items()}         prediction_lens = [np.count_nonzero(pred != tokenizer.pad_token_id) for pred in preds...

[View in documentation](run_summarization.py_docs.md)

### `create_model_card`

Occurrences: 1

Context: ...r.push_to_hub(**kwargs)     else:         trainer.create_model_card(**kwargs)      return results   def _mp_fn(index)...

[View in documentation](run_summarization.py_docs.md)

### `data_args`

Occurrences: 73

Context: ...arse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_file(json_file...

[View in documentation](run_summarization.py_docs.md)

### `data_collator`

Occurrences: 3

Context: ...ad_token_for_loss else tokenizer.pad_token_id     data_collator = DataCollatorForSeq2Seq(         tokenizer,     ...

[View in documentation](run_summarization.py_docs.md)

### `data_files`

Occurrences: 6

Context: ...gs.trust_remote_code,         )     else:         data_files = {}         if data_args.train_file is not None:...

[View in documentation](run_summarization.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...ging import os import sys from dataclasses import dataclass, field from typing import Optional  import datase...

[View in documentation](run_summarization.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...mments.  import logging import os import sys from dataclasses import dataclass, field from typing import Option...

[View in documentation](run_summarization.py_docs.md)

### `dataset_args`

Occurrences: 1

Context: ...aset_config_name is not None:             kwargs["dataset_args"] = data_args.dataset_config_name             kwa...

[View in documentation](run_summarization.py_docs.md)

### `dataset_columns`

Occurrences: 5

Context: ...     # Get the column names for input/target.     dataset_columns = summarization_name_mapping.get(data_args.datase...

[View in documentation](run_summarization.py_docs.md)

### `dataset_config_name`

Occurrences: 5

Context: ...et to use (via the datasets library)."}     )     dataset_config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_summarization.py_docs.md)

### `dataset_metrics`

Occurrences: 2

Context: ... eval_ds in eval_dataset.items():                 dataset_metrics = trainer.evaluate(eval_dataset=eval_ds, metric_k...

[View in documentation](run_summarization.py_docs.md)

### `dataset_name`

Occurrences: 9

Context: ...={"help": "Language id for summarization."})      dataset_name: Optional[str] = field(         default=None, met...

[View in documentation](run_summarization.py_docs.md)

### `dataset_tags`

Occurrences: 1

Context: ...ta_args.dataset_name is not None:         kwargs["dataset_tags"] = data_args.dataset_name         if data_args.d...

[View in documentation](run_summarization.py_docs.md)

### `datasets`

Occurrences: 16

Context: ...ormers.git", #     "accelerate >= 0.12.0", #     "datasets >= 1.8.0", #     "sentencepiece != 0.1.92", #    ...

[View in documentation](run_summarization.py_docs.md)

### `decoded_labels`

Occurrences: 4

Context: ... != -100, labels, tokenizer.pad_token_id)         decoded_labels = tokenizer.batch_decode(labels, skip_special_tok...

[View in documentation](run_summarization.py_docs.md)

### `decoded_preds`

Occurrences: 4

Context: ...s != -100, preds, tokenizer.pad_token_id)         decoded_preds = tokenizer.batch_decode(preds, skip_special_toke...

[View in documentation](run_summarization.py_docs.md)

### `decoder_start_token_id`

Occurrences: 6

Context: ...n to force as the first generated token after the decoder_start_token_id. "                 "Useful for multilingual model...

[View in documentation](run_summarization.py_docs.md)

### `do_eval`

Occurrences: 6

Context: ...sets["train"].column_names     elif training_args.do_eval:         if "validation" not in raw_datasets:    ...

[View in documentation](run_summarization.py_docs.md)

### `do_predict`

Occurrences: 5

Context: ..."validation"].column_names     elif training_args.do_predict:         if "test" not in raw_datasets:          ...

[View in documentation](run_summarization.py_docs.md)

### `do_train`

Occurrences: 6

Context: ...tokenize inputs and targets.     if training_args.do_train:         if "train" not in raw_datasets:         ...

[View in documentation](run_summarization.py_docs.md)

### `embedding_size`

Occurrences: 2

Context: ...t a smaller embedding size, remove this test.     embedding_size = model.get_input_embeddings().weight.shape[0]   ...

[View in documentation](run_summarization.py_docs.md)

### `enable_default_handler`

Occurrences: 1

Context: ...rbosity(log_level)     transformers.utils.logging.enable_default_handler()     transformers.utils.logging.enable_explicit_...

[View in documentation](run_summarization.py_docs.md)

### `enable_explicit_format`

Occurrences: 1

Context: ..._default_handler()     transformers.utils.logging.enable_explicit_format()      # Log on each process the small summary:  ...

[View in documentation](run_summarization.py_docs.md)

### `eval_dataset`

Occurrences: 13

Context: ..._length = data_args.val_max_target_length         eval_dataset = raw_datasets["validation"]         if data_args...

[View in documentation](run_summarization.py_docs.md)

### `eval_ds`

Occurrences: 2

Context: ...       metrics = {}             for eval_ds_name, eval_ds in eval_dataset.items():                 dataset_...

[View in documentation](run_summarization.py_docs.md)

### `eval_ds_name`

Occurrences: 2

Context: ..., dict):             metrics = {}             for eval_ds_name, eval_ds in eval_dataset.items():                ...

[View in documentation](run_summarization.py_docs.md)

### `eval_preds`

Occurrences: 2

Context: ...    return preds, labels      def compute_metrics(eval_preds):         preds, labels = eval_preds         if i...

[View in documentation](run_summarization.py_docs.md)

### `eval_samples`

Occurrences: 1

Context: ... not None else len(eval_dataset)         metrics["eval_samples"] = min(max_eval_samples, len(eval_dataset))     ...

[View in documentation](run_summarization.py_docs.md)

### `evaluate`

Occurrences: 9

Context: ...ltk", #     "py7zr", #     "torch >= 1.3", #     "evaluate", # ] # ///  """ Fine-tuning the library models f...

[View in documentation](run_summarization.py_docs.md)

### `extract_text`

Occurrences: 1

Context: ...pn_summary": ("article", "summary"),     "psc": ("extract_text", "summary_text"),     "samsum": ("dialogue", "su...

[View in documentation](run_summarization.py_docs.md)

### `filelock`

Occurrences: 1

Context: ...umpy as np from datasets import load_dataset from filelock import FileLock  import transformers from transfo...

[View in documentation](run_summarization.py_docs.md)

### `files`

Occurrences: 5

Context: ... TRANSFORMERS_OFFLINE first to download nltk data files"         )     with FileLock(".lock") as lock:   ...

[View in documentation](run_summarization.py_docs.md)

### `finetuned_from`

Occurrences: 1

Context: ...ter.write("\n".join(predictions))      kwargs = {"finetuned_from": model_args.model_name_or_path, "tasks": "summar...

[View in documentation](run_summarization.py_docs.md)

### `forced_bos_token`

Occurrences: 4

Context: ... source text (useful for T5 models)."}     )      forced_bos_token: Optional[str] = field(         default=None,    ...

[View in documentation](run_summarization.py_docs.md)

### `forced_bos_token_id`

Occurrences: 3

Context: ...vide this as --forced_bos_token argument.         forced_bos_token_id = (             tokenizer.lang_code_to_id[data_ar...

[View in documentation](run_summarization.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...izer     #     # Distributed training:     # The .from_pretrained methods guarantee that only one local process can...

[View in documentation](run_summarization.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...d(         model_args.model_name_or_path,         from_tf=bool(".ckpt" in model_args.model_name_or_path),  ...

[View in documentation](run_summarization.py_docs.md)

### `gen_len`

Occurrences: 1

Context: ....pad_token_id) for pred in preds]         result["gen_len"] = np.mean(prediction_lens)         return resul...

[View in documentation](run_summarization.py_docs.md)

### `generated_predictions`

Occurrences: 1

Context: ...on_file = os.path.join(training_args.output_dir, "generated_predictions.txt")                 with open(output_prediction...

[View in documentation](run_summarization.py_docs.md)

### `generation_max_length`

Occurrences: 3

Context: ...ng parameters of Seq2SeqTrainer     training_args.generation_max_length = (         training_args.generation_max_length  ...

[View in documentation](run_summarization.py_docs.md)

### `generation_num_beams`

Occurrences: 2

Context: ...rgs.val_max_target_length     )     training_args.generation_num_beams = (         data_args.num_beams if data_args.num_...

[View in documentation](run_summarization.py_docs.md)

### `get_input_embeddings`

Occurrences: 1

Context: ...ize, remove this test.     embedding_size = model.get_input_embeddings().weight.shape[0]     if len(tokenizer) > embeddi...

[View in documentation](run_summarization.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...t_verbosity_info()      log_level = training_args.get_process_log_level()     logger.setLevel(log_level)     datasets.uti...

[View in documentation](run_summarization.py_docs.md)

### `huggingface.co`

Occurrences: 4

Context: ...Path to pretrained model or model identifier from huggingface.co/models"}     )     config_name: Optional[str] = f...

[View in documentation](run_summarization.py_docs.md)

### `ignore_pad_token_for_loss`

Occurrences: 3

Context: ... ``predict``."             )         },     )     ignore_pad_token_for_loss: bool = field(         default=True,         meta...

[View in documentation](run_summarization.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...gs.ignore_pad_token_for_loss:             labels["input_ids"] = [                 [(l if l != tokenizer.pad_t...

[View in documentation](run_summarization.py_docs.md)

### `is_offline_mode`

Occurrences: 2

Context: ...from transformers.utils import check_min_version, is_offline_mode from transformers.utils.versions import require_v...

[View in documentation](run_summarization.py_docs.md)

### `is_world_process_zero`

Occurrences: 1

Context: ...e_metrics("predict", metrics)          if trainer.is_world_process_zero():             if training_args.predict_with_gene...

[View in documentation](run_summarization.py_docs.md)

### `json_file`

Occurrences: 1

Context: ...data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:         m...

[View in documentation](run_summarization.py_docs.md)

### `label_pad_token_id`

Occurrences: 3

Context: ... dataset",             )      # Data collator     label_pad_token_id = -100 if data_args.ignore_pad_token_for_loss els...

[View in documentation](run_summarization.py_docs.md)

### `label_smoothing`

Occurrences: 1

Context: ...om_labels"):         logger.warning(             "label_smoothing is enabled but the `prepare_decoder_input_ids_fro...

[View in documentation](run_summarization.py_docs.md)

### `label_smoothing_factor`

Occurrences: 1

Context: ...ad_to_max_length else False      if training_args.label_smoothing_factor > 0 and not hasattr(model, "prepare_decoder_input...

[View in documentation](run_summarization.py_docs.md)

### `lang_code_to_id`

Occurrences: 2

Context: ...  model.config.decoder_start_token_id = tokenizer.lang_code_to_id[data_args.lang]         else:             model.c...

[View in documentation](run_summarization.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ... early on import numpy as np from datasets import load_dataset from filelock import FileLock  import transformer...

[View in documentation](run_summarization.py_docs.md)

### `load_from_cache_file`

Occurrences: 3

Context: ...     remove_columns=column_names,                 load_from_cache_file=not data_args.overwrite_cache,                 de...

[View in documentation](run_summarization.py_docs.md)

### `loading_datasets`

Occurrences: 1

Context: ...tc) at     # https://huggingface.co/docs/datasets/loading_datasets.      # Load pretrained model and tokenizer     #...

[View in documentation](run_summarization.py_docs.md)

### `local_process_index`

Occurrences: 1

Context: ...r.warning(         f"Process rank: {training_args.local_process_index}, device: {training_args.device}, n_gpu: {trainin...

[View in documentation](run_summarization.py_docs.md)

### `log_level`

Occurrences: 5

Context: ...hould_log:         # The default of training_args.log_level is passive, so we set log level at info here to h...

[View in documentation](run_summarization.py_docs.md)

### `log_metrics`

Occurrences: 3

Context: ...ain_samples, len(train_dataset))          trainer.log_metrics("train", metrics)         trainer.save_metrics("t...

[View in documentation](run_summarization.py_docs.md)

### `logging`

Occurrences: 10

Context: .... Pointers for this are left as comments.  import logging import os import sys from dataclasses import data...

[View in documentation](run_summarization.py_docs.md)

### `main_process_first`

Occurrences: 3

Context: ...ge(max_train_samples))         with training_args.main_process_first(desc="train dataset map pre-processing"):        ...

[View in documentation](run_summarization.py_docs.md)

### `max_eval_samples`

Occurrences: 9

Context: ...value if set."             )         },     )     max_eval_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_summarization.py_docs.md)

### `max_length`

Occurrences: 5

Context: ...    "This argument is also used to override the ``max_length`` param of ``model.generate``, which is used "   ...

[View in documentation](run_summarization.py_docs.md)

### `max_position_embeddings`

Occurrences: 5

Context: ...efined")      if (         hasattr(model.config, "max_position_embeddings")         and model.config.max_position_embedding...

[View in documentation](run_summarization.py_docs.md)

### `max_predict_samples`

Occurrences: 9

Context: ...value if set."             )         },     )     max_predict_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_summarization.py_docs.md)

### `max_source_length`

Occurrences: 10

Context: ... automatically resize the position embeddings if `max_source_length` exceeds "                 "the model's position ...

[View in documentation](run_summarization.py_docs.md)

### `max_target_length`

Occurrences: 9

Context: ...ll be padded."             )         },     )     max_target_length: Optional[int] = field(         default=128,     ...

[View in documentation](run_summarization.py_docs.md)

### `max_train_samples`

Occurrences: 9

Context: ... bad for TPU."             )         },     )     max_train_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_summarization.py_docs.md)

### `metric_key_prefix`

Occurrences: 3

Context: ..._metrics = trainer.evaluate(eval_dataset=eval_ds, metric_key_prefix=f"eval_{eval_ds_name}")                 metrics.u...

[View in documentation](run_summarization.py_docs.md)

### `model_args`

Occurrences: 33

Context: ...   # let's parse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_fil...

[View in documentation](run_summarization.py_docs.md)

### `model_inputs`

Occurrences: 3

Context: ...inputs = [prefix + inp for inp in inputs]         model_inputs = tokenizer(inputs, max_length=data_args.max_sour...

[View in documentation](run_summarization.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...Pretrained config name or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field...

[View in documentation](run_summarization.py_docs.md)

### `model_name_or_path`

Occurrences: 7

Context: ...izer we are going to fine-tune from.     """      model_name_or_path: str = field(         metadata={"help": "Path to ...

[View in documentation](run_summarization.py_docs.md)

### `model_revision`

Occurrences: 4

Context: ...d by the tokenizers library) or not."},     )     model_revision: str = field(         default="main",         met...

[View in documentation](run_summarization.py_docs.md)

### `multi_news`

Occurrences: 1

Context: ...  "wiki_summary": ("article", "highlights"),     "multi_news": ("document", "summary"), }   def main():     # ...

[View in documentation](run_summarization.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}, "         + f"distributed...

[View in documentation](run_summarization.py_docs.md)

### `news_body`

Occurrences: 1

Context: ...   "thaisum": ("body", "summary"),     "xglue": ("news_body", "news_title"),     "xsum": ("document", "summar...

[View in documentation](run_summarization.py_docs.md)

### `news_title`

Occurrences: 1

Context: ... ("body", "summary"),     "xglue": ("news_body", "news_title"),     "xsum": ("document", "summary"),     "wiki...

[View in documentation](run_summarization.py_docs.md)

### `nltk`

Occurrences: 7

Context: ...2", #     "protobuf", #     "rouge-score", #     "nltk", #     "py7zr", #     "torch >= 1.3", #     "eva...

[View in documentation](run_summarization.py_docs.md)

### `num_beams`

Occurrences: 3

Context: ...value if set."             )         },     )     num_beams: Optional[int] = field(         default=1,       ...

[View in documentation](run_summarization.py_docs.md)

### `num_proc`

Occurrences: 3

Context: ...on,                 batched=True,                 num_proc=data_args.preprocessing_num_workers,             ...

[View in documentation](run_summarization.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... missing dependency error message early on import numpy as np from datasets import load_dataset from file...

[View in documentation](run_summarization.py_docs.md)

### `orange_sum`

Occurrences: 1

Context: ... "cnn_dailymail": ("article", "highlights"),     "orange_sum": ("text", "summary"),     "pn_summary": ("articl...

[View in documentation](run_summarization.py_docs.md)

### `output_dir`

Occurrences: 1

Context: ...tput_prediction_file = os.path.join(training_args.output_dir, "generated_predictions.txt")                 wit...

[View in documentation](run_summarization.py_docs.md)

### `output_prediction_file`

Occurrences: 2

Context: ....strip() for pred in predictions]                 output_prediction_file = os.path.join(training_args.output_dir, "generat...

[View in documentation](run_summarization.py_docs.md)

### `overwrite_cache`

Occurrences: 4

Context: ... (a jsonlines or csv file)."         },     )     overwrite_cache: bool = field(         default=False, metadata={"...

[View in documentation](run_summarization.py_docs.md)

### `pad_to_max_length`

Occurrences: 2

Context: ... ``predict``."             )         },     )     pad_to_max_length: bool = field(         default=False,         met...

[View in documentation](run_summarization.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 1

Context: ...   label_pad_token_id=label_pad_token_id,         pad_to_multiple_of=8 if training_args.fp16 else None,     )      # M...

[View in documentation](run_summarization.py_docs.md)

### `pad_token_id`

Occurrences: 7

Context: ...  # If we are padding here, replace all tokenizer.pad_token_id in the labels by -100 when we want to ignore     ...

[View in documentation](run_summarization.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ...         + f"distributed training: {training_args.parallel_mode.value == 'distributed'}, 16-bits training: {train...

[View in documentation](run_summarization.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_args_into_dataclasses()      # Setup logging     logging.basicConfig(  ...

[View in documentation](run_summarization.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:...

[View in documentation](run_summarization.py_docs.md)

### `pn_summary`

Occurrences: 1

Context: ...ts"),     "orange_sum": ("text", "summary"),     "pn_summary": ("article", "summary"),     "psc": ("extract_te...

[View in documentation](run_summarization.py_docs.md)

### `postprocess_text`

Occurrences: 2

Context: ..."rouge", cache_dir=model_args.cache_dir)      def postprocess_text(preds, labels):         preds = [pred.strip() for...

[View in documentation](run_summarization.py_docs.md)

### `predict_dataset`

Occurrences: 9

Context: ..._length = data_args.val_max_target_length         predict_dataset = raw_datasets["test"]         if data_args.max_p...

[View in documentation](run_summarization.py_docs.md)

### `predict_results`

Occurrences: 3

Context: ...:         logger.info("*** Predict ***")          predict_results = trainer.predict(predict_dataset, metric_key_pre...

[View in documentation](run_summarization.py_docs.md)

### `predict_samples`

Occurrences: 1

Context: ...e len(predict_dataset)         )         metrics["predict_samples"] = min(max_predict_samples, len(predict_dataset)...

[View in documentation](run_summarization.py_docs.md)

### `predict_with_generate`

Occurrences: 2

Context: ... compute_metrics=compute_metrics if training_args.predict_with_generate else None,     )      # Training     if training_...

[View in documentation](run_summarization.py_docs.md)

### `prediction_lens`

Occurrences: 2

Context: ...d(v * 100, 4) for k, v in result.items()}         prediction_lens = [np.count_nonzero(pred != tokenizer.pad_token_i...

[View in documentation](run_summarization.py_docs.md)

### `prepare_decoder_input_ids_from_labels`

Occurrences: 2

Context: ...abel_smoothing_factor > 0 and not hasattr(model, "prepare_decoder_input_ids_from_labels"):         logger.warning(             "label_smo...

[View in documentation](run_summarization.py_docs.md)

### `preprocess_function`

Occurrences: 4

Context: ... and will take up more memory"         )      def preprocess_function(examples):         # remove pairs where at least ...

[View in documentation](run_summarization.py_docs.md)

### `preprocessing_num_workers`

Occurrences: 4

Context: ...e cached training and evaluation sets"}     )     preprocessing_num_workers: Optional[int] = field(         default=None,    ...

[View in documentation](run_summarization.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...taset if training_args.do_eval else None,         processing_class=tokenizer,         data_collator=data_collator,  ...

[View in documentation](run_summarization.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...language"] = data_args.lang      if training_args.push_to_hub:         trainer.push_to_hub(**kwargs)     else: ...

[View in documentation](run_summarization.py_docs.md)

### `raw_datasets`

Occurrences: 11

Context: ...ading and loading a dataset from the hub.         raw_datasets = load_dataset(             data_args.dataset_nam...

[View in documentation](run_summarization.py_docs.md)

### `remove_columns`

Occurrences: 3

Context: ...a_args.preprocessing_num_workers,                 remove_columns=column_names,                 load_from_cache_fil...

[View in documentation](run_summarization.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...line_mode from transformers.utils.versions import require_version   # Will error if the minimal version of Transfor...

[View in documentation](run_summarization.py_docs.md)

### `resize_position_embeddings`

Occurrences: 6

Context: ...ocal machine."             )         },     )     resize_position_embeddings: Optional[bool] = field(         default=None,   ...

[View in documentation](run_summarization.py_docs.md)

### `resize_token_embeddings`

Occurrences: 1

Context: ...if len(tokenizer) > embedding_size:         model.resize_token_embeddings(len(tokenizer))      if model.config.decoder_star...

[View in documentation](run_summarization.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 3

Context: ...       checkpoint = None         if training_args.resume_from_checkpoint is not None:             checkpoint = training_ar...

[View in documentation](run_summarization.py_docs.md)

### `review_body`

Occurrences: 1

Context: ...on_name_mapping = {     "amazon_reviews_multi": ("review_body", "review_title"),     "big_patent": ("descriptio...

[View in documentation](run_summarization.py_docs.md)

### `review_title`

Occurrences: 1

Context: ... = {     "amazon_reviews_multi": ("review_body", "review_title"),     "big_patent": ("description", "abstract"),...

[View in documentation](run_summarization.py_docs.md)

### `save_metrics`

Occurrences: 3

Context: ...ner.log_metrics("train", metrics)         trainer.save_metrics("train", metrics)         trainer.save_state()   ...

[View in documentation](run_summarization.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...esume_from_checkpoint=checkpoint)         trainer.save_model()  # Saves the tokenizer too for easy upload     ...

[View in documentation](run_summarization.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...er.save_metrics("train", metrics)         trainer.save_state()      # Evaluation     results = {}     if train...

[View in documentation](run_summarization.py_docs.md)

### `scratch`

Occurrences: 1

Context: ...id index errors. If you are creating a model from scratch     # on a small vocab and want a smaller embeddi...

[View in documentation](run_summarization.py_docs.md)

### `sent_tokenize`

Occurrences: 2

Context: ...ter each sentence         preds = ["\n".join(nltk.sent_tokenize(pred)) for pred in preds]         labels = ["\n"....

[View in documentation](run_summarization.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...Seq2SeqTrainer,     Seq2SeqTrainingArguments,     set_seed, ) from transformers.utils import check_min_versi...

[View in documentation](run_summarization.py_docs.md)

### `set_verbosity`

Occurrences: 2

Context: ...er.setLevel(log_level)     datasets.utils.logging.set_verbosity(log_level)     transformers.utils.logging.set_ver...

[View in documentation](run_summarization.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... that default.         transformers.utils.logging.set_verbosity_info()      log_level = training_args.get_process_log_...

[View in documentation](run_summarization.py_docs.md)

### `should_log`

Occurrences: 1

Context: ...Handler(sys.stdout)],     )      if training_args.should_log:         # The default of training_args.log_level...

[View in documentation](run_summarization.py_docs.md)

### `skip_special_tokens`

Occurrences: 3

Context: ...    decoded_preds = tokenizer.batch_decode(preds, skip_special_tokens=True)         labels = np.where(labels != -100, l...

[View in documentation](run_summarization.py_docs.md)

### `source_prefix`

Occurrences: 5

Context: ...he loss computation or not."         },     )     source_prefix: Optional[str] = field(         default=None, met...

[View in documentation](run_summarization.py_docs.md)

### `src_lang`

Occurrences: 1

Context: ...res --lang argument"         )          tokenizer.src_lang = data_args.lang         tokenizer.tgt_lang = dat...

[View in documentation](run_summarization.py_docs.md)

### `summarization_name_mapping`

Occurrences: 2

Context: ....val_max_target_length = self.max_target_length   summarization_name_mapping = {     "amazon_reviews_multi": ("review_body", "...

[View in documentation](run_summarization.py_docs.md)

### `summary_column`

Occurrences: 11

Context: ... the full texts (for summarization)."},     )     summary_column: Optional[str] = field(         default=None,    ...

[View in documentation](run_summarization.py_docs.md)

### `summary_text`

Occurrences: 1

Context: ...rticle", "summary"),     "psc": ("extract_text", "summary_text"),     "samsum": ("dialogue", "summary"),     "th...

[View in documentation](run_summarization.py_docs.md)

### `test_file`

Occurrences: 8

Context: ...or csv file)."             )         },     )     test_file: Optional[str] = field(         default=None,    ...

[View in documentation](run_summarization.py_docs.md)

### `text_column`

Occurrences: 12

Context: ...et to use (via the datasets library)."}     )     text_column: Optional[str] = field(         default=None,    ...

[View in documentation](run_summarization.py_docs.md)

### `text_target`

Occurrences: 2

Context: ...ation=True)          # Tokenize targets with the `text_target` keyword argument         labels = tokenizer(text...

[View in documentation](run_summarization.py_docs.md)

### `tgt_lang`

Occurrences: 1

Context: ...nizer.src_lang = data_args.lang         tokenizer.tgt_lang = data_args.lang          # For multilingual tran...

[View in documentation](run_summarization.py_docs.md)

### `tokenizer_name`

Occurrences: 3

Context: ...or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field(         default=None, met...

[View in documentation](run_summarization.py_docs.md)

### `train_dataset`

Occurrences: 10

Context: ...el_inputs      if training_args.do_train:         train_dataset = raw_datasets["train"]         if data_args.max_...

[View in documentation](run_summarization.py_docs.md)

### `train_file`

Occurrences: 8

Context: ...g the summaries (for summarization)."},     )     train_file: Optional[str] = field(         default=None, met...

[View in documentation](run_summarization.py_docs.md)

### `train_result`

Occurrences: 2

Context: ...nt = training_args.resume_from_checkpoint         train_result = trainer.train(resume_from_checkpoint=checkpoint...

[View in documentation](run_summarization.py_docs.md)

### `train_samples`

Occurrences: 1

Context: ...lse len(train_dataset)         )         metrics["train_samples"] = min(max_train_samples, len(train_dataset))   ...

[View in documentation](run_summarization.py_docs.md)

### `training_args`

Occurrences: 41

Context: ... # See all possible arguments in src/transformers/training_args.py     # or by passing the --help flag to this sc...

[View in documentation](run_summarization.py_docs.md)

### `transformers`

Occurrences: 11

Context: ... License.  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_summarization.py_docs.md)

### `transformers.utils`

Occurrences: 6

Context: ...   Seq2SeqTrainingArguments,     set_seed, ) from transformers.utils import check_min_version, is_offline_mode from tr...

[View in documentation](run_summarization.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ...ls import check_min_version, is_offline_mode from transformers.utils.versions import require_version   # Will error if the mini...

[View in documentation](run_summarization.py_docs.md)

### `trust_remote_code`

Occurrences: 9

Context: ...uggingface`)."             )         },     )     trust_remote_code: bool = field(         default=False,         met...

[View in documentation](run_summarization.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sys from dataclasses import dataclass, field from typing import Optional  import datasets import evaluate ...

[View in documentation](run_summarization.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...,         cache_dir=model_args.cache_dir,         use_fast=model_args.use_fast_tokenizer,         revision=m...

[View in documentation](run_summarization.py_docs.md)

### `use_fast_tokenizer`

Occurrences: 2

Context: ...odels downloaded from huggingface.co"},     )     use_fast_tokenizer: bool = field(         default=True,         meta...

[View in documentation](run_summarization.py_docs.md)

### `use_stemmer`

Occurrences: 1

Context: ...ictions=decoded_preds, references=decoded_labels, use_stemmer=True)         result = {k: round(v * 100, 4) for ...

[View in documentation](run_summarization.py_docs.md)

### `val_max_target_length`

Occurrences: 6

Context: ...ll be padded."             )         },     )     val_max_target_length: Optional[int] = field(         default=None,    ...

[View in documentation](run_summarization.py_docs.md)

### `validation_file`

Occurrences: 8

Context: ... data file (a jsonlines or csv file)."}     )     validation_file: Optional[str] = field(         default=None,    ...

[View in documentation](run_summarization.py_docs.md)

### `wiki_summary`

Occurrences: 1

Context: ...itle"),     "xsum": ("document", "summary"),     "wiki_summary": ("article", "highlights"),     "multi_news": ("...

[View in documentation](run_summarization.py_docs.md)

### `xla_spawn`

Occurrences: 1

Context: ...    return results   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   if __name__ == "__main__":   ...

[View in documentation](run_summarization.py_docs.md)

