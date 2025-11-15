# Keywords: run_object_detection_no_trainer.py

**File**: `examples/pytorch/object-detection/run_object_detection_no_trainer.py`
**Keywords extracted**: 216

---

## Keyword Index

### `Accelerator`

Occurrences: 4

Context: ...t numpy as np import torch from accelerate import Accelerator from accelerate.logging import get_logger from ac...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ...metrics   def parse_args():     parser = argparse.ArgumentParser(description="Finetune a transformers model for ob...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...mport transformers from transformers import (     AutoConfig,     AutoImageProcessor,     AutoModelForObjectDe...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...rs from transformers import (     AutoConfig,     AutoImageProcessor,     AutoModelForObjectDetection,     SchedulerTy...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `AutoModelForObjectDetection`

Occurrences: 2

Context: ...ort (     AutoConfig,     AutoImageProcessor,     AutoModelForObjectDetection,     SchedulerType,     get_scheduler, ) from tra...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...) from transformers.image_processing_utils import BatchFeature from transformers.image_transforms import center_...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `BboxParams`

Occurrences: 2

Context: ...ionValue(p=0.1),         ],         bbox_params=A.BboxParams(format="coco", label_fields=["category"], clip=Tr...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `DataLoader`

Occurrences: 5

Context: ...ace_hub import HfApi from torch.utils.data import DataLoader from torchmetrics.detection.mean_ap import MeanAv...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ...s import load_dataset from huggingface_hub import HfApi from torch.utils.data import DataLoader from torc...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `HorizontalFlip`

Occurrences: 1

Context: ...,             A.Perspective(p=0.1),             A.HorizontalFlip(p=0.5),             A.RandomBrightnessContrast(p=...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `HueSaturationValue`

Occurrences: 1

Context: ... A.RandomBrightnessContrast(p=0.5),             A.HueSaturationValue(p=0.1),         ],         bbox_params=A.BboxPara...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `Mapping`

Occurrences: 5

Context: ...import math import os from collections.abc import Mapping from functools import partial from pathlib import...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `MeanAveragePrecision`

Occurrences: 2

Context: ...Loader from torchmetrics.detection.mean_ap import MeanAveragePrecision from tqdm.auto import tqdm  import transformers f...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `MotionBlur`

Occurrences: 1

Context: ....Blur(blur_limit=7, p=0.5),                     A.MotionBlur(blur_limit=7, p=0.5),                     A.Defoc...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `NoOp`

Occurrences: 1

Context: ...     validation_transform = A.Compose(         [A.NoOp()],         bbox_params=A.BboxParams(format="coco...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `OneOf`

Occurrences: 1

Context: ...              p=0.2,             ),             A.OneOf(                 [                     A.Blur(blu...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `Path`

Occurrences: 4

Context: ...from functools import partial from pathlib import Path from typing import Any, Union  import albumentati...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `RandomBrightnessContrast`

Occurrences: 1

Context: ...           A.HorizontalFlip(p=0.5),             A.RandomBrightnessContrast(p=0.5),             A.HueSaturationValue(p=0.1), ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `SchedulerType`

Occurrences: 2

Context: ...geProcessor,     AutoModelForObjectDetection,     SchedulerType,     get_scheduler, ) from transformers.image_pro...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `SmallestMaxSize`

Occurrences: 1

Context: ....Compose(                 [                     A.SmallestMaxSize(max_size=max_size, p=1.0),                     A....

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `TensorBoard`

Occurrences: 1

Context: ...         experiment_config = vars(args)         # TensorBoard cannot log Enums, need the raw value         expe...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ..., float, bool)):         return objects     raise ValueError(f"Unsupported type {type(objects)}")   def evalua...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `YOLO`

Occurrences: 4

Context: ...h.Tensor:     """     Convert bounding boxes from YOLO format (x_center, y_center, width, height) in ran...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `accelerate`

Occurrences: 3

Context: ...ort datasets import numpy as np import torch from accelerate import Accelerator from accelerate.logging import...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `accelerate.logging`

Occurrences: 1

Context: ...ort torch from accelerate import Accelerator from accelerate.logging import get_logger from accelerate.utils import se...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...or from accelerate.logging import get_logger from accelerate.utils import set_seed from datasets import load_dataset...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `accelerator_log_kwargs`

Occurrences: 4

Context: ...l supported trackers     # in the environment     accelerator_log_kwargs = {}      if args.with_tracking:         accelera...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `active_dataloader`

Occurrences: 3

Context: ...oader when resuming from a checkpoint             active_dataloader = accelerator.skip_first_batches(train_dataloader...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `adam_epsilon`

Occurrences: 2

Context: ...mizer",     )     parser.add_argument(         "--adam_epsilon",         type=float,         default=1e-8,      ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `add_argument`

Occurrences: 29

Context: ...mers model for object detection task")     parser.add_argument(         "--model_name_or_path",         type=str...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `albumentations`

Occurrences: 2

Context: .../github.com/huggingface/transformers.git", #     "albumentations >= 1.4.16", #     "timm", #     "datasets>=4.0", ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `alias_blur`

Occurrences: 1

Context: ....5),                     A.Defocus(radius=(1, 5), alias_blur=(0.1, 0.25), p=0.1),                 ],          ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `all_results`

Occurrences: 1

Context: ...         with open(os.path.join(args.output_dir, "all_results.json"), "w") as f:                 json.dump(metr...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `argparse`

Occurrences: 2

Context: ... for object detection with Accelerate."""  import argparse import json import logging import math import os ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `augment_and_transform_batch`

Occurrences: 4

Context: ...les/pytorch/object-detection/run_object_detection.augment_and_transform_batch def augment_and_transform_batch(     examples: Ma...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ... DataLoader(         train_dataset, shuffle=True, batch_size=args.per_device_train_batch_size, **dataloader_co...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `bbox_params`

Occurrences: 2

Context: ...  A.HueSaturationValue(p=0.1),         ],         bbox_params=A.BboxParams(format="coco", label_fields=["catego...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `blur_limit`

Occurrences: 2

Context: ...eOf(                 [                     A.Blur(blur_limit=7, p=0.5),                     A.MotionBlur(blur_...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `box_format`

Occurrences: 1

Context: ...   model.eval()     metric = MeanAveragePrecision(box_format="xyxy", class_metrics=True)      for step, batch ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `cache_dir`

Occurrences: 5

Context: ...odel.",     )     parser.add_argument(         "--cache_dir",         type=str,         help="Path to a folde...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `category_id`

Occurrences: 1

Context: ... {             "image_id": image_id,             "category_id": category,             "iscrowd": 0,            ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `center_to_corners_format`

Occurrences: 2

Context: ...Feature from transformers.image_transforms import center_to_corners_format from transformers.utils import check_min_version ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `center_x`

Occurrences: 1

Context: ...nding boxes provided in COCO format             ([center_x, center_y, width, height] in absolute coordinates...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `center_y`

Occurrences: 1

Context: ...s provided in COCO format             ([center_x, center_y, width, height] in absolute coordinates)      Ret...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ..._to_corners_format from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `checkpoint`

Occurrences: 6

Context: ...     help="If the training should continue from a checkpoint folder.",     )     parser.add_argument(         ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ...or args.resume_from_checkpoint != "":             checkpoint_path = args.resume_from_checkpoint             path = ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `checkpointing_steps`

Occurrences: 10

Context: ...     ),     )     parser.add_argument(         "--checkpointing_steps",         type=str,         default=None,        ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `class_id`

Occurrences: 2

Context: ..._class = metrics.pop("mar_100_per_class")     for class_id, class_map, class_mar in zip(classes, map_per_cla...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `class_labels`

Occurrences: 1

Context: ..., label["orig_size"])             labels = label["class_labels"]             target.append({"boxes": boxes, "lab...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `class_map`

Occurrences: 2

Context: ...etrics.pop("mar_100_per_class")     for class_id, class_map, class_mar in zip(classes, map_per_class, mar_100...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `class_mar`

Occurrences: 2

Context: ..."mar_100_per_class")     for class_id, class_map, class_mar in zip(classes, map_per_class, mar_100_per_class)...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `class_metrics`

Occurrences: 1

Context: ... metric = MeanAveragePrecision(box_format="xyxy", class_metrics=True)      for step, batch in enumerate(tqdm(data...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `class_name`

Occurrences: 3

Context: ...asses, map_per_class, mar_100_per_class):         class_name = id2label[class_id.item()]         metrics[f"map...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `classes`

Occurrences: 4

Context: ...ame format          # 1. Collect predicted boxes, classes, scores         # image_processor convert boxes f...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `collate_fn`

Occurrences: 4

Context: ...les/pytorch/object-detection/run_object_detection.collate_fn def collate_fn(batch: list[BatchFeature]) -> Mapp...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...rt json import logging import math import os from collections.abc import Mapping from functools import partial from...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `comet_ml`

Occurrences: 1

Context: ... are `"tensorboard"`,'             ' `"wandb"`, `"comet_ml"` and `"clearml"`. Use `"all"` (default) to repor...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `commit_message`

Occurrences: 3

Context: ...pi.upload_folder(                                 commit_message=f"Training in progress epoch {epoch}",           ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `common_pretrained_args`

Occurrences: 4

Context: ...--------------------------------------------      common_pretrained_args = {         "cache_dir": args.cache_dir,         ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `completed_steps`

Occurrences: 10

Context: ...isable=not accelerator.is_local_main_process)     completed_steps = 0     starting_epoch = 0      # Potentially loa...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `constant_with_warmup`

Occurrences: 1

Context: ...cosine_with_restarts", "polynomial", "constant", "constant_with_warmup"],     )     parser.add_argument(         "--num_...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `convert_bbox_yolo_to_pascal`

Occurrences: 3

Context: ...les/pytorch/object-detection/run_object_detection.convert_bbox_yolo_to_pascal def convert_bbox_yolo_to_pascal(boxes: torch.Tens...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `cosine_with_restarts`

Occurrences: 1

Context: ...e to use.",         choices=["linear", "cosine", "cosine_with_restarts", "polynomial", "constant", "constant_with_warmup...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `create_repo`

Occurrences: 1

Context: ...          api = HfApi()             repo_id = api.create_repo(repo_name, exist_ok=True, token=args.hub_token).r...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `dataloader_common_args`

Occurrences: 4

Context: ...].with_transform(validation_transform_batch)      dataloader_common_args = {         "num_workers": args.dataloader_num_wo...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `dataloader_num_workers`

Occurrences: 2

Context: ...ader.",     )     parser.add_argument(         "--dataloader_num_workers",         type=int,         default=4,         he...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `dataset_name`

Occurrences: 2

Context: ...et-50",     )     parser.add_argument(         "--dataset_name",         type=str,         help="Name of the dat...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `datasets`

Occurrences: 8

Context: ... "albumentations >= 1.4.16", #     "timm", #     "datasets>=4.0", #     "torchmetrics", #     "pycocotools",...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `device_specific`

Occurrences: 2

Context: ...ed along, set the training seed now.     # We set device_specific to True as we want different data augmentation pe...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `do_pad`

Occurrences: 1

Context: ...ze, "max_width": args.image_square_size},         do_pad=True,         pad_size={"height": args.image_squa...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...trained(         args.model_name_or_path,         do_resize=True,         size={"max_height": args.image_squa...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `end_training`

Occurrences: 1

Context: ...  accelerator.wait_for_everyone()     accelerator.end_training()   if __name__ == "__main__":     main() ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `evaluation_loop`

Occurrences: 3

Context: ...eError(f"Unsupported type {type(objects)}")   def evaluation_loop(     model: torch.nn.Module,     image_processor:...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `examples`

Occurrences: 10

Context: ...ersion("datasets>=2.0.0", "To fix: pip install -r examples/pytorch/semantic-segmentation/requirements.txt") ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `exist_ok`

Occurrences: 3

Context: ...is not None:         os.makedirs(args.output_dir, exist_ok=True)      return args   def main():     args = p...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `experiment_config`

Occurrences: 4

Context: ... main process.     if args.with_tracking:         experiment_config = vars(args)         # TensorBoard cannot log Enu...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `folder_path`

Occurrences: 3

Context: ...s epoch {epoch}",                                 folder_path=args.output_dir,                                 ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `format_image_annotations_as_coco`

Occurrences: 3

Context: ...les/pytorch/object-detection/run_object_detection.format_image_annotations_as_coco def format_image_annotations_as_coco(     image_i...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `formatted_annotation`

Occurrences: 2

Context: ..., bbox in zip(categories, areas, bboxes):         formatted_annotation = {             "image_id": image_id,            ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `formatted_annotations`

Occurrences: 2

Context: ...      # format annotations in COCO format         formatted_annotations = format_image_annotations_as_coco(             i...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ....trust_remote_code,     }     config = AutoConfig.from_pretrained(         args.model_name_or_path, label2id=label2...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `functools`

Occurrences: 1

Context: ...mport os from collections.abc import Mapping from functools import partial from pathlib import Path from typi...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `get_logger`

Occurrences: 2

Context: ...import Accelerator from accelerate.logging import get_logger from accelerate.utils import set_seed from datase...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `get_scheduler`

Occurrences: 2

Context: ...toModelForObjectDetection,     SchedulerType,     get_scheduler, ) from transformers.image_processing_utils impor...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 10

Context: ...ochs.",     )     parser.add_argument(         "--gradient_accumulation_steps",         type=int,         default=1,         he...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `hub_model_id`

Occurrences: 2

Context: ...to the Hub.")     parser.add_argument(         "--hub_model_id", type=str, help="The name of the repository to k...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `hub_token`

Occurrences: 6

Context: ...l `output_dir`."     )     parser.add_argument("--hub_token", type=str, help="The token to use to push to the...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `huggingface.co`

Occurrences: 1

Context: ...th to a pretrained model or model identifier from huggingface.co/models.",         default="facebook/detr-resnet-5...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...t set_seed from datasets import load_dataset from huggingface_hub import HfApi from torch.utils.data import DataLoa...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 3

Context: ...tion.",     )     parser.add_argument(         "--ignore_mismatched_sizes",         action="store_true",         help="Igno...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `ignore_patterns`

Occurrences: 1

Context: ...        token=args.hub_token,                     ignore_patterns=["epoch_*"],                 )      accelerator.w...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `image_id`

Occurrences: 10

Context: ...as_coco def format_image_annotations_as_coco(     image_id: str, categories: list[int], areas: list[float], ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...dulerType,     get_scheduler, ) from transformers.image_processing_utils import BatchFeature from transformers.image_trans...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `image_processor`

Occurrences: 15

Context: ... Mapping[str, Any],     transform: A.Compose,     image_processor: AutoImageProcessor,     return_pixel_mask: bool ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `image_size`

Occurrences: 5

Context: ... convert_bbox_yolo_to_pascal(boxes: torch.Tensor, image_size: tuple[int, int]) -> torch.Tensor:     """     Co...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `image_square_size`

Occurrences: 6

Context: ...aset.",     )     parser.add_argument(         "--image_square_size",         type=int,         default=1333,        ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ssing_utils import BatchFeature from transformers.image_transforms import center_to_corners_format from transformers...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `init_trackers`

Occurrences: 1

Context: ...ig["lr_scheduler_type"].value         accelerator.init_trackers("object_detection_no_trainer", experiment_config)...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `is_dir`

Occurrences: 1

Context: ...s = [f.name for f in os.scandir(os.getcwd()) if f.is_dir()]             dirs.sort(key=os.path.getctime)   ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `is_local_main_process`

Occurrences: 3

Context: ...numerate(tqdm(dataloader, disable=not accelerator.is_local_main_process)):         with torch.no_grad():             outp...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `is_main_process`

Occurrences: 10

Context: ...Handle the repository creation     if accelerator.is_main_process:         if args.push_to_hub:             # Retri...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `json`

Occurrences: 3

Context: ...ction with Accelerate."""  import argparse import json import logging import math import os from collect...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `label_fields`

Occurrences: 2

Context: ...,         bbox_params=A.BboxParams(format="coco", label_fields=["category"], clip=True, min_area=25),     )     ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `label_id`

Occurrences: 1

Context: ...ategories and prepare mappings for label_name <-> label_id     if isinstance(dataset["train"].features["obje...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `label_name`

Occurrences: 1

Context: ...# Get dataset categories and prepare mappings for label_name <-> label_id     if isinstance(dataset["train"].f...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `labels`

Occurrences: 8

Context: ... categories (list[int]): list of categories/class labels corresponding to provided bounding boxes         ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `learning_rate`

Occurrences: 2

Context: ...ders.",     )     parser.add_argument(         "--learning_rate",         type=float,         default=5e-5,      ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...lerate.utils import set_seed from datasets import load_dataset from huggingface_hub import HfApi from torch.util...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `load_state`

Occurrences: 1

Context: ...eckpoint: {checkpoint_path}")         accelerator.load_state(checkpoint_path)         # Extract `epoch_{i}` or...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `log_with`

Occurrences: 1

Context: ...gs.with_tracking:         accelerator_log_kwargs["log_with"] = args.report_to         accelerator_log_kwargs...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `logging`

Occurrences: 9

Context: ...ccelerate."""  import argparse import json import logging import math import os from collections.abc import...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `lr_scheduler`

Occurrences: 4

Context: ...poch         overrode_max_train_steps = True      lr_scheduler = get_scheduler(         name=args.lr_scheduler_t...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `lr_scheduler_type`

Occurrences: 4

Context: ...pass.",     )     parser.add_argument(         "--lr_scheduler_type",         type=SchedulerType,         default="li...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `main_process_first`

Occurrences: 1

Context: ...essor=image_processor     )      with accelerator.main_process_first():         train_dataset = dataset["train"].with_...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `main_process_only`

Occurrences: 1

Context: ...r_log_kwargs)      logger.info(accelerator.state, main_process_only=False)     if accelerator.is_local_main_process: ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `map_per_class`

Occurrences: 3

Context: ...ch class     classes = metrics.pop("classes")     map_per_class = metrics.pop("map_per_class")     mar_100_per_cl...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `math`

Occurrences: 5

Context: ...import argparse import json import logging import math import os from collections.abc import Mapping fro...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `max_height`

Occurrences: 1

Context: ...e_or_path,         do_resize=True,         size={"max_height": args.image_square_size, "max_width": args.image...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `max_size`

Occurrences: 5

Context: ...---------------------------------------------     max_size = args.image_square_size     train_augment_and_tr...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `max_train_steps`

Occurrences: 10

Context: ...to perform.")     parser.add_argument(         "--max_train_steps",         type=int,         default=None,        ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `max_width`

Occurrences: 1

Context: ...     size={"max_height": args.image_square_size, "max_width": args.image_square_size},         do_pad=True,  ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `mean_ap`

Occurrences: 1

Context: ...ata import DataLoader from torchmetrics.detection.mean_ap import MeanAveragePrecision from tqdm.auto import...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `metrics`

Occurrences: 20

Context: ...          metric.update(predictions, target)      metrics = metric.compute()      # Replace list of per cla...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `min_area`

Occurrences: 1

Context: ...mat="coco", label_fields=["category"], clip=True, min_area=25),     )     validation_transform = A.Compose( ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `model_name_or_path`

Occurrences: 4

Context: ...ection task")     parser.add_argument(         "--model_name_or_path",         type=str,         help="Path to a pretr...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `nested_to_cpu`

Occurrences: 5

Context: ...xel_mask"] for x in batch])     return data   def nested_to_cpu(objects):     """Move nested tesnors in objects t...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...rator.is_local_main_process)):         with torch.no_grad():             outputs = model(**batch)          ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `num_processes`

Occurrences: 3

Context: ..._warmup_steps=args.num_warmup_steps * accelerator.num_processes,         num_training_steps=args.max_train_steps ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `num_train_epochs`

Occurrences: 9

Context: ...damW optimizer",     )     parser.add_argument("--num_train_epochs", type=int, default=3, help="Total number of trai...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `num_training_steps`

Occurrences: 1

Context: ...warmup_steps * accelerator.num_processes,         num_training_steps=args.max_train_steps         if overrode_max_trai...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `num_update_steps_per_epoch`

Occurrences: 6

Context: ...g steps.     overrode_max_train_steps = False     num_update_steps_per_epoch = math.ceil(len(train_dataloader) / args.gradient...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `num_warmup_steps`

Occurrences: 3

Context: ...rmup"],     )     parser.add_argument(         "--num_warmup_steps", type=int, default=0, help="Number of steps for ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `num_workers`

Occurrences: 1

Context: ...m_batch)      dataloader_common_args = {         "num_workers": args.dataloader_num_workers,         "collate_f...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...import albumentations as A import datasets import numpy as np import torch from accelerate import Acceler...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `object_detection_no_trainer`

Occurrences: 1

Context: ...r_type"].value         accelerator.init_trackers("object_detection_no_trainer", experiment_config)      # ---------------------...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `orig_size`

Occurrences: 2

Context: ...nates)         image_size = torch.stack([example["orig_size"] for example in batch["labels"]], dim=0)        ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `output_dir`

Occurrences: 34

Context: ...e lr scheduler."     )     parser.add_argument("--output_dir", type=str, default=None, help="Where to store th...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `overrode_max_train_steps`

Occurrences: 4

Context: ...and math around the number of training steps.     overrode_max_train_steps = False     num_update_steps_per_epoch = math.cei...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `pad_size`

Occurrences: 1

Context: ....image_square_size},         do_pad=True,         pad_size={"height": args.image_square_size, "width": args....

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `parse_args`

Occurrences: 3

Context: ..., v in metrics.items()}      return metrics   def parse_args():     parser = argparse.ArgumentParser(descripti...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `partial`

Occurrences: 3

Context: ...lections.abc import Mapping from functools import partial from pathlib import Path from typing import Any, ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...import Mapping from functools import partial from pathlib import Path from typing import Any, Union  import...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 3

Context: ...ader.",     )     parser.add_argument(         "--per_device_eval_batch_size",         type=int,         default=8,         he...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 4

Context: ...ched.",     )     parser.add_argument(         "--per_device_train_batch_size",         type=int,         default=8,         he...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `pixel_mask`

Occurrences: 4

Context: ...    if not return_pixel_mask:         result.pop("pixel_mask", None)      return result   # Copied from exampl...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...orch.Tensor, list[Any]]]:     data = {}     data["pixel_values"] = torch.stack([x["pixel_values"] for x in batch...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ..."]], dim=0)         predictions = image_processor.post_process_object_detection(outputs, threshold=0.0, target_sizes=image_size) ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `progress_bar`

Occurrences: 4

Context: ...y show the progress bar once on each machine.     progress_bar = tqdm(range(args.max_train_steps), disable=not a...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `project_dir`

Occurrences: 1

Context: ... = args.report_to         accelerator_log_kwargs["project_dir"] = args.output_dir      accelerator = Accelerato...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `push_to_hub`

Occurrences: 7

Context: ...producible training.")     parser.add_argument("--push_to_hub", action="store_true", help="Whether or not to pu...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `repo_id`

Occurrences: 9

Context: ...ute().name             # Create repo and retrieve repo_id             api = HfApi()             repo_id = a...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `repo_name`

Occurrences: 5

Context: ...args.push_to_hub:             # Retrieve of infer repo_name             repo_name = args.hub_model_id        ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `repo_type`

Occurrences: 3

Context: ... repo_id=repo_id,                                 repo_type="model",                                 token=ar...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `report_to`

Occurrences: 2

Context: ...ging.",     )     parser.add_argument(         "--report_to",         type=str,         default="all",       ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   # Will error if the minimal version of Transfor...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 7

Context: ...poch.",     )     parser.add_argument(         "--resume_from_checkpoint",         type=str,         default=None,        ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `resume_step`

Occurrences: 7

Context: ...difference.replace("epoch_", "")) + 1             resume_step = None             completed_steps = starting_epo...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `return_pixel_mask`

Occurrences: 2

Context: ...ose,     image_processor: AutoImageProcessor,     return_pixel_mask: bool = False, ) -> BatchFeature:     """Apply au...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...processor(images=images, annotations=annotations, return_tensors="pt")      if not return_pixel_mask:         resu...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `run_object_detection`

Occurrences: 4

Context: ...  # Copied from examples/pytorch/object-detection/run_object_detection.format_image_annotations_as_coco def format_image...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `save_function`

Occurrences: 3

Context: ...ator.is_main_process,                             save_function=accelerator.save,                         )      ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `save_pretrained`

Occurrences: 6

Context: ...el(model)                         unwrapped_model.save_pretrained(                             args.output_dir,    ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `save_state`

Occurrences: 2

Context: ..._dir, output_dir)                     accelerator.save_state(output_dir)                      if args.push_to_...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...ng import get_logger from accelerate.utils import set_seed from datasets import load_dataset from huggingfac...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `set_verbosity_error`

Occurrences: 2

Context: ...y_info()     else:         datasets.utils.logging.set_verbosity_error()         transformers.utils.logging.set_verbosit...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...sity_warning()         transformers.utils.logging.set_verbosity_info()     else:         datasets.utils.logging.set_ve...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `set_verbosity_warning`

Occurrences: 1

Context: ...ocal_main_process:         datasets.utils.logging.set_verbosity_warning()         transformers.utils.logging.set_verbosit...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `skip_first_batches`

Occurrences: 1

Context: ...point             active_dataloader = accelerator.skip_first_batches(train_dataloader, resume_step)         else:     ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `starting_epoch`

Occurrences: 7

Context: ...s_local_main_process)     completed_steps = 0     starting_epoch = 0      # Potentially load in the weights and st...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `store_true`

Occurrences: 4

Context: ...     "--ignore_mismatched_sizes",         action="store_true",         help="Ignore mismatched sizes between t...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `sync_gradients`

Occurrences: 2

Context: ...step behind the scenes             if accelerator.sync_gradients:                 progress_bar.update(1)          ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `target_sizes`

Occurrences: 1

Context: ..._process_object_detection(outputs, threshold=0.0, target_sizes=image_size)         predictions = nested_to_cpu(p...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `test_dataloader`

Occurrences: 4

Context: ...al_batch_size, **dataloader_common_args     )     test_dataloader = DataLoader(         test_dataset, shuffle=False...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `test_dataset`

Occurrences: 2

Context: ...ith_transform(validation_transform_batch)         test_dataset = dataset["test"].with_transform(validation_trans...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `torch`

Occurrences: 15

Context: ...ns as A import datasets import numpy as np import torch from accelerate import Accelerator from accelerat...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...ad_dataset from huggingface_hub import HfApi from torch.utils.data import DataLoader from torchmetrics.detection.mea...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `torchmetrics.detection.mean_ap`

Occurrences: 1

Context: ...fApi from torch.utils.data import DataLoader from torchmetrics.detection.mean_ap import MeanAveragePrecision from tqdm.auto import...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `total_batch_size`

Occurrences: 2

Context: ...--------------------------------------------      total_batch_size = args.per_device_train_batch_size * accelerator....

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `total_loss`

Occurrences: 3

Context: ...rain()         if args.with_tracking:             total_loss = 0         if args.resume_from_checkpoint and ep...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `tqdm`

Occurrences: 4

Context: ...etection.mean_ap import MeanAveragePrecision from tqdm.auto import tqdm  import transformers from transf...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `tqdm.auto`

Occurrences: 1

Context: ...etection.mean_ap import MeanAveragePrecision from tqdm.auto import tqdm  import transformers from transformer...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `train_augment_and_transform`

Occurrences: 2

Context: ...-------     max_size = args.image_square_size     train_augment_and_transform = A.Compose(         [             A.Compose(    ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `train_dataloader`

Occurrences: 10

Context: ...kers,         "collate_fn": collate_fn,     }     train_dataloader = DataLoader(         train_dataset, shuffle=True...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `train_dataset`

Occurrences: 3

Context: ...   with accelerator.main_process_first():         train_dataset = dataset["train"].with_transform(train_transform...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `train_loss`

Occurrences: 1

Context: ...rator.log(                 {                     "train_loss": total_loss.item() / len(train_dataloader),     ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `train_test_split`

Occurrences: 1

Context: ...val_split > 0.0:         split = dataset["train"].train_test_split(args.train_val_split, seed=args.seed)         dat...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `train_transform_batch`

Occurrences: 2

Context: ...ctions for batch and apply for dataset splits     train_transform_batch = partial(         augment_and_transform_batch, t...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `train_val_split`

Occurrences: 6

Context: ...ppe-5",     )     parser.add_argument(         "--train_val_split",         type=float,         default=0.15,      ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `training_difference`

Occurrences: 4

Context: ...      # Extract `epoch_{i}` or `step_{i}`         training_difference = os.path.splitext(path)[0]          if "epoch" i...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `transformers`

Occurrences: 11

Context: ... License.  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `transformers.image_processing_utils`

Occurrences: 1

Context: ...ion,     SchedulerType,     get_scheduler, ) from transformers.image_processing_utils import BatchFeature from transformers.image_trans...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `transformers.image_transforms`

Occurrences: 1

Context: ...s.image_processing_utils import BatchFeature from transformers.image_transforms import center_to_corners_format from transformers...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `transformers.utils`

Occurrences: 4

Context: ...e_transforms import center_to_corners_format from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   # Will error if the mini...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `trust_remote_code`

Occurrences: 5

Context: ... Model Hub.")     parser.add_argument(         "--trust_remote_code",         action="store_true",         help=(    ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ools import partial from pathlib import Path from typing import Any, Union  import albumentations as A imp...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `unwrap_model`

Occurrences: 3

Context: ...                    unwrapped_model = accelerator.unwrap_model(model)                         unwrapped_model.sa...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `unwrapped_model`

Occurrences: 6

Context: ...rator.wait_for_everyone()                         unwrapped_model = accelerator.unwrap_model(model)                ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `upload_folder`

Occurrences: 3

Context: ...(args.output_dir)                             api.upload_folder(                                 commit_message=f...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `use_fast`

Occurrences: 3

Context: ...uare.",     )     parser.add_argument(         "--use_fast",         type=bool,         default=True,       ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `valid_dataloader`

Occurrences: 4

Context: ...in_batch_size, **dataloader_common_args     )     valid_dataloader = DataLoader(         valid_dataset, shuffle=Fals...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `valid_dataset`

Occurrences: 2

Context: ...n"].with_transform(train_transform_batch)         valid_dataset = dataset["validation"].with_transform(validation...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `validation_transform`

Occurrences: 2

Context: ...=["category"], clip=True, min_area=25),     )     validation_transform = A.Compose(         [A.NoOp()],         bbox_par...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `validation_transform_batch`

Occurrences: 3

Context: ...nsform, image_processor=image_processor     )     validation_transform_batch = partial(         augment_and_transform_batch, t...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `wait_for_everyone`

Occurrences: 5

Context: ...s(args.output_dir, exist_ok=True)     accelerator.wait_for_everyone()      # Load dataset     # In distributed traini...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `with_tracking`

Occurrences: 9

Context: ...lder.",     )     parser.add_argument(         "--with_tracking",         required=False,         action="store_t...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `with_transform`

Occurrences: 3

Context: ...first():         train_dataset = dataset["train"].with_transform(train_transform_batch)         valid_dataset = da...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `x_center`

Occurrences: 1

Context: ... """     Convert bounding boxes from YOLO format (x_center, y_center, width, height) in range [0, 1]     to ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `x_max`

Occurrences: 3

Context: ...ge [0, 1]     to Pascal VOC format (x_min, y_min, x_max, y_max) in absolute coordinates.      Args:      ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `x_min`

Occurrences: 3

Context: ...height) in range [0, 1]     to Pascal VOC format (x_min, y_min, x_max, y_max) in absolute coordinates.   ...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `y_center`

Occurrences: 1

Context: ...onvert bounding boxes from YOLO format (x_center, y_center, width, height) in range [0, 1]     to Pascal VOC...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `y_max`

Occurrences: 3

Context: ...1]     to Pascal VOC format (x_min, y_min, x_max, y_max) in absolute coordinates.      Args:         boxe...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `y_min`

Occurrences: 3

Context: ... in range [0, 1]     to Pascal VOC format (x_min, y_min, x_max, y_max) in absolute coordinates.      Args...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

### `zero_grad`

Occurrences: 1

Context: ...    lr_scheduler.step()                 optimizer.zero_grad()              # Checks if the accelerator has pe...

[View in documentation](run_object_detection_no_trainer.py_docs.md)

