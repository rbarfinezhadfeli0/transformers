# Keywords: run_object_detection.py

**File**: `examples/pytorch/object-detection/run_object_detection.py`
**Keywords extracted**: 173

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...mport transformers from transformers import (     AutoConfig,     AutoImageProcessor,     AutoModelForObjectDe...

[View in documentation](run_object_detection.py_docs.md)

### `AutoImageProcessor`

Occurrences: 4

Context: ...rs from transformers import (     AutoConfig,     AutoImageProcessor,     AutoModelForObjectDetection,     HfArgumentP...

[View in documentation](run_object_detection.py_docs.md)

### `AutoModelForObjectDetection`

Occurrences: 3

Context: ..."Finetuning any 🤗 Transformers model supported by AutoModelForObjectDetection for object detection leveraging the Trainer API."...

[View in documentation](run_object_detection.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...) from transformers.image_processing_utils import BatchFeature from transformers.image_transforms import center_...

[View in documentation](run_object_detection.py_docs.md)

### `BboxParams`

Occurrences: 2

Context: ...ionValue(p=0.1),         ],         bbox_params=A.BboxParams(format="coco", label_fields=["category"], clip=Tr...

[View in documentation](run_object_detection.py_docs.md)

### `DataTrainingArguments`

Occurrences: 2

Context: ...s.items()}      return metrics   @dataclass class DataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](run_object_detection.py_docs.md)

### `EvalPrediction`

Occurrences: 3

Context: ...o_corners_format from transformers.trainer import EvalPrediction from transformers.utils import check_min_version ...

[View in documentation](run_object_detection.py_docs.md)

### `HfArgumentParser`

Occurrences: 3

Context: ...geProcessor,     AutoModelForObjectDetection,     HfArgumentParser,     Trainer,     TrainingArguments, ) from trans...

[View in documentation](run_object_detection.py_docs.md)

### `HorizontalFlip`

Occurrences: 1

Context: ...,             A.Perspective(p=0.1),             A.HorizontalFlip(p=0.5),             A.RandomBrightnessContrast(p=...

[View in documentation](run_object_detection.py_docs.md)

### `HueSaturationValue`

Occurrences: 1

Context: ... A.RandomBrightnessContrast(p=0.5),             A.HueSaturationValue(p=0.1),         ],         bbox_params=A.BboxPara...

[View in documentation](run_object_detection.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_object_detection.py_docs.md)

### `Mapping`

Occurrences: 7

Context: ... import os import sys from collections.abc import Mapping from dataclasses import dataclass, field from fun...

[View in documentation](run_object_detection.py_docs.md)

### `MeanAveragePrecision`

Occurrences: 2

