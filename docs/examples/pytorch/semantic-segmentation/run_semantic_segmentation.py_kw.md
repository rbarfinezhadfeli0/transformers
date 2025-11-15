# Keywords: run_semantic_segmentation.py

**File**: `examples/pytorch/semantic-segmentation/run_semantic_segmentation.py`
**Keywords extracted**: 130

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...mport transformers from transformers import (     AutoConfig,     AutoImageProcessor,     AutoModelForSemantic...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...rs from transformers import (     AutoConfig,     AutoImageProcessor,     AutoModelForSemanticSegmentation,     HfArgu...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `AutoModelForSemanticSegmentation`

Occurrences: 3

Context: ...ort (     AutoConfig,     AutoImageProcessor,     AutoModelForSemanticSegmentation,     HfArgumentParser,     Trainer,     TrainingA...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `DataTrainingArguments`

Occurrences: 2

Context: ...= 254] = 255     return labels   @dataclass class DataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `EvalPrediction`

Occurrences: 1

Context: ...Define our compute_metrics function. It takes an `EvalPrediction` object (a namedtuple with a     # predictions an...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...use `do_reduce_labels` instead.",                 FutureWarning,             )   @dataclass class ModelArguments:...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `HfArgumentParser`

Occurrences: 3

Context: ...cessor,     AutoModelForSemanticSegmentation,     HfArgumentParser,     Trainer,     TrainingArguments,     default_...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `HorizontalFlip`

Occurrences: 1

Context: ...height=height, width=width, p=1.0),             A.HorizontalFlip(p=0.5),             A.Normalize(mean=image_proces...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `ModelArguments`

Occurrences: 2

Context: ...  FutureWarning,             )   @dataclass class ModelArguments:     """     Arguments pertaining to which model/...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `Optional`

Occurrences: 10

Context: ... from functools import partial from typing import Optional  import albumentations as A import evaluate impor...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `PadIfNeeded`

Occurrences: 1

Context: ... 255, because it is ignored by loss             A.PadIfNeeded(min_height=height, min_width=width, border_mode=0...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `RandomCrop`

Occurrences: 1

Context: ..., border_mode=0, value=255, p=1.0),             A.RandomCrop(height=height, width=width, p=1.0),             A...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )      if training_args.should_...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `ToTensorV2`

Occurrences: 3

Context: ...p import torch from albumentations.pytorch import ToTensorV2 from datasets import load_dataset from huggingfac...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...mentation,     HfArgumentParser,     Trainer,     TrainingArguments,     default_data_collator, ) from transformers.u...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...d self.validation_dir is None):             raise ValueError(                 "You must specify either a datas...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `__post_init__`

Occurrences: 1

Context: ... and replace background by 255."},     )      def __post_init__(self):         if self.dataset_name is None and (...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `albumentations`

Occurrences: 4

Context: ...lerate", #     "evaluate"" #     "Pillow", #     "albumentations >= 1.4.16", # ] # ///  import json import logging...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `albumentations.pytorch`

Occurrences: 1

Context: ...ort evaluate import numpy as np import torch from albumentations.pytorch import ToTensorV2 from datasets import load_datas...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...pe[-2:],             mode="bilinear",             align_corners=False,         ).argmax(dim=1)          pred_labe...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `border_mode`

Occurrences: 1

Context: ...A.PadIfNeeded(min_height=height, min_width=width, border_mode=0, value=255, p=1.0),             A.RandomCrop(he...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `cache_dir`

Occurrences: 11

Context: ...or path if not the same as model_name"}     )     cache_dir: Optional[str] = field(         default=None, met...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...t_data_collator, ) from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `class`

Occurrences: 5

Context: ... other labels by 1.      Example:         Initial class labels:         0 - background; 1 - road; 2 - car...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `column_names`

Occurrences: 2

Context: ...resent)     if "pixel_values" in dataset["train"].column_names:         dataset = dataset.rename_columns({"pixel...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `compute_metrics`

Occurrences: 4

Context: ...cache_dir=model_args.cache_dir)      # Define our compute_metrics function. It takes an `EvalPrediction` object (a ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `config_name`

Occurrences: 2

Context: ...dentifier from huggingface.co/models"},     )     config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `create_model_card`

Occurrences: 1

Context: ...r.push_to_hub(**kwargs)     else:         trainer.create_model_card(**kwargs)   if __name__ == "__main__":     main()...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `data_args`

Occurrences: 18

Context: ...arse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_file(json_file...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `data_collator`

Occurrences: 1

Context: ...        processing_class=image_processor,         data_collator=default_data_collator,     )      # Training     ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...mport sys import warnings from dataclasses import dataclass, field from functools import partial from typing ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...logging import os import sys import warnings from dataclasses import dataclass, field from functools import par...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `dataset_config_name`

Occurrences: 1

Context: ...dataset hosted on the hub)."         },     )     dataset_config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `dataset_name`

Occurrences: 6

Context: ...pecify     them on the command line.     """      dataset_name: Optional[str] = field(         default="segments...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `datasets`

Occurrences: 6

Context: .../github.com/huggingface/transformers.git", #     "datasets >= 2.0.0", #     "torch >= 1.3", #     "accelerat...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `default_data_collator`

Occurrences: 2

Context: ...ntParser,     Trainer,     TrainingArguments,     default_data_collator, ) from transformers.utils import check_min_versi...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `do_eval`

Occurrences: 4

Context: ...(preprocess_train_batch_fn)      if training_args.do_eval:         if "validation" not in dataset:         ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `do_reduce_labels`

Occurrences: 8

Context: ...value if set."             )         },     )     do_reduce_labels: Optional[bool] = field(         default=False,  ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `do_train`

Occurrences: 4

Context: ... transforms=val_transforms)      if training_args.do_train:         if "train" not in dataset:             r...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `enable_default_handler`

Occurrences: 1

Context: ...rbosity(log_level)     transformers.utils.logging.enable_default_handler()     transformers.utils.logging.enable_explicit_...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `enable_explicit_format`

Occurrences: 1

Context: ..._default_handler()     transformers.utils.logging.enable_explicit_format()      # Log on each process the small summary:  ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `eval_dataset`

Occurrences: 1

Context: ...in"] if training_args.do_train else None,         eval_dataset=dataset["validation"] if training_args.do_eval el...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `eval_pred`

Occurrences: 2

Context: ...oat.     @torch.no_grad()     def compute_metrics(eval_pred):         logits, labels = eval_pred         logi...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `evaluate`

Occurrences: 5

Context: ... #     "torch >= 1.3", #     "accelerate", #     "evaluate"" #     "Pillow", #     "albumentations >= 1.4.16...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `example_batch`

Occurrences: 3

Context: ...orV2(),         ]     )      def preprocess_batch(example_batch, transforms: A.Compose):         pixel_values = [...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `finetuned_from`

Occurrences: 1

Context: ... (optionally) push to hub     kwargs = {         "finetuned_from": model_args.model_name_or_path,         "dataset...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `from_numpy`

Occurrences: 1

Context: ... labels = eval_pred         logits_tensor = torch.from_numpy(logits)         # scale the logits to the size of...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...          return metrics      config = AutoConfig.from_pretrained(         model_args.config_name or model_args.mod...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...d(         model_args.model_name_or_path,         from_tf=bool(".ckpt" in model_args.model_name_or_path),  ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `functools`

Occurrences: 1

Context: ...ngs from dataclasses import dataclass, field from functools import partial from typing import Optional  impor...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...t_verbosity_info()      log_level = training_args.get_process_log_level()     logger.setLevel(log_level)     transformers...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...s import load_dataset from huggingface_hub import hf_hub_download from torch import nn  import transformers from tr...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `huggingface.co`

Occurrences: 1

Context: ...Path to pretrained model or model identifier from huggingface.co/models"},     )     config_name: Optional[str] = ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ToTensorV2 from datasets import load_dataset from huggingface_hub import hf_hub_download from torch import nn  impo...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...            num_labels=len(id2label),             ignore_index=0,             reduce_labels=image_processor.do_r...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `image_mean`

Occurrences: 2

Context: ....5),             A.Normalize(mean=image_processor.image_mean, std=image_processor.image_std, max_pixel_value=2...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `image_processor`

Occurrences: 12

Context: ...        ignore_index=0,             reduce_labels=image_processor.do_reduce_labels,         )         # add per cat...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `image_processor_name`

Occurrences: 2

Context: ...branch name, tag name or commit id)."},     )     image_processor_name: str = field(default=None, metadata={"help": "Nam...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `image_std`

