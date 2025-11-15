# Keywords: run_instance_segmentation_no_trainer.py

**File**: `examples/pytorch/instance-segmentation/run_instance_segmentation_no_trainer.py`
**Keywords extracted**: 201

---

## Keyword Index

### `Accelerator`

Occurrences: 6

Context: ...t numpy as np import torch from accelerate import Accelerator from accelerate.utils import set_seed from datase...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ...s.txt")   def parse_args():     parser = argparse.ArgumentParser(description="Finetune a transformers model for in...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `AutoImageProcessor`

Occurrences: 3

Context: ...mport transformers from transformers import (     AutoImageProcessor,     AutoModelForUniversalSegmentation,     Sched...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `AutoModelForUniversalSegmentation`

Occurrences: 2

Context: ...transformers import (     AutoImageProcessor,     AutoModelForUniversalSegmentation,     SchedulerType,     get_scheduler, ) from tra...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...) from transformers.image_processing_utils import BatchFeature from transformers.utils import check_min_version ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `DataLoader`

Occurrences: 3

Context: ...ace_hub import HfApi from torch.utils.data import DataLoader from torchmetrics.detection.mean_ap import MeanAv...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `HfApi`

Occurrences: 3

Context: ...s import load_dataset from huggingface_hub import HfApi from torch.utils.data import DataLoader from torc...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `HorizontalFlip`

Occurrences: 1

Context: ...nd_transform = A.Compose(         [             A.HorizontalFlip(p=0.5),             A.RandomBrightnessContrast(p=...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `HueSaturationValue`

Occurrences: 1

Context: ... A.RandomBrightnessContrast(p=0.5),             A.HueSaturationValue(p=0.1),         ],     )     validation_transform...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `Mapping`

Occurrences: 3

Context: ... import os import sys from collections.abc import Mapping from functools import partial from pathlib import...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `MeanAveragePrecision`

Occurrences: 2

Context: ...Loader from torchmetrics.detection.mean_ap import MeanAveragePrecision from tqdm import tqdm  import transformers from t...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `NoOp`

Occurrences: 1

Context: ...     validation_transform = A.Compose(         [A.NoOp()],     )      # Make transform functions for bat...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `Path`

Occurrences: 4

Context: ...from functools import partial from pathlib import Path from typing import Any  import albumentations as ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `RandomBrightnessContrast`

Occurrences: 1

Context: ...           A.HorizontalFlip(p=0.5),             A.RandomBrightnessContrast(p=0.5),             A.HueSaturationValue(p=0.1), ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `SchedulerType`

Occurrences: 2

Context: ...essor,     AutoModelForUniversalSegmentation,     SchedulerType,     get_scheduler, ) from transformers.image_pro...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )      if accelerator.is_local_...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `TensorBoard`

Occurrences: 1

Context: ...         experiment_config = vars(args)         # TensorBoard cannot log Enums, need the raw value         expe...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...    if args.output_dir is None:             raise ValueError(                 "Need an `output_dir` to create ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `accelerate`

Occurrences: 2

Context: ...ort datasets import numpy as np import torch from accelerate import Accelerator from accelerate.utils import s...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...ort torch from accelerate import Accelerator from accelerate.utils import set_seed from datasets import load_dataset...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `accelerator_log_kwargs`

Occurrences: 4

Context: ...l supported trackers     # in the environment     accelerator_log_kwargs = {}      if args.with_tracking:         accelera...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `active_dataloader`

Occurrences: 3

