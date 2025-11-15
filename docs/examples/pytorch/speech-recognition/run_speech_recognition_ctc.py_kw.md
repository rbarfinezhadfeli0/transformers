# Keywords: run_speech_recognition_ctc.py

**File**: `examples/pytorch/speech-recognition/run_speech_recognition_ctc.py`
**Keywords extracted**: 178

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...mport transformers from transformers import (     AutoConfig,     AutoFeatureExtractor,     AutoModelForCTC,  ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...rs from transformers import (     AutoConfig,     AutoFeatureExtractor,     AutoModelForCTC,     AutoProcessor,     Auto...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `AutoProcessor`

Occurrences: 4

Context: ...   AutoFeatureExtractor,     AutoModelForCTC,     AutoProcessor,     AutoTokenizer,     HfArgumentParser,     Tra...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...ctor,     AutoModelForCTC,     AutoProcessor,     AutoTokenizer,     HfArgumentParser,     Trainer,     TrainingA...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `DataTrainingArguments`

Occurrences: 2

Context: ...tput length."         },     )   @dataclass class DataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `DatasetDict`

Occurrences: 3

Context: ...import evaluate import torch from datasets import DatasetDict, load_dataset  import transformers from transform...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...cessor_class': 'Wav2Vec2Processor'`",             FutureWarning,         )         processor = Wav2Vec2Processor....

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `HfArgumentParser`

Occurrences: 3

Context: ...ForCTC,     AutoProcessor,     AutoTokenizer,     HfArgumentParser,     Trainer,     TrainingArguments,     Wav2Vec2...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...ed(training_args.output_dir)     except (OSError, KeyError):         warnings.warn(             "Loading a p...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `LayerDrop`

Occurrences: 1

Context: ...float = field(default=0.0, metadata={"help": "The LayerDrop probability."})     ctc_loss_reduction: Optional[...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `ModelArguments`

Occurrences: 2

Context: ...a: default, metadata=metadata)   @dataclass class ModelArguments:     """     Arguments pertaining to which model/...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `Optional`

Occurrences: 17

Context: ...lasses import dataclass, field from typing import Optional, Union  import datasets import evaluate import to...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `PaddingStrategy`

Occurrences: 1

Context: ... or :class:`~transformers.tokenization_utils_base.PaddingStrategy`, `optional`, defaults to :obj:`True`):          ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )     logger.setLevel(logging.I...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...Tokenizer,     HfArgumentParser,     Trainer,     TrainingArguments,     Wav2Vec2Processor,     set_seed, ) from tran...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...datasets["train"].column_names:             raise ValueError(                 f"--audio_column_name '{data_arg...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...put_name: Optional[str] = "input_values"      def __call__(self, features: list[dict[str, Union[list[int], t...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `activation_dropout`

Occurrences: 3

Context: ...tio for the attention probabilities."},     )     activation_dropout: float = field(         default=0.0,         meta...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `add_adapter`

Occurrences: 3

Context: ... be aligned to the targets."         },     )     add_adapter: Optional[bool] = field(         default=False,  ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `additional_kwargs`

Occurrences: 3

Context: ...ay"].squeeze())          # encode targets         additional_kwargs = {}         if phoneme_language is not None:    ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `all_text`

Occurrences: 4

Context: ...abulary     def extract_all_chars(batch):         all_text = " ".join(batch["target_text"])         vocab = ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `attention_dropout`

Occurrences: 3

Context: ...feature encoder layers of the model."},     )     attention_dropout: float = field(         default=0.0,         meta...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `attention_mask`

Occurrences: 4

Context: ...abels_batch["input_ids"].masked_fill(labels_batch.attention_mask.ne(1), -100)          batch["labels"] = labels   ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `audio_column_name`

Occurrences: 10

Context: ...ibrary). Defaults to 'test'"         },     )     audio_column_name: str = field(         default="audio",         me...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `batch_decode`

Occurrences: 2

Context: ...enizer.pad_token_id          pred_str = tokenizer.batch_decode(pred_ids)         # we do not want to group token...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `batch_size`

Occurrences: 1

Context: ... extract_all_chars,         batched=True,         batch_size=-1,         keep_in_memory=True,         remove_c...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `cache_dir`

Occurrences: 9

Context: ...dentifier from huggingface.co/models"},     )     cache_dir: Optional[str] = field(         default=None,    ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `cache_files`

Occurrences: 1

Context: ...ng finished. Files cached at {vectorized_datasets.cache_files}")         return      # For languages like Chine...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...ampling_rate:         raw_datasets = raw_datasets.cast_column(             data_args.audio_column_name,        ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `chars_to_ignore`

Occurrences: 3

Context: ...value if set."             )         },     )     chars_to_ignore: Optional[list[str]] = list_field(         defaul...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `chars_to_ignore_regex`

Occurrences: 3

Context: ...# that could be easily picked up by the model     chars_to_ignore_regex = (         f"[{''.join(data_args.chars_to_ignore...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...rt is_main_process from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `class`

Occurrences: 6

Context: ...=lambda: default, metadata=metadata)   @dataclass class ModelArguments:     """     Arguments pertaining ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `column_names`

Occurrences: 6

Context: ...ry=True,         remove_columns=datasets["train"].column_names,     )      # take union of all unique characters...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `common_voice`

Occurrences: 1

Context: ....upper()} - {config_name.upper()}",     }     if "common_voice" in data_args.dataset_name:         kwargs["langu...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `compute_metrics`

Occurrences: 3

Context: ... dim=-1)         return pred_ids, labels      def compute_metrics(pred):         pred_ids = pred.predictions[0]    ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `config_name`

