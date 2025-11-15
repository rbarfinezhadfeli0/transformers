# Keywords: run_speech_recognition_seq2seq.py

**File**: `examples/pytorch/speech-recognition/run_speech_recognition_seq2seq.py`
**Keywords extracted**: 151

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...mport transformers from transformers import (     AutoConfig,     AutoFeatureExtractor,     AutoModelForSpeech...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...rs from transformers import (     AutoConfig,     AutoFeatureExtractor,     AutoModelForSpeechSeq2Seq,     AutoProcessor...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `AutoProcessor`

Occurrences: 2

Context: ...tureExtractor,     AutoModelForSpeechSeq2Seq,     AutoProcessor,     AutoTokenizer,     HfArgumentParser,     Seq...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...AutoModelForSpeechSeq2Seq,     AutoProcessor,     AutoTokenizer,     HfArgumentParser,     Seq2SeqTrainer,     Se...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `DataTrainingArguments`

Occurrences: 2

Context: ...sper models."         },     )   @dataclass class DataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `DatasetDict`

Occurrences: 2

Context: ...import evaluate import torch from datasets import DatasetDict, load_dataset  import transformers from transform...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `HfArgumentParser`

Occurrences: 2

Context: ...eq2Seq,     AutoProcessor,     AutoTokenizer,     HfArgumentParser,     Seq2SeqTrainer,     Seq2SeqTrainingArguments...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `LongTensor`

Occurrences: 1

Context: ...mask:             batch["attention_mask"] = torch.LongTensor([feature["attention_mask"] for feature in feature...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `ModelArguments`

Occurrences: 2

Context: ... = logging.getLogger(__name__)   @dataclass class ModelArguments:     """     Arguments pertaining to which model/...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `SpecAugment`

Occurrences: 3

Context: ...metadata={             "help": "Whether to apply *SpecAugment* data augmentation to the input features. This is...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )     log_level = training_args...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...w_datasets.values())).column_names:         raise ValueError(             f"--audio_column_name '{data_args.au...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `WhisperProcessor`

Occurrences: 1

Context: ...e inputs received.     Args:         processor ([`WhisperProcessor`])             The processor used for processing ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...id: int     forward_attention_mask: bool      def __call__(self, features: list[dict[str, Union[list[int], t...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `apply_spec_augment`

Occurrences: 4

Context: ...ipt directly."             )         },     )     apply_spec_augment: bool = field(         default=False,         met...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `attention_mask`

Occurrences: 7

Context: ...ntion_mask (`bool`)             Whether to return attention_mask.     """      processor: Any     decoder_start_to...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `audio_column_name`

Occurrences: 10

Context: ...value if set."             )         },     )     audio_column_name: str = field(         default="audio",         me...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...enizer.pad_token_id          pred_str = tokenizer.batch_decode(pred_ids, skip_special_tokens=True)         # we ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `cache_dir`

Occurrences: 15

Context: ...r path if not the same as model_name"},     )     cache_dir: Optional[str] = field(         default=None,    ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `cache_files`

Occurrences: 1

Context: ...ta_args.preprocessing_only:         cache = {k: v.cache_files for k, v in vectorized_datasets.items()}         ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...ampling_rate:         raw_datasets = raw_datasets.cast_column(             data_args.audio_column_name,        ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...rt is_main_process from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `class`

Occurrences: 3

Context: ...logger = logging.getLogger(__name__)   @dataclass class ModelArguments:     """     Arguments pertaining ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `column_names`

Occurrences: 5

Context: ...umn_name not in next(iter(raw_datasets.values())).column_names:         raise ValueError(             f"--audio_...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `compute_metrics`

Occurrences: 3

Context: ...d("wer", cache_dir=model_args.cache_dir)      def compute_metrics(pred):         pred_ids = pred.predictions       ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `config_name`

Occurrences: 3

Context: ...identifier from huggingface.co/models"}     )     config_name: Optional[str] = field(         default=None,    ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `create_model_card`

Occurrences: 1

Context: ...r.push_to_hub(**kwargs)     else:         trainer.create_model_card(**kwargs)      return results   if __name__ == "_...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `data_args`

Occurrences: 44

Context: ...arse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_file(json_file...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `data_collator`

Occurrences: 3

Context: ...s.output_dir)      # 10. Define data collator     data_collator = DataCollatorSpeechSeq2SeqWithPadding(         p...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...ging import os import sys from dataclasses import dataclass, field from typing import Any, Optional, Union  i...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...mments.  import logging import os import sys from dataclasses import dataclass, field from typing import Any, O...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `dataset_args`

Occurrences: 1

Context: ...aset_config_name is not None:             kwargs["dataset_args"] = data_args.dataset_config_name             kwa...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `dataset_config_name`

Occurrences: 6

Context: ...set` method of the Datasets library)."}     )     dataset_config_name: str = field(         default=None,         metad...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `dataset_name`

Occurrences: 9

Context: ...put our model for training and eval.     """      dataset_name: str = field(         metadata={"help": "Path or ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `dataset_sampling_rate`

Occurrences: 2

Context: ...    # 6. Resample speech dataset if necessary     dataset_sampling_rate = next(iter(raw_datasets.values())).features[data...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `dataset_tags`

Occurrences: 1

Context: ...ta_args.dataset_name is not None:         kwargs["dataset_tags"] = data_args.dataset_name         if data_args.d...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `datasets`

Occurrences: 12

Context: .../github.com/huggingface/transformers.git", #     "datasets[audio] >= 1.18.0", #     "torch >= 1.5", #     "t...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `decoder_start_token_id`

Occurrences: 7

Context: ...e processor used for processing the data.         decoder_start_token_id (`int`)             The begin-of-sentence of the ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `do_eval`

Occurrences: 3

Context: ...rust_remote_code,         )      if training_args.do_eval:         raw_datasets["eval"] = load_dataset(    ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `do_lower_case`

Occurrences: 4

Context: ...brary). Defaults to 'train'"         },     )     do_lower_case: bool = field(         default=True,         meta...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `do_train`

Occurrences: 3

Context: ...aw_datasets = DatasetDict()      if training_args.do_train:         raw_datasets["train"] = load_dataset(   ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `enable_default_handler`

Occurrences: 1

Context: ...rbosity(log_level)     transformers.utils.logging.enable_default_handler()     transformers.utils.logging.enable_explicit_...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `enable_explicit_format`

Occurrences: 1

Context: ..._default_handler()     transformers.utils.logging.enable_explicit_format()      logger.setLevel(logging.INFO if is_main_pr...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `eval_dataset`

Occurrences: 1

Context: ...in"] if training_args.do_train else None,         eval_dataset=vectorized_datasets["eval"] if training_args.do_e...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `eval_samples`

Occurrences: 1

Context: ...ized_datasets["eval"])         )         metrics["eval_samples"] = min(max_eval_samples, len(vectorized_datasets...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `eval_split_name`

Occurrences: 2

Context: ...brary). Defaults to 'train'"         },     )     eval_split_name: str = field(         default="test",         met...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `evaluate`

Occurrences: 4

Context: ...rchaudio", #     "librosa", #     "jiwer", #     "evaluate", # ] # ///  """ Fine-tuning the library models f...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `feature_extractor`

Occurrences: 10

Context: ...ture in features]          batch = self.processor.feature_extractor.pad(input_features, return_tensors="pt")         ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `feature_extractor_name`

Occurrences: 3

Context: ...r path if not the same as model_name"},     )     feature_extractor_name: Optional[str] = field(         default=None,    ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `finetuned_from`

Occurrences: 1

Context: ... 14. Write Training Stats     kwargs = {         "finetuned_from": model_args.model_name_or_path,         "tasks":...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `forced_decoder_ids`

Occurrences: 7

Context: ...entire encoder of the seq2seq model."},     )     forced_decoder_ids: list[list[int]] = field(         default=None,  ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `forward_attention_mask`

Occurrences: 8

Context: ...    The begin-of-sentence of the decoder.         forward_attention_mask (`bool`)             Whether to return attention_...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `freeze_encoder`

Occurrences: 3

Context: ...feature encoder layers of the model."},     )     freeze_encoder: bool = field(         default=False,         met...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 3

Context: ...ocal machine."             )         },     )     freeze_feature_encoder: bool = field(         default=True,         meta...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...ctor     #     # Distributed training:     # The .from_pretrained methods guarantee that only one local process can...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `generation_config`

Occurrences: 7

Context: ...dient_checkpointing = False      if hasattr(model.generation_config, "is_multilingual") and model.generation_config.i...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `generation_max_length`

Occurrences: 1

Context: ...efix="eval",             max_length=training_args.generation_max_length,             num_beams=training_args.generation_n...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `generation_num_beams`

Occurrences: 1

Context: ...n_max_length,             num_beams=training_args.generation_num_beams,         )         max_eval_samples = (          ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...sys.stdout)],     )     log_level = training_args.get_process_log_level()     logger.setLevel(log_level)     datasets.uti...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `gradient_checkpointing`

Occurrences: 1

Context: ...odel.freeze_encoder()         model.model.encoder.gradient_checkpointing = False      if hasattr(model.generation_config, ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `huggingface.co`

Occurrences: 2

Context: ...Path to pretrained model or model identifier from huggingface.co/models"}     )     config_name: Optional[str] = f...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `input_columns`

Occurrences: 1

Context: ...ngth_range,         num_proc=num_workers,         input_columns=["input_length"],     )      # for large datasets...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `input_features`

Occurrences: 2

Context: ...ame = self.processor.model_input_names[0]         input_features = [{model_input_name: feature[model_input_name]} ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ... feature in features]         label_features = [{"input_ids": feature["labels"]} for feature in features]    ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `input_length`

Occurrences: 2

Context: ... = inputs.get(model_input_name)[0]         batch["input_length"] = len(sample["array"])         if forward_atten...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `input_str`

Occurrences: 2

Context: ...tion_mask")[0]          # process targets         input_str = batch[text_column_name].lower() if do_lower_cas...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `is_audio_in_length_range`

Occurrences: 2

Context: ...gth or longer than     # max_input_length     def is_audio_in_length_range(length):         return length > min_input_length...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `is_main_process`

Occurrences: 4

Context: ...et_seed, ) from transformers.trainer_utils import is_main_process from transformers.utils import check_min_version ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `is_multilingual`

Occurrences: 2

Context: ...= False      if hasattr(model.generation_config, "is_multilingual") and model.generation_config.is_multilingual:   ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `json_file`

Occurrences: 1

Context: ...data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:         m...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `label_features`

Occurrences: 2

Context: ...del_input_name]} for feature in features]         label_features = [{"input_ids": feature["labels"]} for feature i...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `label_ids`

Occurrences: 3

Context: ...        pred_ids = pred.predictions          pred.label_ids[pred.label_ids == -100] = tokenizer.pad_token_id ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `label_str`

Occurrences: 2

Context: ...o group tokens when computing the metrics         label_str = tokenizer.batch_decode(pred.label_ids, skip_spe...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `labels_batch`

Occurrences: 3

Context: ...tention_mask"] for feature in features])          labels_batch = self.processor.tokenizer.pad(label_features, re...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `load_dataset`

Occurrences: 5

Context: ...te import torch from datasets import DatasetDict, load_dataset  import transformers from transformers import (  ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `local_process_index`

Occurrences: 4

Context: ...vel(logging.INFO if is_main_process(training_args.local_process_index) else logging.WARN)      # Log on each process th...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `log_level`

Occurrences: 4

Context: ...rs=[logging.StreamHandler(sys.stdout)],     )     log_level = training_args.get_process_log_level()     logge...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `log_metrics`

Occurrences: 2

Context: ...en(vectorized_datasets["train"]))         trainer.log_metrics("train", metrics)         trainer.save_metrics("t...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `logging`

Occurrences: 12

Context: .... Pointers for this are left as comments.  import logging import os import sys from dataclasses import data...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `main_process_first`

Occurrences: 2

Context: ..._ids         return batch      with training_args.main_process_first(desc="dataset map pre-processing"):         vecto...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `mask_time_prob`

Occurrences: 1

Context: ...pec_augment", False)         and getattr(config, "mask_time_prob", 0) > 0     )      if data_args.max_train_sample...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...rectly         labels = labels_batch["input_ids"].masked_fill(labels_batch.attention_mask.ne(1), -100)         ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `max_duration_in_seconds`

Occurrences: 4

Context: ...ng the text data. Defaults to 'text'"},     )     max_duration_in_seconds: float = field(         default=20.0,         met...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `max_eval_samples`

Occurrences: 7

Context: ...value if set."             )         },     )     max_eval_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `max_input_length`

Occurrences: 3

Context: ...dio files as arrays and tokenize the targets.     max_input_length = data_args.max_duration_in_seconds * feature_ext...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...            metric_key_prefix="eval",             max_length=training_args.generation_max_length,             ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `max_train_samples`

Occurrences: 7

Context: ...cesses to use for the preprocessing."},     )     max_train_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `metric_key_prefix`

Occurrences: 1

Context: ...)         metrics = trainer.evaluate(             metric_key_prefix="eval",             max_length=training_args.gene...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `min_duration_in_seconds`

Occurrences: 3

Context: ...n_in_seconds`"             )         },     )     min_duration_in_seconds: float = field(         default=0.0,         meta...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `min_input_length`

Occurrences: 3

Context: ..._in_seconds * feature_extractor.sampling_rate     min_input_length = data_args.min_duration_in_seconds * feature_ext...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `model_args`

Occurrences: 44

Context: ...   # let's parse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_fil...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `model_input_name`

Occurrences: 6

Context: ... need         # different padding methods         model_input_name = self.processor.model_input_names[0]         inp...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `model_input_names`

Occurrences: 2

Context: ...methods         model_input_name = self.processor.model_input_names[0]         input_features = [{model_input_name: f...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `model_name`

Occurrences: 3

Context: ...Pretrained config name or path if not the same as model_name"},     )     tokenizer_name: Optional[str] = fiel...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `model_name_or_path`

Occurrences: 6

Context: ...izer we are going to fine-tune from.     """      model_name_or_path: str = field(         metadata={"help": "Path to ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `model_revision`

Occurrences: 5

Context: ...d by the tokenizers library) or not."},     )     model_revision: str = field(         default="main",         met...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...ugment for whisper models     if getattr(config, "model_type", None) == "whisper":         config.update({"app...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}, "         f"distributed t...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `num_beams`

Occurrences: 1

Context: ...=training_args.generation_max_length,             num_beams=training_args.generation_num_beams,         )    ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `num_proc`

Occurrences: 2

Context: ...raw_datasets.values())).column_names,             num_proc=data_args.preprocessing_num_workers,             ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `num_workers`

Occurrences: 2

Context: ...dio_column_name = data_args.audio_column_name     num_workers = data_args.preprocessing_num_workers     text_co...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `output_dir`

Occurrences: 4

Context: ...  feature_extractor.save_pretrained(training_args.output_dir)             tokenizer.save_pretrained(training_a...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `overwrite_cache`

Occurrences: 1

Context: ...d of the Datasets library)."         },     )     overwrite_cache: bool = field(         default=False,         met...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `pad_token_id`

Occurrences: 1

Context: ...red.label_ids[pred.label_ids == -100] = tokenizer.pad_token_id          pred_str = tokenizer.batch_decode(pred_i...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ... "         f"distributed training: {training_args.parallel_mode.value == 'distributed'}, 16-bits training: {train...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_args_into_dataclasses()      # 2. Setup logging     logging.basicConfig...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `pred_ids`

Occurrences: 2

Context: ...ache_dir)      def compute_metrics(pred):         pred_ids = pred.predictions          pred.label_ids[pred.l...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `pred_str`

Occurrences: 2

Context: ...el_ids == -100] = tokenizer.pad_token_id          pred_str = tokenizer.batch_decode(pred_ids, skip_special_t...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `predict_with_generate`

Occurrences: 1

Context: ...compute_metrics=(compute_metrics if training_args.predict_with_generate else None),     )      # 12. Training     if trai...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `prepare_dataset`

Occurrences: 2

Context: ...elect(range(data_args.max_eval_samples))      def prepare_dataset(batch):         # process audio         sample = ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `preprocessing_num_workers`

Occurrences: 3

Context: ... cached training and evaluation sets"},     )     preprocessing_num_workers: Optional[int] = field(         default=None,    ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `preprocessing_only`

Occurrences: 5

Context: ...an `min_duration_in_seconds` seconds"},     )     preprocessing_only: bool = field(         default=False,         met...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...val"] if training_args.do_eval else None,         processing_class=feature_extractor,         data_collator=data_col...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ..."] = data_args.dataset_name      if training_args.push_to_hub:         trainer.push_to_hub(**kwargs)     else: ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `raw_datasets`

Occurrences: 16

Context: ...ed(training_args.seed)      # 4. Load dataset     raw_datasets = DatasetDict()      if training_args.do_train:  ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `remove_columns`

Occurrences: 1

Context: ...ets.map(             prepare_dataset,             remove_columns=next(iter(raw_datasets.values())).column_names,  ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   # Will error if the minimal version of Transfor...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 3

Context: ...       checkpoint = None         if training_args.resume_from_checkpoint is not None:             checkpoint = training_ar...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...ampling_rate=sample["sampling_rate"],             return_attention_mask=forward_attention_mask,         )         # proce...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ...f.processor.feature_extractor.pad(input_features, return_tensors="pt")          if self.forward_attention_mask:   ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `sampling_rate`

Occurrences: 8

Context: ....values())).features[data_args.audio_column_name].sampling_rate     if dataset_sampling_rate != feature_extractor...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `save_metrics`

Occurrences: 2

Context: ...ner.log_metrics("train", metrics)         trainer.save_metrics("train", metrics)         trainer.save_state()   ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...esume_from_checkpoint=checkpoint)         trainer.save_model()  # Saves the feature extractor too for easy upl...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...okenizer and config             feature_extractor.save_pretrained(training_args.output_dir)             tokenizer.s...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...er.save_metrics("train", metrics)         trainer.save_state()      # 13. Evaluation     results = {}     if t...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `set_prefix_tokens`

Occurrences: 1

Context: ...k ids in a multilingual setting         tokenizer.set_prefix_tokens(language=data_args.language, task=data_args.task)...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...Seq2SeqTrainer,     Seq2SeqTrainingArguments,     set_seed, ) from transformers.trainer_utils import is_main...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `set_verbosity`

Occurrences: 2

Context: ...er.setLevel(log_level)     datasets.utils.logging.set_verbosity(log_level)     transformers.utils.logging.set_ver...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...rocess_index):         transformers.utils.logging.set_verbosity_info()     logger.info("Training/evaluation parameters...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...      pred_str = tokenizer.batch_decode(pred_ids, skip_special_tokens=True)         # we do not want to group tokens wh...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `suppress_tokens`

Occurrences: 8

Context: ...guage` and `task` arguments instead."},     )     suppress_tokens: list[int] = field(         default=None,        ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `text_column_name`

Occurrences: 9

Context: ... the audio data. Defaults to 'audio'"},     )     text_column_name: str = field(         default="text",         met...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `tokenizer_name`

Occurrences: 3

Context: ...r path if not the same as model_name"},     )     tokenizer_name: Optional[str] = field(         default=None,    ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `torch`

Occurrences: 5

Context: ...s.git", #     "datasets[audio] >= 1.18.0", #     "torch >= 1.5", #     "torchaudio", #     "librosa", #  ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `train_dataset`

Occurrences: 1

Context: ... model=model,         args=training_args,         train_dataset=vectorized_datasets["train"] if training_args.do_...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `train_result`

Occurrences: 2

Context: ...nt = training_args.resume_from_checkpoint         train_result = trainer.train(resume_from_checkpoint=checkpoint...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `train_samples`

Occurrences: 1

Context: ...zed_datasets["train"])         )         metrics["train_samples"] = min(max_train_samples, len(vectorized_dataset...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `train_split_name`

Occurrences: 2

Context: ...uted training"             )         },     )     train_split_name: str = field(         default="train",         me...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ...iningArguments,     set_seed, ) from transformers.trainer_utils import is_main_process from transformers.utils im...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `training_args`

Occurrences: 34

Context: ... # See all possible arguments in src/transformers/training_args.py     # or by passing the --help flag to this sc...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `transformers`

Occurrences: 12

Context: ... License.  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `transformers.trainer_utils`

Occurrences: 1

Context: ...   Seq2SeqTrainingArguments,     set_seed, ) from transformers.trainer_utils import is_main_process from transformers.utils im...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `transformers.utils`

Occurrences: 6

Context: ...formers.trainer_utils import is_main_process from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   # Will error if the mini...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `trust_remote_code`

Occurrences: 13

Context: ...uggingface`)."             )         },     )     trust_remote_code: bool = field(         default=False,         met...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sys from dataclasses import dataclass, field from typing import Any, Optional, Union  import datasets impo...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `use_fast`

Occurrences: 1

Context: ...,         cache_dir=model_args.cache_dir,         use_fast=model_args.use_fast_tokenizer,         revision=m...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `use_fast_tokenizer`

Occurrences: 2

Context: ...odels downloaded from huggingface.co"},     )     use_fast_tokenizer: bool = field(         default=True,         meta...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

### `vectorized_datasets`

Occurrences: 10

Context: ...first(desc="dataset map pre-processing"):         vectorized_datasets = raw_datasets.map(             prepare_dataset, ...

[View in documentation](run_speech_recognition_seq2seq.py_docs.md)