Occurrences: 2

Context: ...n=image_processor.image_mean, std=image_processor.image_std, max_pixel_value=255.0, p=1.0),             ToTen...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `into`

Occurrences: 1

Context: ...  Using `HfArgumentParser` we can turn this class into argparse arguments to be able to specify     them...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `json`

Occurrences: 6

Context: ...    "albumentations >= 1.4.16", # ] # ///  import json import logging import os import sys import warnin...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `json_file`

Occurrences: 1

Context: ...data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:         m...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `label_ids`

Occurrences: 1

Context: ...object (a namedtuple with a     # predictions and label_ids field) and has to return a dictionary string to f...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `labels`

Occurrences: 21

Context: .../requirements.txt")   def reduce_labels_transform(labels: np.ndarray, **kwargs) -> np.ndarray:     """Set ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...ns.pytorch import ToTensorV2 from datasets import load_dataset from huggingface_hub import hf_hub_download from ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `local`

Occurrences: 3

Context: ...s it will execute code present on the Hub on your local machine."             )         },     )   def ma...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `local_process_index`

Occurrences: 1

Context: ...r.warning(         f"Process rank: {training_args.local_process_index}, device: {training_args.device}, n_gpu: {trainin...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `log_level`

Occurrences: 4

Context: ...hould_log:         # The default of training_args.log_level is passive, so we set log level at info here to h...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `log_metrics`

Occurrences: 2

Context: ...int)         trainer.save_model()         trainer.log_metrics("train", train_result.metrics)         trainer.sa...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `logging`

Occurrences: 9

Context: ...tations >= 1.4.16", # ] # ///  import json import logging import os import sys import warnings from datacla...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `logits_tensor`

Occurrences: 4

Context: ...pred):         logits, labels = eval_pred         logits_tensor = torch.from_numpy(logits)         # scale the lo...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `max_eval_samples`