Occurrences: 4

Context: ...Write model card and (optionally) push to hub     config_name = data_args.dataset_config_name if data_args.data...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `create_model_card`

Occurrences: 1

Context: ...r.push_to_hub(**kwargs)     else:         trainer.create_model_card(**kwargs)      return results   if __name__ == "_...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `create_vocabulary_from_data`

Occurrences: 2

Context: ...mask"].to(torch.long)          return batch   def create_vocabulary_from_data(     datasets: DatasetDict,     word_delimiter_to...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `ctc_loss_reduction`

Occurrences: 3

Context: ...adata={"help": "The LayerDrop probability."})     ctc_loss_reduction: Optional[str] = field(         default="mean",  ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `ctc_zero_infinity`

Occurrences: 3

Context: ...d. Should be one of 'mean' or 'sum'."},     )     ctc_zero_infinity: Optional[bool] = field(         default=False,  ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `data_args`

Occurrences: 56

Context: ...arse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_file(json_file...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `data_collator`

Occurrences: 3

Context: ..._dir)      # Instantiate custom data collator     data_collator = DataCollatorCTCWithPadding(         processor=p...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...mport sys import warnings from dataclasses import dataclass, field from typing import Optional, Union  import...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...port os import re import sys import warnings from dataclasses import dataclass, field from typing import Option...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `dataset_args`

Occurrences: 1

Context: ...h-recognition", data_args.dataset_name],         "dataset_args": (             f"Config: {config_name}, Training...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `dataset_config_name`

Occurrences: 5

Context: ...set` method of the Datasets library)."}     )     dataset_config_name: str = field(         default=None,         metad...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `dataset_name`

Occurrences: 8

Context: ...pecify them on     the command line.     """      dataset_name: str = field(         metadata={"help": "Path or ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `dataset_sampling_rate`

Occurrences: 2

Context: ...aset decodes audio with correct sampling rate     dataset_sampling_rate = next(iter(raw_datasets.values())).features[data...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `datasets`

Occurrences: 21

Context: .../github.com/huggingface/transformers.git", #     "datasets[audio] >= 1.18.0", #     "torch >= 1.5", #     "t...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `default_factory`

Occurrences: 1

Context: ...ld(default=None, metadata=None):     return field(default_factory=lambda: default, metadata=metadata)   @dataclass ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `do_eval`

Occurrences: 3

Context: ...ta_args.max_train_samples))      if training_args.do_eval:         raw_datasets["eval"] = load_dataset(    ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...ot provided.             * :obj:`False` or :obj:`'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `do_train`

Occurrences: 3

Context: ...aw_datasets = DatasetDict()      if training_args.do_train:         raw_datasets["train"] = load_dataset(   ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `eval_dataset`

Occurrences: 1

Context: ...in"] if training_args.do_train else None,         eval_dataset=vectorized_datasets["eval"] if training_args.do_e...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `eval_metrics`

Occurrences: 4

Context: ...ters to remove from the transcripts."},     )     eval_metrics: list[str] = list_field(         default=["wer"],...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `eval_samples`

Occurrences: 1

Context: ...ized_datasets["eval"])         )         metrics["eval_samples"] = min(max_eval_samples, len(vectorized_datasets...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `eval_split_name`

Occurrences: 3

Context: ...n+validation'"             )         },     )     eval_split_name: str = field(         default="test",         met...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `evaluate`

Occurrences: 4

Context: ...rchaudio", #     "librosa", #     "jiwer", #     "evaluate", # ] # ///  """Fine-tuning a 🤗 Transformers CTC ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...              os.makedirs(tokenizer_name_or_path, exist_ok=True)                 vocab_dict = create_vocabul...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `extract_all_chars`

Occurrences: 2

Context: ...raining and test labels create vocabulary     def extract_all_chars(batch):         all_text = " ".join(batch["target...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `feat_proj_dropout`

Occurrences: 3

Context: ...ns inside the fully connected layer."},     )     feat_proj_dropout: float = field(default=0.0, metadata={"help": "Th...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `feature_extractor`

Occurrences: 10

Context: ... concurrently download model & vocab.      # load feature_extractor and tokenizer     tokenizer = AutoTokenizer.from_...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `feature_extractor_input_name`

Occurrences: 8

Context: ...d_to_multiple_of_labels: Optional[int] = None     feature_extractor_input_name: Optional[str] = "input_values"      def __call__...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `final_dropout`

Occurrences: 3

Context: ...dings, encoder, and pooler."         },     )     final_dropout: float = field(         default=0.0,         meta...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `finetuned_from`

Occurrences: 1

Context: ...ame is not None else "na"     kwargs = {         "finetuned_from": model_args.model_name_or_path,         "tasks":...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 3

Context: ...odels downloaded from huggingface.co"},     )     freeze_feature_encoder: bool = field(         default=True,         meta...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `from_pretrained`

Occurrences: 7

Context: ...kenizer     # load config     config = AutoConfig.from_pretrained(         model_args.model_name_or_path,         c...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `functools`

Occurrences: 2

Context: ...model for automatic speech recognition"""  import functools import json import logging import os import re im...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `gradient_checkpointing`

Occurrences: 2

Context: ...th": model_args.mask_feature_length,             "gradient_checkpointing": training_args.gradient_checkpointing,          ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `group_tokens`

Occurrences: 1

Context: ...abel_str = tokenizer.batch_decode(pred.label_ids, group_tokens=False)          metrics = {k: v.compute(predictio...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `hidden_dropout`

Occurrences: 3

Context: ... dropout ratio for the projected features."})     hidden_dropout: float = field(         default=0.0,         meta...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `huggingface.co`

Occurrences: 3

Context: ...Path to pretrained model or model identifier from huggingface.co/models"}     )     tokenizer_name_or_path: Option...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `input_columns`

Occurrences: 1

Context: ...ge,             num_proc=num_workers,             input_columns=["input_length"],         )      # 7. Next, we ca...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `input_features`

Occurrences: 2

Context: ... need         # different padding methods         input_features = [             {self.feature_extractor_input_nam...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...in features         ]         label_features = [{"input_ids": feature["labels"]} for feature in features]    ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `input_length`

Occurrences: 2

Context: ... take length of raw audio waveform         batch["input_length"] = len(sample["array"].squeeze())          # enc...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `input_values`

Occurrences: 2

Context: ... `optional`):             Maximum length of the ``input_values`` of the returned list and optionally padding len...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `into`

Occurrences: 2

Context: ...ing `HfArgumentParser` we can turn this class     into argparse arguments to be able to specify them on ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `is_audio_in_length_range`

Occurrences: 2

Context: ...esc="preprocess datasets",         )          def is_audio_in_length_range(length):             return length > min_input_le...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `is_main_process`

Occurrences: 4

Context: ...et_seed, ) from transformers.trainer_utils import is_main_process from transformers.utils import check_min_version ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `json`

Occurrences: 6

Context: ...ic speech recognition"""  import functools import json import logging import os import re import sys imp...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `json_file`

Occurrences: 1

Context: ...data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:         m...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `keep_in_memory`

Occurrences: 1

Context: ...     batched=True,         batch_size=-1,         keep_in_memory=True,         remove_columns=datasets["train"].co...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `label_features`

Occurrences: 2

Context: ..._name]} for feature in features         ]         label_features = [{"input_ids": feature["labels"]} for feature i...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `label_ids`

Occurrences: 3

Context: ...      pred_ids = pred.predictions[0]         pred.label_ids[pred.label_ids == -100] = tokenizer.pad_token_id ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `label_str`

Occurrences: 2

Context: ...o group tokens when computing the metrics         label_str = tokenizer.batch_decode(pred.label_ids, group_to...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `labels_batch`

Occurrences: 3

Context: ...          return_tensors="pt",         )          labels_batch = self.processor.pad(             labels=label_fe...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `list_field`

Occurrences: 3

Context: ...", )   logger = logging.getLogger(__name__)   def list_field(default=None, metadata=None):     return field(de...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `load_dataset`

Occurrences: 5

Context: ...te import torch from datasets import DatasetDict, load_dataset  import transformers from transformers import (  ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `local_process_index`

Occurrences: 4

Context: ...vel(logging.INFO if is_main_process(training_args.local_process_index) else logging.WARN)      # Log on each process th...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `log_metrics`

Occurrences: 2

Context: ...n(vectorized_datasets["train"]))          trainer.log_metrics("train", metrics)         trainer.save_metrics("t...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `logging`

Occurrences: 8

Context: ...cognition"""  import functools import json import logging import os import re import sys import warnings fr...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `main_process_first`

Occurrences: 5

Context: ... " "         return batch      with training_args.main_process_first(desc="dataset map special characters removal"):  ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `mask_feature_length`

Occurrences: 4

Context: ...ximately ``mask_feature_prob * sequence_length // mask_feature_length`` feature"                 " bins will be masked ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `mask_feature_prob`

Occurrences: 4

Context: ...or span to mask along the time axis."},     )     mask_feature_prob: float = field(         default=0.0,         meta...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `mask_time_length`

Occurrences: 4

Context: ...proximately ``mask_time_prob * sequence_length // mask_time_length`` feature "                 "vectors will be mask...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `mask_time_prob`

Occurrences: 4

Context: ...lity for the final projection layer."},     )     mask_time_prob: float = field(         default=0.05,         met...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `masked_fill`

Occurrences: 1

Context: ...rectly         labels = labels_batch["input_ids"].masked_fill(labels_batch.attention_mask.ne(1), -100)         ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `max_duration_in_seconds`

Occurrences: 4

Context: ...ld be evaluated on. E.g. `'wer cer'`"},     )     max_duration_in_seconds: float = field(         default=20.0,         met...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `max_eval_samples`

Occurrences: 7

Context: ...value if set."             )         },     )     max_eval_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `max_input_length`

Occurrences: 2

Context: ...n input length for sample rate & max duration     max_input_length = data_args.max_duration_in_seconds * feature_ext...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `max_length`

Occurrences: 3

Context: ...      sequence if provided).             * :obj:`'max_length'`: Pad to a maximum length specified with the arg...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `max_length_labels`

Occurrences: 1

Context: ...nd optionally padding length (see above).         max_length_labels (:obj:`int`, `optional`):             Maximum len...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `max_train_samples`

Occurrences: 7

Context: ...cesses to use for the preprocessing."},     )     max_train_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `min_duration_in_seconds`

Occurrences: 3

Context: ...n_in_seconds`"             )         },     )     min_duration_in_seconds: float = field(         default=0.0,         meta...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `min_input_length`

Occurrences: 3

Context: ..._in_seconds * feature_extractor.sampling_rate     min_input_length = data_args.min_duration_in_seconds * feature_ext...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `model_args`

Occurrences: 27

Context: ...   # let's parse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_fil...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ... feature_extractor_input_name = feature_extractor.model_input_names[0]      # `phoneme_language` is only relevant if ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `model_name_or_path`

Occurrences: 7

Context: ...izer we are going to fine-tune from.     """      model_name_or_path: str = field(         metadata={"help": "Path to ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...y `tokenizer_class` if present in config else by `model_type`         tokenizer_kwargs = {             "config...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}, "         f"distributed t...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `num_proc`

Occurrences: 2

Context: ...raw_datasets.values())).column_names,             num_proc=num_workers,             desc="preprocess dataset...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `num_workers`

Occurrences: 3

Context: ...dio_column_name = data_args.audio_column_name     num_workers = data_args.preprocessing_num_workers     feature...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `output_dir`

Occurrences: 6

Context: ...ir         tokenizer_name_or_path = training_args.output_dir          vocab_file = os.path.join(tokenizer_name...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `overwrite_cache`

Occurrences: 1

Context: ...ng the text data. Defaults to 'text'"},     )     overwrite_cache: bool = field(         default=False,         met...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 5

Context: ...nd optionally padding length (see above).         pad_to_multiple_of (:obj:`int`, `optional`):             If set will...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `pad_to_multiple_of_labels`

Occurrences: 2

Context: ...     pad_to_multiple_of: Optional[int] = None     pad_to_multiple_of_labels: Optional[int] = None     feature_extractor_input...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `pad_token`

Occurrences: 10

Context: ...p": "The unk token for the tokenizer"},     )     pad_token: str = field(         default="[PAD]",         me...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `pad_token_id`

Occurrences: 3

Context: ...nity": model_args.ctc_zero_infinity,             "pad_token_id": tokenizer.pad_token_id,             "vocab_size...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ... "         f"distributed training: {training_args.parallel_mode.value == 'distributed'}, 16-bits training: {train...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_args_into_dataclasses()      # Setup logging     logging.basicConfig(  ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `phoneme_language`

Occurrences: 6

Context: ...rd delimiter token for the tokenizer"},     )     phoneme_language: Optional[str] = field(         default=None,    ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `phonemizer_lang`

Occurrences: 1

Context: ...guage is not None:             additional_kwargs["phonemizer_lang"] = phoneme_language          batch["labels"] = t...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `pred_ids`

Occurrences: 4

Context: ...ocess_logits_for_metrics(logits, labels):         pred_ids = torch.argmax(logits, dim=-1)         return pre...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `pred_str`

Occurrences: 2

Context: ...el_ids == -100] = tokenizer.pad_token_id          pred_str = tokenizer.batch_decode(pred_ids)         # we d...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `prepare_dataset`

Occurrences: 2

Context: ...files as arrays and tokenize the targets.     def prepare_dataset(batch):         # load audio         sample = bat...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `preprocess_logits_for_metrics`

Occurrences: 3

Context: ...e we run out of memory during evaluation.     def preprocess_logits_for_metrics(logits, labels):         pred_ids = torch.argmax(...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `preprocessing_num_workers`

Occurrences: 2

Context: ...cached preprocessed datasets or not."},     )     preprocessing_num_workers: Optional[int] = field(         default=None,    ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `preprocessing_only`

Occurrences: 5

Context: ...an `min_duration_in_seconds` seconds"},     )     preprocessing_only: bool = field(         default=False,         met...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `preprocessor_config`

Occurrences: 1

Context: ... the following "             " attribute to your `preprocessor_config.json` file to suppress this warning: "           ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...val"] if training_args.do_eval else None,         processing_class=processor,         preprocess_logits_for_metrics=...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `processor_class`

Occurrences: 2

Context: ...or config that does not"             " include a `processor_class` attribute is deprecated and will be removed in v...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...s["language"] = config_name      if training_args.push_to_hub:         trainer.push_to_hub(**kwargs)     else: ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `raw_datasets`

Occurrences: 19

Context: ...seed)      # 1. First, let's load the dataset     raw_datasets = DatasetDict()      if training_args.do_train:  ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `remove_columns`

Occurrences: 3

Context: ...tch_size=-1,         keep_in_memory=True,         remove_columns=datasets["train"].column_names,     )      # take...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `remove_special_characters`

Occurrences: 2

Context: ...column_name = data_args.text_column_name      def remove_special_characters(batch):         if chars_to_ignore_regex is not N...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   # Will error if the minimal version of Transfor...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 1

Context: ...oint = None          train_result = trainer.train(resume_from_checkpoint=checkpoint)         trainer.save_model()         ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ..._multiple_of=self.pad_to_multiple_of,             return_tensors="pt",         )          labels_batch = self.proc...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `sampling_rate`

Occurrences: 8

Context: ....values())).features[data_args.audio_column_name].sampling_rate     if dataset_sampling_rate != feature_extractor...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `save_metrics`

