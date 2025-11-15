# Keywords: run_audio_classification.py

**File**: `examples/pytorch/audio-classification/run_audio_classification.py`
**Keywords extracted**: 109

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...mport transformers from transformers import (     AutoConfig,     AutoFeatureExtractor,     AutoModelForAudioC...

[View in documentation](run_audio_classification.py_docs.md)

### `AutoFeatureExtractor`

Occurrences: 2

Context: ...rs from transformers import (     AutoConfig,     AutoFeatureExtractor,     AutoModelForAudioClassification,     HfArgum...

[View in documentation](run_audio_classification.py_docs.md)

### `AutoModelForAudioClassification`

Occurrences: 2

Context: ...t (     AutoConfig,     AutoFeatureExtractor,     AutoModelForAudioClassification,     HfArgumentParser,     Trainer,     TrainingA...

[View in documentation](run_audio_classification.py_docs.md)

### `DataTrainingArguments`

Occurrences: 2

Context: ...random_offset + sample_length]   @dataclass class DataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](run_audio_classification.py_docs.md)

### `DatasetDict`

Occurrences: 2

Context: ... evaluate import numpy as np from datasets import DatasetDict, load_dataset  import transformers from transform...

[View in documentation](run_audio_classification.py_docs.md)

### `EvalPrediction`

Occurrences: 1

Context: ...Define our compute_metrics function. It takes an `EvalPrediction` object (a namedtuple with     # `predictions` an...

[View in documentation](run_audio_classification.py_docs.md)

### `HfArgumentParser`

Occurrences: 3

Context: ...tractor,     AutoModelForAudioClassification,     HfArgumentParser,     Trainer,     TrainingArguments,     set_seed...

[View in documentation](run_audio_classification.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_audio_classification.py_docs.md)

### `ModelArguments`

Occurrences: 2

Context: ... if the value is set."},     )   @dataclass class ModelArguments:     """     Arguments pertaining to which model/...

[View in documentation](run_audio_classification.py_docs.md)

### `Optional`

Occurrences: 10

Context: ...eld from random import randint from typing import Optional  import datasets import evaluate import numpy as ...

[View in documentation](run_audio_classification.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )      if training_args.should_...

[View in documentation](run_audio_classification.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...ification,     HfArgumentParser,     Trainer,     TrainingArguments,     set_seed, ) from transformers.utils import c...

[View in documentation](run_audio_classification.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...raw_datasets["train"].column_names:         raise ValueError(             f"--audio_column_name {data_args.aud...

[View in documentation](run_audio_classification.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ... feature encoder layers of the model."}     )     attention_mask: bool = field(         default=True, metadata={"h...

[View in documentation](run_audio_classification.py_docs.md)

### `audio_column_name`

Occurrences: 8

Context: ... 'validation'"             )         },     )     audio_column_name: str = field(         default="audio",         me...

[View in documentation](run_audio_classification.py_docs.md)

### `cache_dir`

Occurrences: 9

Context: ...or path if not the same as model_name"}     )     cache_dir: Optional[str] = field(         default=None, met...

[View in documentation](run_audio_classification.py_docs.md)

### `cast_column`

Occurrences: 1

Context: ...et sampling rate.     raw_datasets = raw_datasets.cast_column(         data_args.audio_column_name, datasets.fe...

[View in documentation](run_audio_classification.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...s,     set_seed, ) from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_audio_classification.py_docs.md)

### `class`

Occurrences: 3

Context: ...set : random_offset + sample_length]   @dataclass class DataTrainingArguments:     """     Arguments pert...

[View in documentation](run_audio_classification.py_docs.md)

### `column_names`

Occurrences: 4

Context: ...gs.audio_column_name not in raw_datasets["train"].column_names:         raise ValueError(             f"--audio_...

[View in documentation](run_audio_classification.py_docs.md)

### `compute_metrics`

Occurrences: 4

Context: ...cache_dir=model_args.cache_dir)      # Define our compute_metrics function. It takes an `EvalPrediction` object (a ...

[View in documentation](run_audio_classification.py_docs.md)

### `config_name`

Occurrences: 2

Context: ...dentifier from huggingface.co/models"},     )     config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_audio_classification.py_docs.md)

### `create_model_card`

Occurrences: 1

Context: ...r.push_to_hub(**kwargs)     else:         trainer.create_model_card(**kwargs)   if __name__ == "__main__":     main()...

[View in documentation](run_audio_classification.py_docs.md)

### `data_args`

Occurrences: 26

Context: ...arse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_file(json_file...

[View in documentation](run_audio_classification.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...ging import os import sys from dataclasses import dataclass, field from random import randint from typing imp...

[View in documentation](run_audio_classification.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...] # ///  import logging import os import sys from dataclasses import dataclass, field from random import randin...

[View in documentation](run_audio_classification.py_docs.md)

### `dataset_config_name`

Occurrences: 3

Context: ...ame of a dataset from the datasets package"})     dataset_config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_audio_classification.py_docs.md)

### `dataset_name`

Occurrences: 6

Context: ...pecify them on     the command line.     """      dataset_name: Optional[str] = field(default=None, metadata={"h...

[View in documentation](run_audio_classification.py_docs.md)

### `datasets`

Occurrences: 12

Context: .../github.com/huggingface/transformers.git", #     "datasets[audio]>=1.14.0", #     "evaluate", #     "librosa...

[View in documentation](run_audio_classification.py_docs.md)

### `do_eval`

Occurrences: 3

Context: ..., output_all_columns=False)      if training_args.do_eval:         if data_args.max_eval_samples is not Non...

[View in documentation](run_audio_classification.py_docs.md)

### `do_train`

Occurrences: 3

Context: ...el.freeze_feature_encoder()      if training_args.do_train:         if data_args.max_train_samples is not No...

[View in documentation](run_audio_classification.py_docs.md)

### `enable_default_handler`

Occurrences: 1

Context: ...rbosity(log_level)     transformers.utils.logging.enable_default_handler()     transformers.utils.logging.enable_explicit_...

[View in documentation](run_audio_classification.py_docs.md)

### `enable_explicit_format`

Occurrences: 1

Context: ..._default_handler()     transformers.utils.logging.enable_explicit_format()      # Log on each process the small summary:  ...

[View in documentation](run_audio_classification.py_docs.md)

### `eval_dataset`

Occurrences: 1

Context: ...in"] if training_args.do_train else None,         eval_dataset=raw_datasets["eval"] if training_args.do_eval els...

[View in documentation](run_audio_classification.py_docs.md)

### `eval_file`

Occurrences: 1

Context: ... the training audio paths and labels."}     )     eval_file: Optional[str] = field(         default=None, met...

[View in documentation](run_audio_classification.py_docs.md)

### `eval_pred`

Occurrences: 3

Context: ...ctionary string to float.     def compute_metrics(eval_pred):         """Computes accuracy on a batch of pred...

[View in documentation](run_audio_classification.py_docs.md)

### `eval_split_name`

Occurrences: 2

Context: ...brary). Defaults to 'train'"         },     )     eval_split_name: str = field(         default="validation",      ...

[View in documentation](run_audio_classification.py_docs.md)

### `evaluate`

Occurrences: 4

Context: ...ers.git", #     "datasets[audio]>=1.14.0", #     "evaluate", #     "librosa", #     "torchaudio", #     "tor...

[View in documentation](run_audio_classification.py_docs.md)

### `feature_extractor`

Occurrences: 9

Context: ...but it doesn't always lead to better accuracy     feature_extractor = AutoFeatureExtractor.from_pretrained(         m...

[View in documentation](run_audio_classification.py_docs.md)

### `feature_extractor_name`

Occurrences: 2

Context: ...branch name, tag name or commit id)."},     )     feature_extractor_name: Optional[str] = field(         default=None, met...

[View in documentation](run_audio_classification.py_docs.md)

### `finetuned_from`

Occurrences: 1

Context: ... (optionally) push to hub     kwargs = {         "finetuned_from": model_args.model_name_or_path,         "tasks":...

[View in documentation](run_audio_classification.py_docs.md)

### `finetuning_task`

Occurrences: 1

Context: ...l2id=label2id,         id2label=id2label,         finetuning_task="audio-classification",         cache_dir=model_a...

[View in documentation](run_audio_classification.py_docs.md)

### `freeze_feature_encoder`

Occurrences: 3

Context: ..."Name or path of preprocessor config."}     )     freeze_feature_encoder: bool = field(         default=True, metadata={"h...

[View in documentation](run_audio_classification.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...racy     feature_extractor = AutoFeatureExtractor.from_pretrained(         model_args.feature_extractor_name or mod...

[View in documentation](run_audio_classification.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...d(         model_args.model_name_or_path,         from_tf=bool(".ckpt" in model_args.model_name_or_path),  ...

[View in documentation](run_audio_classification.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...t_verbosity_info()      log_level = training_args.get_process_log_level()     logger.setLevel(log_level)     transformers...

[View in documentation](run_audio_classification.py_docs.md)

### `huggingface.co`

Occurrences: 1

Context: ...Path to pretrained model or model identifier from huggingface.co/models"},     )     config_name: Optional[str] = ...

[View in documentation](run_audio_classification.py_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 3

Context: ...ocal machine."             )         },     )     ignore_mismatched_sizes: bool = field(         default=False,         met...

[View in documentation](run_audio_classification.py_docs.md)

### `into`

Occurrences: 1

Context: ...ing `HfArgumentParser` we can turn this class     into argparse arguments to be able to specify them on ...

[View in documentation](run_audio_classification.py_docs.md)

### `json_file`

Occurrences: 1

Context: ...data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:         m...

[View in documentation](run_audio_classification.py_docs.md)

### `label_column_name`

Occurrences: 8

Context: ... the audio data. Defaults to 'audio'"},     )     label_column_name: str = field(         default="label", metadata={...

[View in documentation](run_audio_classification.py_docs.md)

### `label_ids`

Occurrences: 2

Context: ...bject (a namedtuple with     # `predictions` and `label_ids` fields) and has to return a dictionary string to...

[View in documentation](run_audio_classification.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...ort numpy as np from datasets import DatasetDict, load_dataset  import transformers from transformers import (  ...

[View in documentation](run_audio_classification.py_docs.md)

### `local_process_index`

Occurrences: 1

Context: ...r.warning(         f"Process rank: {training_args.local_process_index}, device: {training_args.device}, n_gpu: {trainin...

[View in documentation](run_audio_classification.py_docs.md)

### `log_level`

Occurrences: 4

Context: ...hould_log:         # The default of training_args.log_level is passive, so we set log level at info here to h...

[View in documentation](run_audio_classification.py_docs.md)

### `log_metrics`

Occurrences: 2

Context: ...int)         trainer.save_model()         trainer.log_metrics("train", train_result.metrics)         trainer.sa...

[View in documentation](run_audio_classification.py_docs.md)

### `logging`

Occurrences: 9

Context: ...orchaudio", #     "torch>=1.6", # ] # ///  import logging import os import sys from dataclasses import data...

[View in documentation](run_audio_classification.py_docs.md)

### `max_eval_samples`

Occurrences: 3

Context: ...value if set."             )         },     )     max_eval_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_audio_classification.py_docs.md)

### `max_length`

Occurrences: 4

Context: ...nts.txt")   def random_subsample(wav: np.ndarray, max_length: float, sample_rate: int = 16000):     """Randoml...

[View in documentation](run_audio_classification.py_docs.md)

### `max_length_seconds`

Occurrences: 2

Context: ...value if set."             )         },     )     max_length_seconds: float = field(         default=20,         metad...

[View in documentation](run_audio_classification.py_docs.md)

### `max_train_samples`

Occurrences: 3

Context: ...ining the labels. Defaults to 'label'"}     )     max_train_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_audio_classification.py_docs.md)

### `model_args`

Occurrences: 29

Context: ...   # let's parse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_fil...

[View in documentation](run_audio_classification.py_docs.md)

### `model_input_name`

Occurrences: 5

Context: ..._rate=feature_extractor.sampling_rate)     )      model_input_name = feature_extractor.model_input_names[0]      def...

[View in documentation](run_audio_classification.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...)     )      model_input_name = feature_extractor.model_input_names[0]      def train_transforms(batch):         """A...

[View in documentation](run_audio_classification.py_docs.md)

### `model_name`

Occurrences: 1

Context: ...Pretrained config name or path if not the same as model_name"}     )     cache_dir: Optional[str] = field(    ...

[View in documentation](run_audio_classification.py_docs.md)

### `model_name_or_path`

Occurrences: 6

Context: ...izer we are going to fine-tune from.     """      model_name_or_path: str = field(         default="facebook/wav2vec2-...

[View in documentation](run_audio_classification.py_docs.md)

### `model_revision`

Occurrences: 4

Context: ...rained models downloaded from the Hub"}     )     model_revision: str = field(         default="main",         met...

[View in documentation](run_audio_classification.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}, "         + f"distributed...

[View in documentation](run_audio_classification.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...ig_name or model_args.model_name_or_path,         num_labels=len(labels),         label2id=label2id,         i...

[View in documentation](run_audio_classification.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... Optional  import datasets import evaluate import numpy as np from datasets import DatasetDict, load_data...

[View in documentation](run_audio_classification.py_docs.md)

### `output_all_columns`

Occurrences: 2

Context: ...datasets["train"].set_transform(train_transforms, output_all_columns=False)      if training_args.do_eval:         if ...

[View in documentation](run_audio_classification.py_docs.md)

### `output_batch`

Occurrences: 6

Context: ...ing_rate=feature_extractor.sampling_rate)         output_batch = {model_input_name: inputs.get(model_input_name)...

[View in documentation](run_audio_classification.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ...         + f"distributed training: {training_args.parallel_mode.value == 'distributed'}, 16-bits training: {train...

[View in documentation](run_audio_classification.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_args_into_dataclasses()      # Setup logging     logging.basicConfig(  ...

[View in documentation](run_audio_classification.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:...

[View in documentation](run_audio_classification.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...         compute_metrics=compute_metrics,         processing_class=feature_extractor,     )      # Training     if t...

[View in documentation](run_audio_classification.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...udio-classification"],     }     if training_args.push_to_hub:         trainer.push_to_hub(**kwargs)     else: ...

[View in documentation](run_audio_classification.py_docs.md)

### `randint`

Occurrences: 2

Context: ...lasses import dataclass, field from random import randint from typing import Optional  import datasets impo...

[View in documentation](run_audio_classification.py_docs.md)

### `random`

Occurrences: 1

Context: ...sys from dataclasses import dataclass, field from random import randint from typing import Optional  impor...

[View in documentation](run_audio_classification.py_docs.md)

### `random_offset`

Occurrences: 3

Context: ...len(wav) <= sample_length:         return wav     random_offset = randint(0, len(wav) - sample_length - 1)     re...

[View in documentation](run_audio_classification.py_docs.md)

### `random_subsample`

Occurrences: 2

Context: ...rch/audio-classification/requirements.txt")   def random_subsample(wav: np.ndarray, max_length: float, sample_rate: ...

[View in documentation](run_audio_classification.py_docs.md)

### `raw_datasets`

Occurrences: 18

Context: ...prepare it for the audio classification task.     raw_datasets = DatasetDict()     raw_datasets["train"] = load_...

[View in documentation](run_audio_classification.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   logger = logging.getLogger(__name__)  # Will er...

[View in documentation](run_audio_classification.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 3

Context: ...       checkpoint = None         if training_args.resume_from_checkpoint is not None:             checkpoint = training_ar...

[View in documentation](run_audio_classification.py_docs.md)

### `return_attention_mask`

Occurrences: 2

Context: ...rain'].column_names)}."         )      # Setting `return_attention_mask=True` is the way to get a correctly masked mean-p...

[View in documentation](run_audio_classification.py_docs.md)

### `sample_length`

Occurrences: 4

Context: ... `max_length` seconds from the input audio"""     sample_length = int(round(sample_rate * max_length))     if len...

[View in documentation](run_audio_classification.py_docs.md)

### `sample_rate`

Occurrences: 3

Context: ...dom_subsample(wav: np.ndarray, max_length: float, sample_rate: int = 16000):     """Randomly sample chunks of `...

[View in documentation](run_audio_classification.py_docs.md)

### `sampling_rate`

Occurrences: 7

Context: ...a_args.audio_column_name, datasets.features.Audio(sampling_rate=feature_extractor.sampling_rate)     )      model...

[View in documentation](run_audio_classification.py_docs.md)

### `save_metrics`

Occurrences: 2

Context: ...cs("train", train_result.metrics)         trainer.save_metrics("train", train_result.metrics)         trainer.sa...

[View in documentation](run_audio_classification.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...esume_from_checkpoint=checkpoint)         trainer.save_model()         trainer.log_metrics("train", train_resu...

[View in documentation](run_audio_classification.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...cs("train", train_result.metrics)         trainer.save_state()      # Evaluation     if training_args.do_eval:...

[View in documentation](run_audio_classification.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...ntParser,     Trainer,     TrainingArguments,     set_seed, ) from transformers.utils import check_min_versi...

[View in documentation](run_audio_classification.py_docs.md)

### `set_transform`

Occurrences: 2

Context: ...training transforms         raw_datasets["train"].set_transform(train_transforms, output_all_columns=False)      ...

[View in documentation](run_audio_classification.py_docs.md)

### `set_verbosity`

Occurrences: 1

Context: ...etLevel(log_level)     transformers.utils.logging.set_verbosity(log_level)     transformers.utils.logging.enable_...

[View in documentation](run_audio_classification.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... that default.         transformers.utils.logging.set_verbosity_info()      log_level = training_args.get_process_log_...

[View in documentation](run_audio_classification.py_docs.md)

### `should_log`

Occurrences: 1

Context: ...Handler(sys.stdout)],     )      if training_args.should_log:         # The default of training_args.log_level...

[View in documentation](run_audio_classification.py_docs.md)

### `subsampled_wavs`

Occurrences: 3

Context: ...Apply train_transforms across a batch."""         subsampled_wavs = []         for audio in batch[data_args.audio_c...

[View in documentation](run_audio_classification.py_docs.md)

### `train_dataset`

Occurrences: 1

Context: ... model=model,         args=training_args,         train_dataset=raw_datasets["train"] if training_args.do_train e...

[View in documentation](run_audio_classification.py_docs.md)

### `train_file`

Occurrences: 1

Context: ...et to use (via the datasets library)."}     )     train_file: Optional[str] = field(         default=None, met...

[View in documentation](run_audio_classification.py_docs.md)

### `train_result`

Occurrences: 3

Context: ...nt = training_args.resume_from_checkpoint         train_result = trainer.train(resume_from_checkpoint=checkpoint...

[View in documentation](run_audio_classification.py_docs.md)

### `train_split_name`

Occurrences: 2

Context: ...he validation audio paths and labels."}     )     train_split_name: str = field(         default="train",         me...

[View in documentation](run_audio_classification.py_docs.md)

### `train_transforms`

Occurrences: 3

Context: ...= feature_extractor.model_input_names[0]      def train_transforms(batch):         """Apply train_transforms across ...

[View in documentation](run_audio_classification.py_docs.md)

### `training_args`

Occurrences: 25

Context: ... # See all possible arguments in src/transformers/training_args.py     # or by passing the --help flag to this sc...

[View in documentation](run_audio_classification.py_docs.md)

### `transformers`

Occurrences: 11

Context: ... License.  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_audio_classification.py_docs.md)

### `transformers.utils`

Occurrences: 6

Context: ...iner,     TrainingArguments,     set_seed, ) from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_audio_classification.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   logger = logging.getLogg...

[View in documentation](run_audio_classification.py_docs.md)

### `trust_remote_code`

Occurrences: 11

Context: ...uggingface`)."             )         },     )     trust_remote_code: bool = field(         default=False,         met...

[View in documentation](run_audio_classification.py_docs.md)

### `typing`

Occurrences: 1

Context: ... dataclass, field from random import randint from typing import Optional  import datasets import evaluate ...

[View in documentation](run_audio_classification.py_docs.md)

### `val_transforms`

Occurrences: 3

Context: ...lumn_name])          return output_batch      def val_transforms(batch):         """Apply val_transforms across a ...

[View in documentation](run_audio_classification.py_docs.md)