Occurrences: 3

Context: ...value if set."             )         },     )     max_eval_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `max_pixel_value`

Occurrences: 2

Context: ...cessor.image_mean, std=image_processor.image_std, max_pixel_value=255.0, p=1.0),             ToTensorV2(),         ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `max_train_samples`

Occurrences: 3

Context: ...to split off of train for validation."}     )     max_train_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `mean_iou`

Occurrences: 1

Context: ... the evaluate package     metric = evaluate.load("mean_iou", cache_dir=model_args.cache_dir)      # Define o...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `min_height`

Occurrences: 1

Context: ...e it is ignored by loss             A.PadIfNeeded(min_height=height, min_width=width, border_mode=0, value=255...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `min_width`

Occurrences: 1

Context: ...loss             A.PadIfNeeded(min_height=height, min_width=width, border_mode=0, value=255, p=1.0),         ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `model_args`

Occurrences: 24

Context: ...   # let's parse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_fil...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `model_name`

Occurrences: 1

Context: ...Pretrained config name or path if not the same as model_name"}     )     cache_dir: Optional[str] = field(    ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `model_name_or_path`

Occurrences: 6

Context: ...izer we are going to fine-tune from.     """      model_name_or_path: str = field(         default="nvidia/mit-b0",   ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `model_revision`

Occurrences: 4

Context: ... pretrained models downloaded from s3"}     )     model_revision: str = field(         default="main",         met...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}, "         + f"distributed...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...o return a dictionary string to float.     @torch.no_grad()     def compute_metrics(eval_pred):         log...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...abels,             references=labels,             num_labels=len(id2label),             ignore_index=0,       ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...import albumentations as A import evaluate import numpy as np import torch from albumentations.pytorch im...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ...         + f"distributed training: {training_args.parallel_mode.value == 'distributed'}, 16-bits training: {train...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_args_into_dataclasses()      # Setup logging     logging.basicConfig(  ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `partial`

Occurrences: 4

Context: ...ses import dataclass, field from functools import partial from typing import Optional  import albumentation...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `per_category_accuracy`

Occurrences: 3

Context: ...ory metrics as individual key-value pairs         per_category_accuracy = metrics.pop("per_category_accuracy").tolist()  ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `per_category_iou`

Occurrences: 3

Context: ...ics.pop("per_category_accuracy").tolist()         per_category_iou = metrics.pop("per_category_iou").tolist()       ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ...y "image" and "label" need to be present)     if "pixel_values" in dataset["train"].column_names:         datase...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `pred_labels`

Occurrences: 2

Context: ...n_corners=False,         ).argmax(dim=1)          pred_labels = logits_tensor.detach().cpu().numpy()         me...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `preprocess_batch`

Occurrences: 3

Context: ...           ToTensorV2(),         ]     )      def preprocess_batch(example_batch, transforms: A.Compose):         pi...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `preprocess_train_batch_fn`

Occurrences: 2

Context: ...   # so we use partial to pass the transforms     preprocess_train_batch_fn = partial(preprocess_batch, transforms=train_tran...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `preprocess_val_batch_fn`

Occurrences: 2

Context: ...reprocess_batch, transforms=train_transforms)     preprocess_val_batch_fn = partial(preprocess_batch, transforms=val_transf...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...         compute_metrics=compute_metrics,         processing_class=image_processor,         data_collator=default_da...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...mentation", "vision"],     }     if training_args.push_to_hub:         trainer.push_to_hub(**kwargs)     else: ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `reduce_labels`

Occurrences: 7

Context: ... by 1 and replace background by 255."},     )     reduce_labels: Optional[bool] = field(         default=False,  ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `reduce_labels_transform`

Occurrences: 3

Context: ...ch/semantic-segmentation/requirements.txt")   def reduce_labels_transform(labels: np.ndarray, **kwargs) -> np.ndarray:     ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `rename_columns`

Occurrences: 2

Context: ...["train"].column_names:         dataset = dataset.rename_columns({"pixel_values": "image"})     if "annotation" in...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `repo_id`

Occurrences: 3

Context: ...a_args.dataset_name == "scene_parse_150":         repo_id = "huggingface/label-files"         filename = "a...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset")))     id2label = {int(k): v for k, v i...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   """ Finetuning any 🤗 Transformers model support...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 3

Context: ...       checkpoint = None         if training_args.resume_from_checkpoint is not None:             checkpoint = training_ar...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `save_metrics`

Occurrences: 2

Context: ...cs("train", train_result.metrics)         trainer.save_metrics("train", train_result.metrics)         trainer.sa...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...esume_from_checkpoint=checkpoint)         trainer.save_model()         trainer.log_metrics("train", train_resu...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...cs("train", train_result.metrics)         trainer.save_state()      # Evaluation     if training_args.do_eval:...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `set_transform`

Occurrences: 2

Context: ... the training transforms         dataset["train"].set_transform(preprocess_train_batch_fn)      if training_args....

[View in documentation](run_semantic_segmentation.py_docs.md)

### `set_verbosity`

Occurrences: 1

Context: ...etLevel(log_level)     transformers.utils.logging.set_verbosity(log_level)     transformers.utils.logging.enable_...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... that default.         transformers.utils.logging.set_verbosity_info()      log_level = training_args.get_process_log_...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `shortest_edge`

Occurrences: 5

Context: ...s to be applied to each image and target.     if "shortest_edge" in image_processor.size:         # We instead se...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `should_log`

Occurrences: 1

Context: ...Handler(sys.stdout)],     )      if training_args.should_log:         # The default of training_args.log_level...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `torch`