Occurrences: 2

Context: ...ner.log_metrics("train", metrics)         trainer.save_metrics("train", metrics)         trainer.save_state()   ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...esume_from_checkpoint=checkpoint)         trainer.save_model()          metrics = train_result.metrics        ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...okenizer and config             feature_extractor.save_pretrained(training_args.output_dir)             tokenizer.s...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...er.save_metrics("train", metrics)         trainer.save_state()      # Evaluation     results = {}     if train...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...an to be masked. Approximately ``mask_time_prob * sequence_length // mask_time_length`` feature "                 "...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...    TrainingArguments,     Wav2Vec2Processor,     set_seed, ) from transformers.trainer_utils import is_main...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...rocess_index):         transformers.utils.logging.set_verbosity_info()     logger.info("Training/evaluation parameters...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `target_text`

Occurrences: 4

Context: ..._chars(batch):         all_text = " ".join(batch["target_text"])         vocab = list(set(all_text))         re...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `text_column_name`

Occurrences: 10

Context: ... the audio data. Defaults to 'audio'"},     )     text_column_name: str = field(         default="text",         met...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...(:obj:`bool`, :obj:`str` or :class:`~transformers.tokenization_utils_base.PaddingStrategy`, `optional`, defaults to :obj:`T...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `tokenizer_class`