Context: ...oader when resuming from a checkpoint             active_dataloader = accelerator.skip_first_batches(train_dataloader...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `adam_epsilon`

Occurrences: 2

Context: ...mizer",     )     parser.add_argument(         "--adam_epsilon",         type=float,         default=1e-8,      ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `add_argument`

Occurrences: 28

Context: ...odel for instance segmentation task")      parser.add_argument(         "--model_name_or_path",         type=str...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `albumentations`

Occurrences: 2

Context: .../github.com/huggingface/transformers.git", #     "albumentations >= 1.4.16", #     "timm", #     "datasets", #    ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `all_results`

Occurrences: 1

Context: ...         with open(os.path.join(args.output_dir, "all_results.json"), "w") as f:                 json.dump(metr...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `argparse`

Occurrences: 3

Context: ...stance segmentation with Accelerate 🚀."""  import argparse import json import logging import math import os ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `aug_image`

Occurrences: 2

Context: ...image, mask=semantic_and_instance_masks)          aug_image = output["image"]         aug_semantic_and_instan...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `aug_instance_mask`

Occurrences: 2

Context: ...antic_and_instance_masks = output["mask"]         aug_instance_mask = aug_semantic_and_instance_masks[..., 1]        ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `aug_semantic_and_instance_masks`

Occurrences: 3

Context: ...sks)          aug_image = output["image"]         aug_semantic_and_instance_masks = output["mask"]         aug_instance_mask = aug_...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `augment_and_transform_batch`

Occurrences: 3

Context: ...output_dir, exist_ok=True)      return args   def augment_and_transform_batch(     examples: Mapping[str, Any], transform: A.Co...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...taLoader(         dataset["train"], shuffle=True, batch_size=args.per_device_train_batch_size, **dataloader_co...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `cache_dir`

Occurrences: 3

Context: ...lass.",     )     parser.add_argument(         "--cache_dir",         type=str,         help="Path to a folde...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...mport BatchFeature from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `checkpoint`

Occurrences: 6

Context: ...     help="If the training should continue from a checkpoint folder.",     )     parser.add_argument(         ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ...or args.resume_from_checkpoint != "":             checkpoint_path = args.resume_from_checkpoint             path = ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `checkpointing_steps`

Occurrences: 10

Context: ... Model Hub.")     parser.add_argument(         "--checkpointing_steps",         type=str,         default=None,        ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `class_id`

Occurrences: 3

Context: ..._class = metrics.pop("mar_100_per_class")     for class_id, class_map, class_mar in zip(classes, map_per_cla...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `class_labels`

Occurrences: 6

Context: ..._values": [],         "mask_labels": [],         "class_labels": [],     }      for pil_image, pil_annotation in...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `class_map`

Occurrences: 2

Context: ...etrics.pop("mar_100_per_class")     for class_id, class_map, class_mar in zip(classes, map_per_class, mar_100...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `class_mar`

Occurrences: 2

Context: ..."mar_100_per_class")     for class_id, class_map, class_mar in zip(classes, map_per_class, mar_100_per_class)...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `class_metrics`

Occurrences: 1

Context: ...   metric = MeanAveragePrecision(iou_type="segm", class_metrics=True)      for inputs in tqdm(dataloader, total=l...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `class_name`

Occurrences: 3

Context: ...asses, map_per_class, mar_100_per_class):         class_name = id2label[class_id.item()] if id2label is not No...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `classes`

Occurrences: 3

Context: ...s metrics with separate metric for each class     classes = metrics.pop("classes")     map_per_class = metr...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `collate_fn`

Occurrences: 3

Context: ...l_inputs.class_labels[0])      return batch   def collate_fn(examples):     batch = {}     batch["pixel_values...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...ort logging import math import os import sys from collections.abc import Mapping from functools import partial from...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `comet_ml`

Occurrences: 1

Context: ... are `"tensorboard"`,'             ' `"wandb"`, `"comet_ml"` and `"clearml"`. Use `"all"` (default) to repor...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `commit_message`

Occurrences: 3

Context: ... repo_id=repo_id,                                 commit_message=f"Training in progress epoch {epoch}",           ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `completed_steps`

Occurrences: 10

Context: ...isable=not accelerator.is_local_main_process)     completed_steps = 0     starting_epoch = 0      # Potentially loa...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `constant_with_warmup`

Occurrences: 1

Context: ...cosine_with_restarts", "polynomial", "constant", "constant_with_warmup"],     )     parser.add_argument(         "--num_...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `cosine_with_restarts`

Occurrences: 1

Context: ...e to use.",         choices=["linear", "cosine", "cosine_with_restarts", "polynomial", "constant", "constant_with_warmup...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `create_repo`

Occurrences: 1

Context: ...          api = HfApi()             repo_id = api.create_repo(repo_name, exist_ok=True, token=args.hub_token).r...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `dataloader_common_args`

Occurrences: 3

Context: ...].with_transform(validation_transform_batch)      dataloader_common_args = {         "num_workers": args.dataloader_num_wo...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `dataloader_num_workers`

Occurrences: 2

Context: ...ader.",     )     parser.add_argument(         "--dataloader_num_workers",         type=int,         default=4,         he...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `dataset_name`

Occurrences: 2

Context: ...tance",     )     parser.add_argument(         "--dataset_name",         type=str,         help="Name of the dat...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `datasets`

Occurrences: 7

Context: ... "albumentations >= 1.4.16", #     "timm", #     "datasets", #     "torchmetrics", #     "pycocotools", # ] ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `device_specific`

Occurrences: 2

Context: ...ed along, set the training seed now.     # We set device_specific to True as we want different data augmentation pe...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `do_reduce_labels`

Occurrences: 6

Context: ...odel.",     )     parser.add_argument(         "--do_reduce_labels",         action="store_true",         help="Whet...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...trained(         args.model_name_or_path,         do_resize=True,         size={"height": args.image_height, ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `end_training`

Occurrences: 1

Context: ...  accelerator.wait_for_everyone()     accelerator.end_training()   if __name__ == "__main__":     main() ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `evaluation_loop`

Occurrences: 3

Context: ...).detach()     else:         return tensors   def evaluation_loop(model, image_processor, accelerator: Accelerator,...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `exist_ok`

Occurrences: 3

Context: ...is not None:         os.makedirs(args.output_dir, exist_ok=True)      return args   def augment_and_transfor...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `experiment_config`

Occurrences: 4

Context: ... main process.     if args.with_tracking:         experiment_config = vars(args)         # TensorBoard cannot log Enu...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `folder_path`

Occurrences: 3

Context: ...s epoch {epoch}",                                 folder_path=args.output_dir,                                 ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...---     model = AutoModelForUniversalSegmentation.from_pretrained(         args.model_name_or_path,         label2i...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `functools`

Occurrences: 1

Context: ...port sys from collections.abc import Mapping from functools import partial from pathlib import Path from typi...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `gather_for_metrics`

Occurrences: 2

Context: ...s = model(**inputs)          inputs = accelerator.gather_for_metrics(inputs)         inputs = nested_cpu(inputs)      ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `get_scheduler`

Occurrences: 2

Context: ...lForUniversalSegmentation,     SchedulerType,     get_scheduler, ) from transformers.image_processing_utils impor...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 10

Context: ...ochs.",     )     parser.add_argument(         "--gradient_accumulation_steps",         type=int,         default=1,         he...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `handle_repository_creation`

Occurrences: 2

Context: ...formers.utils.logging.set_verbosity_error()   def handle_repository_creation(accelerator: Accelerator, args: argparse.Namespac...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `hub_model_id`

Occurrences: 2

Context: ...to the Hub.")     parser.add_argument(         "--hub_model_id", type=str, help="The name of the repository to k...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `hub_token`

Occurrences: 7

Context: ...l `output_dir`."     )     parser.add_argument("--hub_token", type=str, help="The token to use to push to the...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `huggingface.co`

Occurrences: 1

Context: ...th to a pretrained model or model identifier from huggingface.co/models.",         default="facebook/mask2former-s...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...t set_seed from datasets import load_dataset from huggingface_hub import HfApi from torch.utils.data import DataLoa...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 1

Context: ...l2id=label2id,         id2label=id2label,         ignore_mismatched_sizes=True,         token=args.hub_token,     )      im...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `ignore_patterns`

Occurrences: 1

Context: ...        token=args.hub_token,                     ignore_patterns=["epoch_*"],                 )      accelerator.w...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `image_height`

Occurrences: 2

Context: ...     ),     )     parser.add_argument(         "--image_height",         type=int,         default=384,         ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `image_predictions`

Occurrences: 5

Context: ...  return_binary_maps=True,         )          for image_predictions, target_size in zip(post_processed_output, target...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...dulerType,     get_scheduler, ) from transformers.image_processing_utils import BatchFeature from transformers.utils impor...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `image_processor`

Occurrences: 14

Context: ...xamples: Mapping[str, Any], transform: A.Compose, image_processor: AutoImageProcessor ) -> BatchFeature:     batch ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `image_width`

Occurrences: 2

Context: ...odel.",     )     parser.add_argument(         "--image_width",         type=int,         default=384,         ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `index`

Occurrences: 1

Context: ...it is a mapping from semantic class name to class index.     # In case your dataset does not provide it, ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `indices`

Occurrences: 1

Context: ...for name, idx in label2id.items()}  # shift class indices by -1      id2label = {v: k for k, v in label2id....

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `init_trackers`

Occurrences: 1

Context: ...ig["lr_scheduler_type"].value         accelerator.init_trackers("instance_segmentation_no_trainer", experiment_co...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `instance`

Occurrences: 5

Context: ...# ] # ///  """Finetuning 🤗 Transformers model for instance segmentation with Accelerate 🚀."""  import argpar...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `instance_id`

Occurrences: 2

Context: ...       instance_id_to_semantic_id = {             instance_id: semantic_id for semantic_id, instance_id in uniq...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `instance_id_to_semantic_id`

Occurrences: 3

Context: ...nd_instance_masks.reshape(-1, 2), axis=0)         instance_id_to_semantic_id = {             instance_id: semantic_id for sema...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `instance_segmentation_no_trainer`

Occurrences: 1

Context: ...r_type"].value         accelerator.init_trackers("instance_segmentation_no_trainer", experiment_config)      # ---------------------...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `iou_type`

Occurrences: 1

Context: ...der, id2label):     metric = MeanAveragePrecision(iou_type="segm", class_metrics=True)      for inputs in tq...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `is_dir`

Occurrences: 1

Context: ...s = [f.name for f in os.scandir(os.getcwd()) if f.is_dir()]             dirs.sort(key=os.path.getctime)   ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `is_local_main_process`

Occurrences: 3

Context: ...r, total=len(dataloader), disable=not accelerator.is_local_main_process):         with torch.no_grad():             outpu...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `is_main_process`

Occurrences: 10

Context: ...is set."""      repo_id = None     if accelerator.is_main_process:         if args.push_to_hub:             # Retri...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `json`

Occurrences: 3

Context: ...ion with Accelerate 🚀."""  import argparse import json import logging import math import os import sys f...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `label2id`

Occurrences: 10

Context: ....trust_remote_code)      # We need to specify the label2id mapping for the model     # it is a mapping from ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `label_id`

Occurrences: 1

Context: ...),                     "labels": torch.tensor([x["label_id"] for x in image_predictions["segments_info"]]), ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `learning_rate`

Occurrences: 2

Context: ...ders.",     )     parser.add_argument(         "--learning_rate",         type=float,         default=5e-5,      ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...lerate.utils import set_seed from datasets import load_dataset from huggingface_hub import HfApi from torch.util...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `load_state`

Occurrences: 1

Context: ...eckpoint: {checkpoint_path}")         accelerator.load_state(checkpoint_path)         # Extract `epoch_{i}` or...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `log_with`

Occurrences: 1

Context: ...gs.with_tracking:         accelerator_log_kwargs["log_with"] = args.report_to         accelerator_log_kwargs...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `logging`

Occurrences: 11

Context: ...elerate 🚀."""  import argparse import json import logging import math import os import sys from collections...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `lr_scheduler`

Occurrences: 4

Context: ...poch         overrode_max_train_steps = True      lr_scheduler = get_scheduler(         name=args.lr_scheduler_t...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `lr_scheduler_type`

Occurrences: 4

Context: ...pass.",     )     parser.add_argument(         "--lr_scheduler_type",         type=SchedulerType,         default="li...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `main_process_first`

Occurrences: 1

Context: ...essor=image_processor     )      with accelerator.main_process_first():         dataset["train"] = dataset["train"].wi...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `map_per_class`

Occurrences: 3

Context: ...ch class     classes = metrics.pop("classes")     map_per_class = metrics.pop("map_per_class")     mar_100_per_cl...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `mask_labels`

Occurrences: 6

Context: ...   batch = {         "pixel_values": [],         "mask_labels": [],         "class_labels": [],     }      for ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `math`

Occurrences: 5

Context: ...import argparse import json import logging import math import os import sys from collections.abc import ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `max_train_steps`

Occurrences: 10

Context: ...to perform.")     parser.add_argument(         "--max_train_steps",         type=int,         default=None,        ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `mean_ap`

Occurrences: 1

Context: ...ata import DataLoader from torchmetrics.detection.mean_ap import MeanAveragePrecision from tqdm import tqdm...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `metrics`

Occurrences: 20

Context: ...edictions, post_processed_targets)      # Compute metrics     metrics = metric.compute()      # Replace lis...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...tions: resizing, rescaling, normalization         model_inputs = image_processor(             images=[aug_image]...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `model_name_or_path`

Occurrences: 3

Context: ...ation task")      parser.add_argument(         "--model_name_or_path",         type=str,         help="Path to a pretr...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `name`

Occurrences: 10

Context: ...nt(         "--hub_model_id", type=str, help="The name of the repository to keep in sync with the local ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `nested_cpu`

Occurrences: 5

Context: ... for example in examples])     return batch   def nested_cpu(tensors):     if isinstance(tensors, (list, tuple...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...erator.is_local_main_process):         with torch.no_grad():             outputs = model(**inputs)         ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `num_processes`

Occurrences: 3

Context: ..._warmup_steps=args.num_warmup_steps * accelerator.num_processes,         num_training_steps=args.max_train_steps ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `num_train_epochs`

Occurrences: 9

Context: ...damW optimizer",     )     parser.add_argument("--num_train_epochs", type=int, default=3, help="Total number of trai...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `num_training_steps`

Occurrences: 1

Context: ...warmup_steps * accelerator.num_processes,         num_training_steps=args.max_train_steps         if overrode_max_trai...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `num_update_steps_per_epoch`

Occurrences: 6

Context: ...g steps.     overrode_max_train_steps = False     num_update_steps_per_epoch = math.ceil(len(train_dataloader) / args.gradient...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `num_warmup_steps`

Occurrences: 3

Context: ...rmup"],     )     parser.add_argument(         "--num_warmup_steps", type=int, default=0, help="Number of steps for ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `num_workers`

Occurrences: 1

Context: ...m_batch)      dataloader_common_args = {         "num_workers": args.dataloader_num_workers,         "persisten...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...import albumentations as A import datasets import numpy as np import torch from accelerate import Acceler...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `output_dir`

Occurrences: 34

Context: ...e lr scheduler."     )     parser.add_argument("--output_dir", type=str, default=None, help="Where to store th...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `overrode_max_train_steps`

Occurrences: 4

Context: ...and math around the number of training steps.     overrode_max_train_steps = False     num_update_steps_per_epoch = math.cei...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `parse_args`

Occurrences: 3

Context: ...ch/instance-segmentation/requirements.txt")   def parse_args():     parser = argparse.ArgumentParser(descripti...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `partial`

Occurrences: 3

Context: ...lections.abc import Mapping from functools import partial from pathlib import Path from typing import Any  ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...import Mapping from functools import partial from pathlib import Path from typing import Any  import albume...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 2

Context: ...ader.",     )     parser.add_argument(         "--per_device_eval_batch_size",         type=int,         default=8,         he...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 4

Context: ...ched.",     )     parser.add_argument(         "--per_device_train_batch_size",         type=int,         default=8,         he...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `persistent_workers`

Occurrences: 1

Context: ...m_workers": args.dataloader_num_workers,         "persistent_workers": True,         "collate_fn": collate_fn,     }  ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `pil_annotation`

Occurrences: 2

Context: ...    "class_labels": [],     }      for pil_image, pil_annotation in zip(examples["image"], examples["annotation"])...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `pil_image`

Occurrences: 2

Context: ...": [],         "class_labels": [],     }      for pil_image, pil_annotation in zip(examples["image"], example...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `pixel_mask`

Occurrences: 3

Context: ...e["mask_labels"] for example in examples]     if "pixel_mask" in examples[0]:         batch["pixel_mask"] = to...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...ocessor ) -> BatchFeature:     batch = {         "pixel_values": [],         "mask_labels": [],         "class_l...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 1

Context: ...s         post_processed_output = image_processor.post_process_instance_segmentation(             outputs,             threshold=0.0, ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `post_processed_image_prediction`

Occurrences: 3

Context: ...age_predictions["segments_info"]:                 post_processed_image_prediction = {                     "masks": image_prediction...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `post_processed_output`

Occurrences: 2

Context: ...hape[-2:])          # Collect predictions         post_processed_output = image_processor.post_process_instance_segmentat...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `post_processed_predictions`

Occurrences: 3

Context: ...res"          post_processed_targets = []         post_processed_predictions = []         target_sizes = []          # Collect...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `post_processed_targets`

Occurrences: 3

Context: ...es with keys "masks", "labels", "scores"          post_processed_targets = []         post_processed_predictions = []     ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `progress_bar`

Occurrences: 4

Context: ...y show the progress bar once on each machine.     progress_bar = tqdm(range(args.max_train_steps), disable=not a...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `project_dir`

Occurrences: 1

Context: ... = args.report_to         accelerator_log_kwargs["project_dir"] = args.output_dir      accelerator = Accelerato...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `push_to_hub`

Occurrences: 9

Context: ...producible training.")     parser.add_argument("--push_to_hub", action="store_true", help="Whether or not to pu...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `reduce_labels`

Occurrences: 1

Context: ...  do_reduce_labels=args.do_reduce_labels,         reduce_labels=args.do_reduce_labels,  # TODO: remove when mask2...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `repo_id`

Occurrences: 12

Context: ...and dataset if `args.push_to_hub` is set."""      repo_id = None     if accelerator.is_main_process:       ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `repo_name`

Occurrences: 5

Context: ...args.push_to_hub:             # Retrieve of infer repo_name             repo_name = args.hub_model_id        ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `repo_type`

Occurrences: 3

Context: ...=args.output_dir,                                 repo_type="model",                                 token=ar...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `report_to`

Occurrences: 2

Context: ...ging.",     )     parser.add_argument(         "--report_to",         type=str,         default="all",       ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   logger = logging.getLogger(__name__)  # Will er...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 7

Context: ...poch.",     )     parser.add_argument(         "--resume_from_checkpoint",         type=str,         default=None,        ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `resume_step`

Occurrences: 7

Context: ...difference.replace("epoch_", "")) + 1             resume_step = None             completed_steps = starting_epo...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `return_binary_maps`

Occurrences: 1

Context: ...           target_sizes=target_sizes,             return_binary_maps=True,         )          for image_predictions, t...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...mantic_id=instance_id_to_semantic_id,             return_tensors="pt",         )          batch["pixel_values"].ap...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `save_function`

Occurrences: 3

Context: ...ator.is_main_process,                             save_function=accelerator.save,                         )      ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `save_pretrained`

Occurrences: 6

Context: ...el(model)                         unwrapped_model.save_pretrained(                             args.output_dir,    ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `save_state`

Occurrences: 2

Context: ..._dir, output_dir)                     accelerator.save_state(output_dir)                      if args.push_to_...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `segmentation_maps`

Occurrences: 1

Context: ...ssor(             images=[aug_image],             segmentation_maps=[aug_instance_mask],             instance_id_to_s...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `segments_info`

Occurrences: 3

Context: ... target_sizes):             if image_predictions["segments_info"]:                 post_processed_image_predictio...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `semantic`

Occurrences: 2

Context: ... 1]          # Create mapping from instance id to semantic id         unique_semantic_id_instance_id_pairs =...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `semantic_and_instance_masks`

Occurrences: 2

Context: ...n"]):         image = np.array(pil_image)         semantic_and_instance_masks = np.array(pil_annotation)[..., :2]          # Ap...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `semantic_class_to_id`

Occurrences: 1

Context: ... 1, "dog": 2}     label2id = dataset["train"][0]["semantic_class_to_id"]      if args.do_reduce_labels:         label2id...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `semantic_id`

Occurrences: 2

Context: ...ce_id_to_semantic_id = {             instance_id: semantic_id for semantic_id, instance_id in unique_semantic_i...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...e import Accelerator from accelerate.utils import set_seed from datasets import load_dataset from huggingfac...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `set_verbosity_error`

Occurrences: 2

Context: ...ng.INFO)     else:         datasets.utils.logging.set_verbosity_error()         transformers.utils.logging.set_verbosit...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...sity_warning()         transformers.utils.logging.set_verbosity_info()         logger.setLevel(logging.INFO)     else:...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `set_verbosity_warning`

Occurrences: 1

Context: ...ocal_main_process:         datasets.utils.logging.set_verbosity_warning()         transformers.utils.logging.set_verbosit...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `setup_logging`

Occurrences: 2

Context: ..., v in metrics.items()}      return metrics   def setup_logging(accelerator: Accelerator) -> None:     """Setup l...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `skip_first_batches`

Occurrences: 1

Context: ...point             active_dataloader = accelerator.skip_first_batches(train_dataloader, resume_step)         else:     ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `starting_epoch`

Occurrences: 7

Context: ...s_local_main_process)     completed_steps = 0     starting_epoch = 0      # Potentially load in the weights and st...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `store_true`

Occurrences: 4

Context: ...t(         "--trust_remote_code",         action="store_true",         help=(             "Whether to trust th...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `sync_gradients`

Occurrences: 2

Context: ...step behind the scenes             if accelerator.sync_gradients:                 progress_bar.update(1)          ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `target_size`

Occurrences: 2

Context: ...s=True,         )          for image_predictions, target_size in zip(post_processed_output, target_sizes):     ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `target_sizes`

Occurrences: 5

Context: ...]         post_processed_predictions = []         target_sizes = []          # Collect targets         for masks...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `torch`

Occurrences: 15

Context: ...ns as A import datasets import numpy as np import torch from accelerate import Accelerator from accelerat...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...ad_dataset from huggingface_hub import HfApi from torch.utils.data import DataLoader from torchmetrics.detection.mea...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `torchmetrics.detection.mean_ap`

Occurrences: 1

Context: ...fApi from torch.utils.data import DataLoader from torchmetrics.detection.mean_ap import MeanAveragePrecision from tqdm import tqdm...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `total_batch_size`

Occurrences: 2

Context: ...--------------------------------------------      total_batch_size = args.per_device_train_batch_size * accelerator....

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `total_loss`

Occurrences: 3

Context: ...rain()         if args.with_tracking:             total_loss = 0         if args.resume_from_checkpoint and ep...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `tqdm`

Occurrences: 4

Context: ...etection.mean_ap import MeanAveragePrecision from tqdm import tqdm  import transformers from transformer...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `train_augment_and_transform`

Occurrences: 2

Context: ...---------------------------------------------     train_augment_and_transform = A.Compose(         [             A.HorizontalFl...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `train_dataloader`

Occurrences: 10

Context: ...True,         "collate_fn": collate_fn,     }     train_dataloader = DataLoader(         dataset["train"], shuffle=T...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `train_loss`

Occurrences: 1

Context: ...rator.log(                 {                     "train_loss": total_loss.item() / len(train_dataloader),     ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `train_transform_batch`

Occurrences: 2

Context: ...ctions for batch and apply for dataset splits     train_transform_batch = partial(         augment_and_transform_batch, t...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `training_args`

Occurrences: 1

Context: ...ator) -> None:     """Setup logging according to `training_args`."""      logging.basicConfig(         format="%(...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `training_difference`

Occurrences: 4

Context: ...      # Extract `epoch_{i}` or `step_{i}`         training_difference = os.path.splitext(path)[0]          if "epoch" i...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `transformers`

Occurrences: 10

Context: ...sions and  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `transformers.image_processing_utils`

Occurrences: 1

Context: ...ion,     SchedulerType,     get_scheduler, ) from transformers.image_processing_utils import BatchFeature from transformers.utils impor...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `transformers.utils`

Occurrences: 4

Context: ...s.image_processing_utils import BatchFeature from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   logger = logging.getLogg...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `trust_remote_code`

Occurrences: 3

Context: ...-mini",     )     parser.add_argument(         "--trust_remote_code",         action="store_true",         help=(    ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ools import partial from pathlib import Path from typing import Any  import albumentations as A import dat...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `unique_semantic_id_instance_id_pairs`

Occurrences: 2

Context: ...e mapping from instance id to semantic id         unique_semantic_id_instance_id_pairs = np.unique(aug_semantic_and_instance_masks.resha...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `unwrap_model`

Occurrences: 3

Context: ...                    unwrapped_model = accelerator.unwrap_model(model)                         unwrapped_model.sa...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `unwrapped_model`

Occurrences: 6

Context: ...rator.wait_for_everyone()                         unwrapped_model = accelerator.unwrap_model(model)                ...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `upload_folder`

Occurrences: 3

Context: ...(args.output_dir)                             api.upload_folder(                                 repo_id=repo_id,...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `valid_dataloader`

Occurrences: 5

Context: ...in_batch_size, **dataloader_common_args     )     valid_dataloader = DataLoader(         dataset["validation"], shuf...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `validation_transform`

Occurrences: 2

Context: ...A.HueSaturationValue(p=0.1),         ],     )     validation_transform = A.Compose(         [A.NoOp()],     )      # Mak...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `validation_transform_batch`

Occurrences: 2

Context: ...nsform, image_processor=image_processor     )     validation_transform_batch = partial(         augment_and_transform_batch, t...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `wait_for_everyone`

Occurrences: 5

Context: ...s(args.output_dir, exist_ok=True)     accelerator.wait_for_everyone()      return repo_id   def main():     args = pa...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `with_tracking`

Occurrences: 9

Context: ...lder.",     )     parser.add_argument(         "--with_tracking",         required=False,         action="store_t...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `with_transform`

Occurrences: 2

Context: ...st():         dataset["train"] = dataset["train"].with_transform(train_transform_batch)         dataset["validatio...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

### `zero_grad`

Occurrences: 1

Context: ...    lr_scheduler.step()                 optimizer.zero_grad()              # Checks if the accelerator has pe...

[View in documentation](run_instance_segmentation_no_trainer.py_docs.md)