Context: ...ataset from torchmetrics.detection.mean_ap import MeanAveragePrecision  import transformers from transformers import (  ...

[View in documentation](run_object_detection.py_docs.md)

### `ModelArguments`

Occurrences: 2

Context: ...ed for a given model."},     )   @dataclass class ModelArguments:     """     Arguments pertaining to which model/...

[View in documentation](run_object_detection.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...t-detection/requirements.txt")   @dataclass class ModelOutput:     logits: torch.Tensor     pred_boxes: torch.T...

[View in documentation](run_object_detection.py_docs.md)

### `MotionBlur`

Occurrences: 1

Context: ....Blur(blur_limit=7, p=0.5),                     A.MotionBlur(blur_limit=7, p=0.5),                     A.Defoc...

[View in documentation](run_object_detection.py_docs.md)

### `NoOp`

Occurrences: 1

Context: ...     validation_transform = A.Compose(         [A.NoOp()],         bbox_params=A.BboxParams(format="coco...

[View in documentation](run_object_detection.py_docs.md)

### `OneOf`

Occurrences: 1

Context: ...              p=0.2,             ),             A.OneOf(                 [                     A.Blur(blu...

[View in documentation](run_object_detection.py_docs.md)

### `RandomBrightnessContrast`

Occurrences: 1

Context: ...           A.HorizontalFlip(p=0.5),             A.RandomBrightnessContrast(p=0.5),             A.HueSaturationValue(p=0.1), ...

[View in documentation](run_object_detection.py_docs.md)

### `SmallestMaxSize`

Occurrences: 1

Context: ....Compose(                 [                     A.SmallestMaxSize(max_size=max_size, p=1.0),                     A....

[View in documentation](run_object_detection.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )      if training_args.should_...

[View in documentation](run_object_detection.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...Detection,     HfArgumentParser,     Trainer,     TrainingArguments, ) from transformers.image_processing_utils impor...

[View in documentation](run_object_detection.py_docs.md)

### `YOLO`

Occurrences: 4

Context: ...h.Tensor:     """     Convert bounding boxes from YOLO format (x_center, y_center, width, height) in ran...

[View in documentation](run_object_detection.py_docs.md)

### `albumentations`

Occurrences: 2

Context: .../github.com/huggingface/transformers.git", #     "albumentations >= 1.4.16", #     "timm", #     "datasets>=4.0", ...

[View in documentation](run_object_detection.py_docs.md)

### `alias_blur`

Occurrences: 1

Context: ....5),                     A.Defocus(radius=(1, 5), alias_blur=(0.1, 0.25), p=0.1),                 ],          ...

[View in documentation](run_object_detection.py_docs.md)

### `augment_and_transform_batch`

Occurrences: 3

Context: ... height, width, height]])      return boxes   def augment_and_transform_batch(     examples: Mapping[str, Any],     transform: ...

[View in documentation](run_object_detection.py_docs.md)

### `batch_boxes`

Occurrences: 2

Context: ...(predictions, image_sizes):         batch_logits, batch_boxes = batch[1], batch[2]         output = ModelOutput...

[View in documentation](run_object_detection.py_docs.md)

### `batch_image_sizes`

Occurrences: 2

Context: ...need them for predictions post processing         batch_image_sizes = torch.tensor([x["orig_size"] for x in batch])  ...

[View in documentation](run_object_detection.py_docs.md)

### `batch_logits`

Occurrences: 2

Context: ...t_sizes in zip(predictions, image_sizes):         batch_logits, batch_boxes = batch[1], batch[2]         output ...

[View in documentation](run_object_detection.py_docs.md)

### `bbox_params`

Occurrences: 2

Context: ...  A.HueSaturationValue(p=0.1),         ],         bbox_params=A.BboxParams(format="coco", label_fields=["catego...

[View in documentation](run_object_detection.py_docs.md)

### `blur_limit`

Occurrences: 2

Context: ...eOf(                 [                     A.Blur(blur_limit=7, p=0.5),                     A.MotionBlur(blur_...

[View in documentation](run_object_detection.py_docs.md)

### `box_format`

Occurrences: 1

Context: ...Compute metrics     metric = MeanAveragePrecision(box_format="xyxy", class_metrics=True)     metric.update(pos...

[View in documentation](run_object_detection.py_docs.md)

### `cache_dir`

Occurrences: 5

Context: ...or path if not the same as model_name"}     )     cache_dir: Optional[str] = field(         default=None, met...

[View in documentation](run_object_detection.py_docs.md)

### `category_id`

Occurrences: 1

Context: ... {             "image_id": image_id,             "category_id": category,             "iscrowd": 0,            ...

[View in documentation](run_object_detection.py_docs.md)

### `center_to_corners_format`

Occurrences: 2

Context: ...Feature from transformers.image_transforms import center_to_corners_format from transformers.trainer import EvalPrediction f...

[View in documentation](run_object_detection.py_docs.md)

### `center_x`

Occurrences: 1

Context: ...nding boxes provided in COCO format             ([center_x, center_y, width, height] in absolute coordinates...

[View in documentation](run_object_detection.py_docs.md)

### `center_y`

Occurrences: 1

Context: ...s provided in COCO format             ([center_x, center_y, width, height] in absolute coordinates)      Ret...

[View in documentation](run_object_detection.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...ort EvalPrediction from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_object_detection.py_docs.md)

### `class`

Occurrences: 9

Context: .../object-detection/requirements.txt")   @dataclass class ModelOutput:     logits: torch.Tensor     pred_bo...

[View in documentation](run_object_detection.py_docs.md)

### `class_id`

Occurrences: 3

Context: ..._class = metrics.pop("mar_100_per_class")     for class_id, class_map, class_mar in zip(classes, map_per_cla...

[View in documentation](run_object_detection.py_docs.md)

### `class_labels`

Occurrences: 1

Context: ...)             labels = torch.tensor(image_target["class_labels"])             post_processed_targets.append({"bo...

[View in documentation](run_object_detection.py_docs.md)

### `class_map`

Occurrences: 2

Context: ...etrics.pop("mar_100_per_class")     for class_id, class_map, class_mar in zip(classes, map_per_class, mar_100...

[View in documentation](run_object_detection.py_docs.md)

### `class_mar`

Occurrences: 2

Context: ..."mar_100_per_class")     for class_id, class_map, class_mar in zip(classes, map_per_class, mar_100_per_class)...

[View in documentation](run_object_detection.py_docs.md)

### `class_metrics`

Occurrences: 1

Context: ... metric = MeanAveragePrecision(box_format="xyxy", class_metrics=True)     metric.update(post_processed_prediction...

[View in documentation](run_object_detection.py_docs.md)

### `class_name`

Occurrences: 3

Context: ...asses, map_per_class, mar_100_per_class):         class_name = id2label[class_id.item()] if id2label is not No...

[View in documentation](run_object_detection.py_docs.md)

### `classes`

Occurrences: 3

Context: ...s metrics with separate metric for each class     classes = metrics.pop("classes")     map_per_class = metr...

[View in documentation](run_object_detection.py_docs.md)

### `collate_fn`

Occurrences: 2

Context: ....pop("pixel_mask", None)      return result   def collate_fn(batch: list[BatchFeature]) -> Mapping[str, Union[...

[View in documentation](run_object_detection.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...API."""  import logging import os import sys from collections.abc import Mapping from dataclasses import dataclass,...

[View in documentation](run_object_detection.py_docs.md)

### `common_pretrained_args`

Occurrences: 4

Context: ...--------------------------------------------      common_pretrained_args = {         "cache_dir": model_args.cache_dir,   ...

[View in documentation](run_object_detection.py_docs.md)

### `compute_metrics`

Occurrences: 3

Context: ...in batch])     return data   @torch.no_grad() def compute_metrics(     evaluation_results: EvalPrediction,     imag...

[View in documentation](run_object_detection.py_docs.md)

### `config_name`

Occurrences: 2

Context: ...dentifier from huggingface.co/models"},     )     config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_object_detection.py_docs.md)

### `convert_bbox_yolo_to_pascal`

Occurrences: 2

Context: ...,         "annotations": annotations,     }   def convert_bbox_yolo_to_pascal(boxes: torch.Tensor, image_size: tuple[int, int])...

[View in documentation](run_object_detection.py_docs.md)

### `create_model_card`

Occurrences: 1

Context: ...r.push_to_hub(**kwargs)     else:         trainer.create_model_card(**kwargs)   if __name__ == "__main__":     main()...

[View in documentation](run_object_detection.py_docs.md)

### `data_args`

Occurrences: 15

Context: ...arse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_file(json_file...

[View in documentation](run_object_detection.py_docs.md)

### `data_collator`

Occurrences: 1

Context: ...        processing_class=image_processor,         data_collator=collate_fn,         compute_metrics=eval_compute_...

[View in documentation](run_object_detection.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...ctions.abc import Mapping from dataclasses import dataclass, field from functools import partial from typing ...

[View in documentation](run_object_detection.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...port sys from collections.abc import Mapping from dataclasses import dataclass, field from functools import par...

[View in documentation](run_object_detection.py_docs.md)

### `dataset_config_name`

Occurrences: 1

Context: ...dataset hosted on the hub)."         },     )     dataset_config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_object_detection.py_docs.md)

### `dataset_name`

Occurrences: 3

Context: ...pecify     them on the command line.     """      dataset_name: str = field(         default="cppe-5",         m...

[View in documentation](run_object_detection.py_docs.md)

### `datasets`

Occurrences: 6

Context: ... "albumentations >= 1.4.16", #     "timm", #     "datasets>=4.0", #     "torchmetrics", #     "pycocotools",...

[View in documentation](run_object_detection.py_docs.md)

### `do_eval`

Occurrences: 2

Context: ...al_dataset=dataset["validation"] if training_args.do_eval else None,         processing_class=image_process...

[View in documentation](run_object_detection.py_docs.md)

### `do_pad`

Occurrences: 1

Context: ...max_width": data_args.image_square_size},         do_pad=True,         pad_size={"height": data_args.image...

[View in documentation](run_object_detection.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...or_name or model_args.model_name_or_path,         do_resize=True,         size={"max_height": data_args.image...

[View in documentation](run_object_detection.py_docs.md)

### `do_train`

Occurrences: 2

Context: ...  train_dataset=dataset["train"] if training_args.do_train else None,         eval_dataset=dataset["validati...

[View in documentation](run_object_detection.py_docs.md)

### `enable_default_handler`

Occurrences: 1

Context: ...rbosity(log_level)     transformers.utils.logging.enable_default_handler()     transformers.utils.logging.enable_explicit_...

[View in documentation](run_object_detection.py_docs.md)

### `enable_explicit_format`

Occurrences: 1

Context: ..._default_handler()     transformers.utils.logging.enable_explicit_format()      # Log on each process the small summary:  ...

[View in documentation](run_object_detection.py_docs.md)

### `eval_compute_metrics_fn`

Occurrences: 2

Context: ...--------------------------------------------      eval_compute_metrics_fn = partial(         compute_metrics, image_process...

[View in documentation](run_object_detection.py_docs.md)

### `eval_dataset`

Occurrences: 2

Context: ...in"] if training_args.do_train else None,         eval_dataset=dataset["validation"] if training_args.do_eval el...

[View in documentation](run_object_detection.py_docs.md)

### `evaluation_results`

Occurrences: 4

Context: ... data   @torch.no_grad() def compute_metrics(     evaluation_results: EvalPrediction,     image_processor: AutoImagePr...

[View in documentation](run_object_detection.py_docs.md)

### `finetuned_from`

Occurrences: 1

Context: ... (optionally) push to hub     kwargs = {         "finetuned_from": model_args.model_name_or_path,         "dataset...

[View in documentation](run_object_detection.py_docs.md)

### `format_image_annotations_as_coco`

Occurrences: 2

Context: ...: torch.Tensor     pred_boxes: torch.Tensor   def format_image_annotations_as_coco(     image_id: str, categories: list[int], areas:...

[View in documentation](run_object_detection.py_docs.md)

### `formatted_annotation`

Occurrences: 2

Context: ..., bbox in zip(categories, areas, bboxes):         formatted_annotation = {             "image_id": image_id,            ...

[View in documentation](run_object_detection.py_docs.md)

### `formatted_annotations`

Occurrences: 2

Context: ...      # format annotations in COCO format         formatted_annotations = format_image_annotations_as_coco(             i...

[View in documentation](run_object_detection.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ....trust_remote_code,     }     config = AutoConfig.from_pretrained(         model_args.config_name or model_args.mod...

[View in documentation](run_object_detection.py_docs.md)

### `functools`

Occurrences: 1

Context: ...ing from dataclasses import dataclass, field from functools import partial from typing import Any, Optional, ...

[View in documentation](run_object_detection.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...t_verbosity_info()      log_level = training_args.get_process_log_level()     logger.setLevel(log_level)     transformers...

[View in documentation](run_object_detection.py_docs.md)

### `huggingface.co`

Occurrences: 1

Context: ...Path to pretrained model or model identifier from huggingface.co/models"},     )     config_name: Optional[str] = ...

[View in documentation](run_object_detection.py_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 3

Context: ...lp": "Name or path of preprocessor config."})     ignore_mismatched_sizes: bool = field(         default=False,         met...

[View in documentation](run_object_detection.py_docs.md)

### `image_id`

Occurrences: 10

Context: ...ensor   def format_image_annotations_as_coco(     image_id: str, categories: list[int], areas: list[float], ...

[View in documentation](run_object_detection.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ainer,     TrainingArguments, ) from transformers.image_processing_utils import BatchFeature from transformers.image_trans...

[View in documentation](run_object_detection.py_docs.md)

### `image_processor`

Occurrences: 13

Context: ... Mapping[str, Any],     transform: A.Compose,     image_processor: AutoImageProcessor,     return_pixel_mask: bool ...

[View in documentation](run_object_detection.py_docs.md)

### `image_processor_name`

Occurrences: 2

Context: ...branch name, tag name or commit id)."},     )     image_processor_name: str = field(default=None, metadata={"help": "Nam...

[View in documentation](run_object_detection.py_docs.md)

### `image_size`

Occurrences: 3

Context: ... convert_bbox_yolo_to_pascal(boxes: torch.Tensor, image_size: tuple[int, int]) -> torch.Tensor:     """     Co...

[View in documentation](run_object_detection.py_docs.md)

### `image_sizes`

Occurrences: 3

Context: ...naries with keys "boxes", "scores", "labels"      image_sizes = []     post_processed_targets = []     post_pro...

[View in documentation](run_object_detection.py_docs.md)

### `image_square_size`

Occurrences: 6

Context: ...to split off of train for validation."}     )     image_square_size: Optional[int] = field(         default=600,     ...

[View in documentation](run_object_detection.py_docs.md)

### `image_target`

Occurrences: 4

Context: ...C format (x_min, y_min, x_max, y_max)         for image_target in batch:             boxes = torch.tensor(image_...

[View in documentation](run_object_detection.py_docs.md)

### `image_transforms`

Occurrences: 1

Context: ...ssing_utils import BatchFeature from transformers.image_transforms import center_to_corners_format from transformers...

[View in documentation](run_object_detection.py_docs.md)

### `into`

Occurrences: 1

Context: ...  Using `HfArgumentParser` we can turn this class into argparse arguments to be able to specify     them...

[View in documentation](run_object_detection.py_docs.md)

### `json_file`

Occurrences: 1

Context: ...data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:         m...

[View in documentation](run_object_detection.py_docs.md)

### `label_fields`

Occurrences: 2

Context: ...,         bbox_params=A.BboxParams(format="coco", label_fields=["category"], clip=True, min_area=25),     )     ...

[View in documentation](run_object_detection.py_docs.md)

### `label_id`

Occurrences: 1

Context: ...ategories and prepare mappings for label_name <-> label_id     if isinstance(dataset["train"].features["obje...

[View in documentation](run_object_detection.py_docs.md)

### `label_ids`

Occurrences: 1

Context: ...valuation_results.predictions, evaluation_results.label_ids      # For metric computation we need to provide:...

[View in documentation](run_object_detection.py_docs.md)

### `label_name`

Occurrences: 1

Context: ...# Get dataset categories and prepare mappings for label_name <-> label_id     if isinstance(dataset["train"].f...

[View in documentation](run_object_detection.py_docs.md)

### `labels`

Occurrences: 10

Context: ... categories (list[int]): list of categories/class labels corresponding to provided bounding boxes         ...

[View in documentation](run_object_detection.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...ort numpy as np import torch from datasets import load_dataset from torchmetrics.detection.mean_ap import MeanAv...

[View in documentation](run_object_detection.py_docs.md)

### `local_process_index`

Occurrences: 1

Context: ...r.warning(         f"Process rank: {training_args.local_process_index}, device: {training_args.device}, n_gpu: {trainin...

[View in documentation](run_object_detection.py_docs.md)

### `log_level`

Occurrences: 4

Context: ...hould_log:         # The default of training_args.log_level is passive, so we set log level at info here to h...

[View in documentation](run_object_detection.py_docs.md)

### `log_metrics`

Occurrences: 2

Context: ...int)         trainer.save_model()         trainer.log_metrics("train", train_result.metrics)         trainer.sa...

[View in documentation](run_object_detection.py_docs.md)

### `logging`

Occurrences: 9

Context: ... detection leveraging the Trainer API."""  import logging import os import sys from collections.abc import ...

[View in documentation](run_object_detection.py_docs.md)

### `map_per_class`

Occurrences: 3

Context: ...ch class     classes = metrics.pop("classes")     map_per_class = metrics.pop("map_per_class")     mar_100_per_cl...

[View in documentation](run_object_detection.py_docs.md)

### `max_eval_samples`

Occurrences: 1

Context: ...value if set."             )         },     )     max_eval_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_object_detection.py_docs.md)

### `max_height`

Occurrences: 1

Context: ...e_or_path,         do_resize=True,         size={"max_height": data_args.image_square_size, "max_width": data_...

[View in documentation](run_object_detection.py_docs.md)

### `max_size`

Occurrences: 5

Context: ...---------------------------------------------     max_size = data_args.image_square_size     train_augment_a...

[View in documentation](run_object_detection.py_docs.md)

### `max_train_samples`

Occurrences: 1

Context: ...then image will be padded to square."},     )     max_train_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_object_detection.py_docs.md)

### `max_width`

Occurrences: 1

Context: ...size={"max_height": data_args.image_square_size, "max_width": data_args.image_square_size},         do_pad=Tr...

[View in documentation](run_object_detection.py_docs.md)

### `mean_ap`

Occurrences: 1

Context: ...s import load_dataset from torchmetrics.detection.mean_ap import MeanAveragePrecision  import transformers ...

[View in documentation](run_object_detection.py_docs.md)

### `metric_key_prefix`

Occurrences: 1

Context: ... = trainer.evaluate(eval_dataset=dataset["test"], metric_key_prefix="test")         trainer.log_metrics("test", metri...

[View in documentation](run_object_detection.py_docs.md)

### `metric_name`

Occurrences: 1

Context: ...ng[str, float]: Metrics in a form of dictionary {<metric_name>: <metric_value>}     """      predictions, targe...

[View in documentation](run_object_detection.py_docs.md)

### `metric_value`

Occurrences: 1

Context: ... Metrics in a form of dictionary {<metric_name>: <metric_value>}     """      predictions, targets = evaluation_...

[View in documentation](run_object_detection.py_docs.md)

### `metrics`

Occurrences: 16

Context: ...ions.extend(post_processed_output)      # Compute metrics     metric = MeanAveragePrecision(box_format="xyx...

[View in documentation](run_object_detection.py_docs.md)

### `min_area`

Occurrences: 1

Context: ...mat="coco", label_fields=["category"], clip=True, min_area=25),     )     validation_transform = A.Compose( ...

[View in documentation](run_object_detection.py_docs.md)

### `model_args`

Occurrences: 15

Context: ...   # let's parse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_fil...

[View in documentation](run_object_detection.py_docs.md)

### `model_name`

Occurrences: 1

Context: ...Pretrained config name or path if not the same as model_name"}     )     cache_dir: Optional[str] = field(    ...

[View in documentation](run_object_detection.py_docs.md)

### `model_name_or_path`

Occurrences: 5

Context: ...izer we are going to fine-tune from.     """      model_name_or_path: str = field(         default="facebook/detr-resn...

[View in documentation](run_object_detection.py_docs.md)

### `model_revision`

Occurrences: 2

Context: ... pretrained models downloaded from s3"}     )     model_revision: str = field(         default="main",         met...

[View in documentation](run_object_detection.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}, "         + f"distributed...

[View in documentation](run_object_detection.py_docs.md)

### `name`

Occurrences: 6

Context: ...[dict], optional): Mapping from class id to class name. Defaults to None.      Returns:         Mapping[...

[View in documentation](run_object_detection.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ..._mask"] for x in batch])     return data   @torch.no_grad() def compute_metrics(     evaluation_results: Ev...

[View in documentation](run_object_detection.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...ptional, Union  import albumentations as A import numpy as np import torch from datasets import load_data...

[View in documentation](run_object_detection.py_docs.md)

### `orig_size`

Occurrences: 2

Context: ...sing         batch_image_sizes = torch.tensor([x["orig_size"] for x in batch])         image_sizes.append(bat...

[View in documentation](run_object_detection.py_docs.md)

### `pad_size`

Occurrences: 1

Context: ....image_square_size},         do_pad=True,         pad_size={"height": data_args.image_square_size, "width": ...

[View in documentation](run_object_detection.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ...         + f"distributed training: {training_args.parallel_mode.value == 'distributed'}, 16-bits training: {train...

[View in documentation](run_object_detection.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_args_into_dataclasses()      # Setup logging     logging.basicConfig(  ...

[View in documentation](run_object_detection.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:...

[View in documentation](run_object_detection.py_docs.md)

### `partial`

Occurrences: 4

Context: ...ses import dataclass, field from functools import partial from typing import Any, Optional, Union  import a...

[View in documentation](run_object_detection.py_docs.md)

### `pixel_mask`

Occurrences: 4

Context: ...    if not return_pixel_mask:         result.pop("pixel_mask", None)      return result   def collate_fn(batch...

[View in documentation](run_object_detection.py_docs.md)

### `pixel_values`

Occurrences: 2

Context: ...orch.Tensor, list[Any]]]:     data = {}     data["pixel_values"] = torch.stack([x["pixel_values"] for x in batch...

[View in documentation](run_object_detection.py_docs.md)

### `post_process_object_detection`

Occurrences: 1

Context: ...)         post_processed_output = image_processor.post_process_object_detection(             output, threshold=threshold, target_...

[View in documentation](run_object_detection.py_docs.md)

### `post_processed_output`

Occurrences: 2

Context: ...s), pred_boxes=torch.tensor(batch_boxes))         post_processed_output = image_processor.post_process_object_detection( ...

[View in documentation](run_object_detection.py_docs.md)

### `post_processed_predictions`

Occurrences: 3

Context: ...ge_sizes = []     post_processed_targets = []     post_processed_predictions = []      # Collect targets in the required forma...

[View in documentation](run_object_detection.py_docs.md)

### `post_processed_targets`

Occurrences: 3

Context: ...es", "scores", "labels"      image_sizes = []     post_processed_targets = []     post_processed_predictions = []      # C...

[View in documentation](run_object_detection.py_docs.md)

### `pred_boxes`

Occurrences: 2

Context: ...s class ModelOutput:     logits: torch.Tensor     pred_boxes: torch.Tensor   def format_image_annotations_as_c...

[View in documentation](run_object_detection.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...ion"] if training_args.do_eval else None,         processing_class=image_processor,         data_collator=collate_fn...

[View in documentation](run_object_detection.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...detection", "vision"],     }     if training_args.push_to_hub:         trainer.push_to_hub(**kwargs)     else: ...

[View in documentation](run_object_detection.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   logger = logging.getLogger(__name__)  # Will er...

[View in documentation](run_object_detection.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 2

Context: ...gs.do_train:         train_result = trainer.train(resume_from_checkpoint=training_args.resume_from_checkpoint)         tra...

[View in documentation](run_object_detection.py_docs.md)

### `return_pixel_mask`

Occurrences: 2

Context: ...ose,     image_processor: AutoImageProcessor,     return_pixel_mask: bool = False, ) -> BatchFeature:     """Apply au...

[View in documentation](run_object_detection.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...processor(images=images, annotations=annotations, return_tensors="pt")      if not return_pixel_mask:         resu...

[View in documentation](run_object_detection.py_docs.md)

### `save_metrics`

Occurrences: 2

Context: ...cs("train", train_result.metrics)         trainer.save_metrics("train", train_result.metrics)         trainer.sa...

[View in documentation](run_object_detection.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...ning_args.resume_from_checkpoint)         trainer.save_model()         trainer.log_metrics("train", train_resu...

[View in documentation](run_object_detection.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...cs("train", train_result.metrics)         trainer.save_state()      # Final evaluation     if training_args.do...

[View in documentation](run_object_detection.py_docs.md)

### `set_verbosity`

Occurrences: 1

Context: ...etLevel(log_level)     transformers.utils.logging.set_verbosity(log_level)     transformers.utils.logging.enable_...

[View in documentation](run_object_detection.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... that default.         transformers.utils.logging.set_verbosity_info()      log_level = training_args.get_process_log_...

[View in documentation](run_object_detection.py_docs.md)

### `should_log`

Occurrences: 1

Context: ...Handler(sys.stdout)],     )      if training_args.should_log:         # The default of training_args.log_level...

[View in documentation](run_object_detection.py_docs.md)

### `target_sizes`

Occurrences: 3

Context: ... convert them to Pascal VOC format     for batch, target_sizes in zip(predictions, image_sizes):         batch_l...

[View in documentation](run_object_detection.py_docs.md)

### `torch`

Occurrences: 17

Context: ...ort albumentations as A import numpy as np import torch from datasets import load_dataset from torchmetri...

[View in documentation](run_object_detection.py_docs.md)

### `torchmetrics.detection.mean_ap`

Occurrences: 1

Context: ...port torch from datasets import load_dataset from torchmetrics.detection.mean_ap import MeanAveragePrecision  import transformers ...

[View in documentation](run_object_detection.py_docs.md)

### `train_augment_and_transform`

Occurrences: 2

Context: ...--     max_size = data_args.image_square_size     train_augment_and_transform = A.Compose(         [             A.Compose(    ...

[View in documentation](run_object_detection.py_docs.md)

### `train_dataset`

Occurrences: 1

Context: ... model=model,         args=training_args,         train_dataset=dataset["train"] if training_args.do_train else N...

[View in documentation](run_object_detection.py_docs.md)

### `train_result`

Occurrences: 3

Context: ...# Training     if training_args.do_train:         train_result = trainer.train(resume_from_checkpoint=training_a...

[View in documentation](run_object_detection.py_docs.md)

### `train_test_split`

Occurrences: 1

Context: ...val_split > 0.0:         split = dataset["train"].train_test_split(data_args.train_val_split, seed=training_args.see...

[View in documentation](run_object_detection.py_docs.md)

### `train_transform_batch`

Occurrences: 2

Context: ...ctions for batch and apply for dataset splits     train_transform_batch = partial(         augment_and_transform_batch, t...

[View in documentation](run_object_detection.py_docs.md)

### `train_val_split`

Occurrences: 6

Context: ...et to use (via the datasets library)."}     )     train_val_split: Optional[float] = field(         default=0.15, m...

[View in documentation](run_object_detection.py_docs.md)

### `training_args`

Occurrences: 20

Context: ... # See all possible arguments in src/transformers/training_args.py     # or by passing the --help flag to this sc...

[View in documentation](run_object_detection.py_docs.md)

### `transformers`

Occurrences: 14

Context: ...sions and  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_object_detection.py_docs.md)

### `transformers.image_processing_utils`

Occurrences: 1

Context: ...arser,     Trainer,     TrainingArguments, ) from transformers.image_processing_utils import BatchFeature from transformers.image_trans...

[View in documentation](run_object_detection.py_docs.md)

### `transformers.image_transforms`

Occurrences: 1

Context: ...s.image_processing_utils import BatchFeature from transformers.image_transforms import center_to_corners_format from transformers...

[View in documentation](run_object_detection.py_docs.md)

### `transformers.trainer`

Occurrences: 1

Context: ...e_transforms import center_to_corners_format from transformers.trainer import EvalPrediction from transformers.utils imp...

[View in documentation](run_object_detection.py_docs.md)

### `transformers.utils`

Occurrences: 6

Context: ...m transformers.trainer import EvalPrediction from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_object_detection.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   logger = logging.getLogg...

[View in documentation](run_object_detection.py_docs.md)

### `trust_remote_code`

Occurrences: 5

Context: ...uggingface`)."             )         },     )     trust_remote_code: bool = field(         default=False,         met...

[View in documentation](run_object_detection.py_docs.md)

### `typing`

Occurrences: 1

Context: ...taclass, field from functools import partial from typing import Any, Optional, Union  import albumentation...

[View in documentation](run_object_detection.py_docs.md)

### `use_fast`

Occurrences: 3

Context: ...value if set."             )         },     )     use_fast: Optional[bool] = field(         default=True,   ...

[View in documentation](run_object_detection.py_docs.md)

### `validation_transform`

Occurrences: 2

Context: ...=["category"], clip=True, min_area=25),     )     validation_transform = A.Compose(         [A.NoOp()],         bbox_par...

[View in documentation](run_object_detection.py_docs.md)

### `validation_transform_batch`

Occurrences: 3

Context: ...nsform, image_processor=image_processor     )     validation_transform_batch = partial(         augment_and_transform_batch, t...

[View in documentation](run_object_detection.py_docs.md)

### `with_transform`

Occurrences: 3

Context: ...or     )      dataset["train"] = dataset["train"].with_transform(train_transform_batch)     dataset["validation"] ...

[View in documentation](run_object_detection.py_docs.md)

### `x_center`

Occurrences: 1

Context: ... """     Convert bounding boxes from YOLO format (x_center, y_center, width, height) in range [0, 1]     to ...

[View in documentation](run_object_detection.py_docs.md)

### `x_max`

Occurrences: 3

Context: ...ge [0, 1]     to Pascal VOC format (x_min, y_min, x_max, y_max) in absolute coordinates.      Args:      ...

[View in documentation](run_object_detection.py_docs.md)

### `x_min`

Occurrences: 3

Context: ...height) in range [0, 1]     to Pascal VOC format (x_min, y_min, x_max, y_max) in absolute coordinates.   ...

[View in documentation](run_object_detection.py_docs.md)

### `y_center`

Occurrences: 1

Context: ...onvert bounding boxes from YOLO format (x_center, y_center, width, height) in range [0, 1]     to Pascal VOC...

[View in documentation](run_object_detection.py_docs.md)

### `y_max`

Occurrences: 3

Context: ...1]     to Pascal VOC format (x_min, y_min, x_max, y_max) in absolute coordinates.      Args:         boxe...

[View in documentation](run_object_detection.py_docs.md)

### `y_min`

Occurrences: 3

Context: ... in range [0, 1]     to Pascal VOC format (x_min, y_min, x_max, y_max) in absolute coordinates.      Args...

[View in documentation](run_object_detection.py_docs.md)