Occurrences: 3

Context: ...has just been created         # it is defined by `tokenizer_class` if present in config else by `model_type`       ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `tokenizer_kwargs`

Occurrences: 3

Context: ...e_or_path = model_args.tokenizer_name_or_path     tokenizer_kwargs = {}     if tokenizer_name_or_path is None:      ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `tokenizer_name_or_path`

Occurrences: 8

Context: ...identifier from huggingface.co/models"}     )     tokenizer_name_or_path: Optional[str] = field(         default=None,    ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `tokenizer_type`

Occurrences: 1

Context: ...kenizer_class is not None else None,             "tokenizer_type": (config.model_type if config.tokenizer_class is...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `torch`

Occurrences: 7

Context: ...s.git", #     "datasets[audio] >= 1.18.0", #     "torch >= 1.5", #     "torchaudio", #     "librosa", #  ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `train_dataset`

Occurrences: 1

Context: ...         compute_metrics=compute_metrics,         train_dataset=vectorized_datasets["train"] if training_args.do_...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `train_result`

Occurrences: 2

Context: ...     else:             checkpoint = None          train_result = trainer.train(resume_from_checkpoint=checkpoint...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `train_samples`

Occurrences: 1

Context: ...zed_datasets["train"])         )         metrics["train_samples"] = min(max_train_samples, len(vectorized_dataset...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `train_split_name`

Occurrences: 3

Context: ...d of the Datasets library)."         },     )     train_split_name: str = field(         default="train+validation",...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ...2Vec2Processor,     set_seed, ) from transformers.trainer_utils import is_main_process from transformers.utils im...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `training_args`

Occurrences: 33

Context: ... # See all possible arguments in src/transformers/training_args.py     # or by passing the --help flag to this sc...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `transformers`

Occurrences: 11

Context: ... License.  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `transformers.trainer_utils`

Occurrences: 1

Context: ...ents,     Wav2Vec2Processor,     set_seed, ) from transformers.trainer_utils import is_main_process from transformers.utils im...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `transformers.utils`