Occurrences: 9

Context: ...nsformers.git", #     "datasets >= 2.0.0", #     "torch >= 1.3", #     "accelerate", #     "evaluate"" # ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `train_dataset`

Occurrences: 1

Context: ... model=model,         args=training_args,         train_dataset=dataset["train"] if training_args.do_train else N...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `train_dir`

Occurrences: 1

Context: ...):         if self.dataset_name is None and (self.train_dir is None and self.validation_dir is None):        ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `train_result`

Occurrences: 3

Context: ...nt = training_args.resume_from_checkpoint         train_result = trainer.train(resume_from_checkpoint=checkpoint...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `train_test_split`

Occurrences: 1

Context: ...val_split > 0.0:         split = dataset["train"].train_test_split(data_args.train_val_split)         dataset["train...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `train_transforms`

Occurrences: 2

Context: ...size["height"], image_processor.size["width"]     train_transforms = A.Compose(         [             A.Lambda(     ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `train_val_split`

Occurrences: 6

Context: ...et to use (via the datasets library)."}     )     train_val_split: Optional[float] = field(         default=0.15, m...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `training_args`

Occurrences: 24

Context: ... # See all possible arguments in src/transformers/training_args.py     # or by passing the --help flag to this sc...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `transformers`

Occurrences: 11

Context: ...sions and  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `transformers.utils`

Occurrences: 6

Context: ...iningArguments,     default_data_collator, ) from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_semantic_segmentation.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   """ Finetuning any 🤗 Tra...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `trust_remote_code`

Occurrences: 9

Context: ...uggingface`)."             )         },     )     trust_remote_code: bool = field(         default=False,         met...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `typing`

Occurrences: 1

Context: ...taclass, field from functools import partial from typing import Optional  import albumentations as A impor...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `val_transforms`

Occurrences: 2

Context: ...0),             ToTensorV2(),         ]     )     val_transforms = A.Compose(         [             A.Lambda(     ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `validation_dir`

Occurrences: 1

Context: ...name is None and (self.train_dir is None and self.validation_dir is None):             raise ValueError(          ...

[View in documentation](run_semantic_segmentation.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...t json import logging import os import sys import warnings from dataclasses import dataclass, field from fun...

[View in documentation](run_semantic_segmentation.py_docs.md)