Occurrences: 3

Context: ...formers.trainer_utils import is_main_process from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   # Will error if the mini...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `trust_remote_code`

Occurrences: 13

Context: ...uggingface`)."             )         },     )     trust_remote_code: bool = field(         default=False,         met...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ngs from dataclasses import dataclass, field from typing import Optional, Union  import datasets import ev...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `unk_token`

Occurrences: 10

Context: ...ocal machine."             )         },     )     unk_token: str = field(         default="[UNK]",         me...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `vectorized_datasets`

Occurrences: 10

Context: ..._first(desc="dataset map preprocessing"):         vectorized_datasets = raw_datasets.map(             prepare_dataset, ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `vocab_dict`

Occurrences: 11

Context: ..."vocab"][0]),         vocabs.values(),     )      vocab_dict = {v: k for k, v in enumerate(sorted(vocab_set))}...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `vocab_file`

Occurrences: 5

Context: ..._name_or_path = training_args.output_dir          vocab_file = os.path.join(tokenizer_name_or_path, "vocab.jso...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `vocab_set`

Occurrences: 2

Context: ...nion of all unique characters in each dataset     vocab_set = functools.reduce(         lambda vocab_1, vocab...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...d_token_id": tokenizer.pad_token_id,             "vocab_size": len(tokenizer),             "activation_dropout...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...ort logging import os import re import sys import warnings from dataclasses import dataclass, field from typ...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

### `word_delimiter_token`

Occurrences: 10

Context: ..."The padding token for the tokenizer"},     )     word_delimiter_token: str = field(         default="|",         metada...

[View in documentation](run_speech_recognition_ctc.py_docs.md)

