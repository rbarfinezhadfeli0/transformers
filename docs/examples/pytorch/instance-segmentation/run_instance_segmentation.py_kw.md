# Keywords: run_instance_segmentation.py

**File**: `examples/pytorch/instance-segmentation/run_instance_segmentation.py`
**Keywords extracted**: 163

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 5

Context: ...mport transformers from transformers import (     AutoImageProcessor,     AutoModelForUniversalSegmentation,     HfArg...

[View in documentation](run_instance_segmentation.py_docs.md)

### `AutoModelForUniversalSegmentation`

Occurrences: 2

Context: ...transformers import (     AutoImageProcessor,     AutoModelForUniversalSegmentation,     HfArgumentParser,     Trainer,     TrainingA...

[View in documentation](run_instance_segmentation.py_docs.md)

### `BatchFeature`

Occurrences: 2

Context: ...) from transformers.image_processing_utils import BatchFeature from transformers.trainer import EvalPrediction f...

[View in documentation](run_instance_segmentation.py_docs.md)

### `EvalPrediction`

Occurrences: 3

Context: ...ort BatchFeature from transformers.trainer import EvalPrediction from transformers.utils import check_min_version ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `Evaluator`

Occurrences: 2

Context: ...detach()     else:         return tensors   class Evaluator:     """     Compute metrics for the instance seg...

[View in documentation](run_instance_segmentation.py_docs.md)

### `HfArgumentParser`

Occurrences: 3

Context: ...essor,     AutoModelForUniversalSegmentation,     HfArgumentParser,     Trainer,     TrainingArguments, ) from trans...

[View in documentation](run_instance_segmentation.py_docs.md)

### `HorizontalFlip`

Occurrences: 1

Context: ...nd_transform = A.Compose(         [             A.HorizontalFlip(p=0.5),             A.RandomBrightnessContrast(p=...

[View in documentation](run_instance_segmentation.py_docs.md)

### `HueSaturationValue`

Occurrences: 1

Context: ... A.RandomBrightnessContrast(p=0.5),             A.HueSaturationValue(p=0.1),         ],     )     validation_transform...

[View in documentation](run_instance_segmentation.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_instance_segmentation.py_docs.md)

### `Mapping`

Occurrences: 8

Context: ... import os import sys from collections.abc import Mapping from dataclasses import dataclass, field from fun...

[View in documentation](run_instance_segmentation.py_docs.md)

### `MeanAveragePrecision`

Occurrences: 2

Context: ...ataset from torchmetrics.detection.mean_ap import MeanAveragePrecision  import transformers from transformers import (  ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `ModelOutput`

Occurrences: 2

Context: ...in examples])     return batch   @dataclass class ModelOutput:     class_queries_logits: torch.Tensor     masks...

[View in documentation](run_instance_segmentation.py_docs.md)

### `NoOp`

Occurrences: 1

Context: ...     validation_transform = A.Compose(         [A.NoOp()],     )      # Make transform functions for bat...

[View in documentation](run_instance_segmentation.py_docs.md)

### `RandomBrightnessContrast`

Occurrences: 1

Context: ...           A.HorizontalFlip(p=0.5),             A.RandomBrightnessContrast(p=0.5),             A.HueSaturationValue(p=0.1), ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )      if training_args.should_...

[View in documentation](run_instance_segmentation.py_docs.md)

### `TrainingArguments`

Occurrences: 5

Context: ...mentation,     HfArgumentParser,     Trainer,     TrainingArguments, ) from transformers.image_processing_utils impor...

[View in documentation](run_instance_segmentation.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...ocessed_predictions      @torch.no_grad()     def __call__(self, evaluation_results: EvalPrediction, compute...

[View in documentation](run_instance_segmentation.py_docs.md)

### `__init__`

Occurrences: 1

Context: ... the instance segmentation task.     """      def __init__(         self,         image_processor: AutoImage...

[View in documentation](run_instance_segmentation.py_docs.md)

### `albumentations`

Occurrences: 2

Context: .../github.com/huggingface/transformers.git", #     "albumentations >= 1.4.16", #     "timm", #     "datasets", #    ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `aug_image`

Occurrences: 2

Context: ...image, mask=semantic_and_instance_masks)          aug_image = output["image"]         aug_semantic_and_instan...

[View in documentation](run_instance_segmentation.py_docs.md)

### `aug_instance_mask`

Occurrences: 2

Context: ...antic_and_instance_masks = output["mask"]         aug_instance_mask = aug_semantic_and_instance_masks[..., 1]        ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `aug_semantic_and_instance_masks`

Occurrences: 3

Context: ...sks)          aug_image = output["image"]         aug_semantic_and_instance_masks = output["mask"]         aug_instance_mask = aug_...

[View in documentation](run_instance_segmentation.py_docs.md)

### `augment_and_transform_batch`

Occurrences: 3

Context: ...ag to True."             )         },     )   def augment_and_transform_batch(     examples: Mapping[str, Any], transform: A.Co...

[View in documentation](run_instance_segmentation.py_docs.md)

### `batch_eval_metrics`

Occurrences: 1

Context: ....eval_do_concat_batches = False     training_args.batch_eval_metrics = True     training_args.remove_unused_columns = ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `batch_labels`

Occurrences: 2

Context: ..."""         batch_masks = target_batch[0]         batch_labels = target_batch[1]         post_processed_targets ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `batch_masks`

Occurrences: 2

Context: ...tionaries with keys "masks", "labels"."""         batch_masks = target_batch[0]         batch_labels = target_b...

[View in documentation](run_instance_segmentation.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...ort EvalPrediction from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_instance_segmentation.py_docs.md)

### `class`

Occurrences: 13

Context: ...ance-segmentation/requirements.txt")   @dataclass class Arguments:     """     Arguments pertaining to wh...

[View in documentation](run_instance_segmentation.py_docs.md)

### `class_id`

Occurrences: 3

Context: ...ss = metrics.pop("mar_100_per_class")         for class_id, class_map, class_mar in zip(classes, map_per_cla...

[View in documentation](run_instance_segmentation.py_docs.md)

### `class_labels`

Occurrences: 5

Context: ..._values": [],         "mask_labels": [],         "class_labels": [],     }      for pil_image, pil_annotation in...

[View in documentation](run_instance_segmentation.py_docs.md)

### `class_map`

Occurrences: 2

Context: ...cs.pop("mar_100_per_class")         for class_id, class_map, class_mar in zip(classes, map_per_class, mar_100...

[View in documentation](run_instance_segmentation.py_docs.md)

### `class_mar`

Occurrences: 2

Context: ..._100_per_class")         for class_id, class_map, class_mar in zip(classes, map_per_class, mar_100_per_class)...

[View in documentation](run_instance_segmentation.py_docs.md)

### `class_metrics`

Occurrences: 1

Context: ...   metric = MeanAveragePrecision(iou_type="segm", class_metrics=True)         return metric      def reset_metric...

[View in documentation](run_instance_segmentation.py_docs.md)

### `class_name`

Occurrences: 3

Context: ...s, map_per_class, mar_100_per_class):             class_name = self.id2label[class_id.item()] if self.id2label...

[View in documentation](run_instance_segmentation.py_docs.md)

### `class_queries_logits`

Occurrences: 2

Context: ... return batch   @dataclass class ModelOutput:     class_queries_logits: torch.Tensor     masks_queries_logits: torch.Ten...

[View in documentation](run_instance_segmentation.py_docs.md)

### `classes`

Occurrences: 3

Context: ...trics with separate metric for each class         classes = metrics.pop("classes")         map_per_class = ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `collate_fn`

Occurrences: 2

Context: ...l_inputs.class_labels[0])      return batch   def collate_fn(examples):     batch = {}     batch["pixel_values...

[View in documentation](run_instance_segmentation.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...API."""  import logging import os import sys from collections.abc import Mapping from dataclasses import dataclass,...

[View in documentation](run_instance_segmentation.py_docs.md)

### `compute_metrics`

Occurrences: 3

Context: ...--------------------------------------------      compute_metrics = Evaluator(image_processor=image_processor, id2l...

[View in documentation](run_instance_segmentation.py_docs.md)

### `compute_result`

Occurrences: 4

Context: ..._call__(self, evaluation_results: EvalPrediction, compute_result: bool = False) -> Mapping[str, float]:         ""...

[View in documentation](run_instance_segmentation.py_docs.md)

### `create_model_card`

Occurrences: 1

Context: ...r.push_to_hub(**kwargs)     else:         trainer.create_model_card(**kwargs)   if __name__ == "__main__":     main()...

[View in documentation](run_instance_segmentation.py_docs.md)

### `data_collator`

Occurrences: 1

Context: ...        processing_class=image_processor,         data_collator=collate_fn,         compute_metrics=compute_metri...

[View in documentation](run_instance_segmentation.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...ctions.abc import Mapping from dataclasses import dataclass, field from functools import partial from typing ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...port sys from collections.abc import Mapping from dataclasses import dataclass, field from functools import par...

[View in documentation](run_instance_segmentation.py_docs.md)

### `dataset_name`

Occurrences: 3

Context: ...dentifier from huggingface.co/models"},     )     dataset_name: str = field(         default="qubvel-hf/ade20k-m...

[View in documentation](run_instance_segmentation.py_docs.md)

### `datasets`

Occurrences: 4

Context: ... "albumentations >= 1.4.16", #     "timm", #     "datasets", #     "torchmetrics", #     "pycocotools", # ] ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `do_eval`

Occurrences: 2

Context: ...al_dataset=dataset["validation"] if training_args.do_eval else None,         processing_class=image_process...

[View in documentation](run_instance_segmentation.py_docs.md)

### `do_reduce_labels`

Occurrences: 6

Context: ...uggingface`)."             )         },     )     do_reduce_labels: bool = field(         default=False,         met...

[View in documentation](run_instance_segmentation.py_docs.md)

### `do_resize`

Occurrences: 1

Context: ...trained(         args.model_name_or_path,         do_resize=True,         size={"height": args.image_height, ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `do_train`

Occurrences: 2

Context: ...  train_dataset=dataset["train"] if training_args.do_train else None,         eval_dataset=dataset["validati...

[View in documentation](run_instance_segmentation.py_docs.md)

### `enable_default_handler`

Occurrences: 1

Context: ...rbosity(log_level)     transformers.utils.logging.enable_default_handler()     transformers.utils.logging.enable_explicit_...

[View in documentation](run_instance_segmentation.py_docs.md)

### `enable_explicit_format`

Occurrences: 1

Context: ..._default_handler()     transformers.utils.logging.enable_explicit_format()   def find_last_checkpoint(training_args: Train...

[View in documentation](run_instance_segmentation.py_docs.md)

### `eval_dataset`

Occurrences: 2

Context: ...in"] if training_args.do_train else None,         eval_dataset=dataset["validation"] if training_args.do_eval el...

[View in documentation](run_instance_segmentation.py_docs.md)

### `eval_do_concat_batches`

Occurrences: 1

Context: ...ments for instance segmentation     training_args.eval_do_concat_batches = False     training_args.batch_eval_metrics = Tr...

[View in documentation](run_instance_segmentation.py_docs.md)

### `evaluation_results`

Occurrences: 4

Context: ...ions      @torch.no_grad()     def __call__(self, evaluation_results: EvalPrediction, compute_result: bool = False) ->...

[View in documentation](run_instance_segmentation.py_docs.md)

### `find_last_checkpoint`

Occurrences: 2

Context: ...mers.utils.logging.enable_explicit_format()   def find_last_checkpoint(training_args: TrainingArguments) -> Optional[str...

[View in documentation](run_instance_segmentation.py_docs.md)

### `finetuned_from`

Occurrences: 1

Context: ... (optionally) push to hub     kwargs = {         "finetuned_from": args.model_name_or_path,         "dataset": arg...

[View in documentation](run_instance_segmentation.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...---     model = AutoModelForUniversalSegmentation.from_pretrained(         args.model_name_or_path,         label2i...

[View in documentation](run_instance_segmentation.py_docs.md)

### `functools`

Occurrences: 1

Context: ...ing from dataclasses import dataclass, field from functools import partial from typing import Any, Optional  ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `get_metric`

Occurrences: 2

Context: ....threshold = threshold         self.metric = self.get_metric()      def get_metric(self):         metric = Mea...

[View in documentation](run_instance_segmentation.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...t_verbosity_info()      log_level = training_args.get_process_log_level()     logger.setLevel(log_level)     transformers...

[View in documentation](run_instance_segmentation.py_docs.md)

### `get_target_sizes`

Occurrences: 2

Context: ... )         return post_processed_targets      def get_target_sizes(self, post_processed_targets) -> list[list[int]]:...

[View in documentation](run_instance_segmentation.py_docs.md)

### `huggingface.co`

Occurrences: 2

Context: ...Path to pretrained model or model identifier from huggingface.co/models"},     )     dataset_name: str = field(   ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 1

Context: ...l2id=label2id,         id2label=id2label,         ignore_mismatched_sizes=True,         token=args.token,     )      image_...

[View in documentation](run_instance_segmentation.py_docs.md)

### `image_height`

Occurrences: 2

Context: ...ocal machine."             )         },     )     image_height: Optional[int] = field(default=512, metadata={"he...

[View in documentation](run_instance_segmentation.py_docs.md)

### `image_predictions`

Occurrences: 5

Context: ...      post_processed_predictions = []         for image_predictions, target_size in zip(post_processed_output, target...

[View in documentation](run_instance_segmentation.py_docs.md)

### `image_processing_utils`

Occurrences: 1

Context: ...ainer,     TrainingArguments, ) from transformers.image_processing_utils import BatchFeature from transformers.trainer imp...

[View in documentation](run_instance_segmentation.py_docs.md)

### `image_processor`

Occurrences: 15

Context: ...xamples: Mapping[str, Any], transform: A.Compose, image_processor: AutoImageProcessor ) -> BatchFeature:     batch ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `image_width`

Occurrences: 2

Context: ...ata={"help": "Image height after resizing."})     image_width: Optional[int] = field(default=512, metadata={"he...

[View in documentation](run_instance_segmentation.py_docs.md)

### `index`

Occurrences: 1

Context: ...it is a mapping from semantic class name to class index.     # In case your dataset does not provide it, ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `indices`

Occurrences: 1

Context: ...for name, idx in label2id.items()}  # shift class indices by -1      id2label = {v: k for k, v in label2id....

[View in documentation](run_instance_segmentation.py_docs.md)

### `instance`

Occurrences: 7

Context: ...# ] # ///  """Finetuning 🤗 Transformers model for instance segmentation leveraging the Trainer API."""  impo...

[View in documentation](run_instance_segmentation.py_docs.md)

### `instance_id`

Occurrences: 2

Context: ...       instance_id_to_semantic_id = {             instance_id: semantic_id for semantic_id, instance_id in uniq...

[View in documentation](run_instance_segmentation.py_docs.md)

### `instance_id_to_semantic_id`

Occurrences: 3

Context: ...nd_instance_masks.reshape(-1, 2), axis=0)         instance_id_to_semantic_id = {             instance_id: semantic_id for sema...

[View in documentation](run_instance_segmentation.py_docs.md)

### `into`

Occurrences: 1

Context: ...  Using `HfArgumentParser` we can turn this class into argparse arguments to be able to specify     them...

[View in documentation](run_instance_segmentation.py_docs.md)

### `iou_type`

Occurrences: 1

Context: ...tric(self):         metric = MeanAveragePrecision(iou_type="segm", class_metrics=True)         return metric...

[View in documentation](run_instance_segmentation.py_docs.md)

### `json_file`

Occurrences: 1

Context: ...     args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:         a...

[View in documentation](run_instance_segmentation.py_docs.md)

### `label2id`

Occurrences: 10

Context: ....trust_remote_code)      # We need to specify the label2id mapping for the model     # it is a mapping from ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `label_id`

Occurrences: 1

Context: ...),                     "labels": torch.tensor([x["label_id"] for x in image_predictions["segments_info"]]), ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `label_ids`

Occurrences: 1

Context: ...     target_batch = nested_cpu(evaluation_results.label_ids)          # For metric computation we need to pro...

[View in documentation](run_instance_segmentation.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...ort numpy as np import torch from datasets import load_dataset from torchmetrics.detection.mean_ap import MeanAv...

[View in documentation](run_instance_segmentation.py_docs.md)

### `local_process_index`

Occurrences: 1

Context: ...r.warning(         f"Process rank: {training_args.local_process_index}, device: {training_args.device}, n_gpu: {trainin...

[View in documentation](run_instance_segmentation.py_docs.md)

### `log_level`

Occurrences: 4

Context: ...hould_log:         # The default of training_args.log_level is passive, so we set log level at info here to h...

[View in documentation](run_instance_segmentation.py_docs.md)

### `log_metrics`

Occurrences: 2

Context: ...int)         trainer.save_model()         trainer.log_metrics("train", train_result.metrics)         trainer.sa...

[View in documentation](run_instance_segmentation.py_docs.md)

### `logging`

Occurrences: 10

Context: ...gmentation leveraging the Trainer API."""  import logging import os import sys from collections.abc import ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `main_classes`

Occurrences: 1

Context: ...ments in https://huggingface.co/docs/transformers/main_classes/trainer#transformers.TrainingArguments     # or b...

[View in documentation](run_instance_segmentation.py_docs.md)

### `map_per_class`

Occurrences: 3

Context: ...         classes = metrics.pop("classes")         map_per_class = metrics.pop("map_per_class")         mar_100_pe...

[View in documentation](run_instance_segmentation.py_docs.md)

### `mask_labels`

Occurrences: 5

Context: ...   batch = {         "pixel_values": [],         "mask_labels": [],         "class_labels": [],     }      for ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `masks_queries_logits`

Occurrences: 2

Context: ...utput:     class_queries_logits: torch.Tensor     masks_queries_logits: torch.Tensor   def nested_cpu(tensors):     if i...

[View in documentation](run_instance_segmentation.py_docs.md)

### `mean_ap`

Occurrences: 1

Context: ...s import load_dataset from torchmetrics.detection.mean_ap import MeanAveragePrecision  import transformers ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `metric_key_prefix`

Occurrences: 1

Context: ...iner.evaluate(eval_dataset=dataset["validation"], metric_key_prefix="test")         trainer.log_metrics("test", metri...

[View in documentation](run_instance_segmentation.py_docs.md)

### `metric_name`

Occurrences: 1

Context: ...ng[str, float]: Metrics in a form of dictionary {<metric_name>: <metric_value>}         """         prediction_...

[View in documentation](run_instance_segmentation.py_docs.md)

### `metric_value`

Occurrences: 1

Context: ... Metrics in a form of dictionary {<metric_name>: <metric_value>}         """         prediction_batch = nested_c...

[View in documentation](run_instance_segmentation.py_docs.md)

### `metrics`

Occurrences: 20

Context: ...rn tensors   class Evaluator:     """     Compute metrics for the instance segmentation task.     """      ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `model_inputs`

Occurrences: 4

Context: ...tions: resizing, rescaling, normalization         model_inputs = image_processor(             images=[aug_image]...

[View in documentation](run_instance_segmentation.py_docs.md)

### `model_name_or_path`

Occurrences: 4

Context: ...pecify     them on the command line.     """      model_name_or_path: str = field(         default="facebook/mask2form...

[View in documentation](run_instance_segmentation.py_docs.md)

### `model_output`

Occurrences: 2

Context: ...ith keys "masks", "labels", "scores"."""          model_output = ModelOutput(class_queries_logits=prediction_bat...

[View in documentation](run_instance_segmentation.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}, "         + f"distributed...

[View in documentation](run_instance_segmentation.py_docs.md)

### `name`

Occurrences: 7

Context: ...apping[int, str]): Mapping from class id to class name.             threshold (float): Threshold to filt...

[View in documentation](run_instance_segmentation.py_docs.md)

### `nested_cpu`

Occurrences: 5

Context: ...nsor     masks_queries_logits: torch.Tensor   def nested_cpu(tensors):     if isinstance(tensors, (list, tuple...

[View in documentation](run_instance_segmentation.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...    return post_processed_predictions      @torch.no_grad()     def __call__(self, evaluation_results: Eval...

[View in documentation](run_instance_segmentation.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... Any, Optional  import albumentations as A import numpy as np import torch from datasets import load_data...

[View in documentation](run_instance_segmentation.py_docs.md)

### `output_dir`

Occurrences: 1

Context: ...training_args}")      # Load last checkpoint from output_dir if it exists (and we are not overwriting it)     ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ...         + f"distributed training: {training_args.parallel_mode.value == 'distributed'}, 16-bits training: {train...

[View in documentation](run_instance_segmentation.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...))     else:         args, training_args = parser.parse_args_into_dataclasses()      # Set default training arguments for insta...

[View in documentation](run_instance_segmentation.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...r arguments.         args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:...

[View in documentation](run_instance_segmentation.py_docs.md)

### `partial`

Occurrences: 3

Context: ...ses import dataclass, field from functools import partial from typing import Any, Optional  import albument...

[View in documentation](run_instance_segmentation.py_docs.md)

### `pil_annotation`

Occurrences: 2

Context: ...    "class_labels": [],     }      for pil_image, pil_annotation in zip(examples["image"], examples["annotation"])...

[View in documentation](run_instance_segmentation.py_docs.md)

### `pil_image`

Occurrences: 2

Context: ...": [],         "class_labels": [],     }      for pil_image, pil_annotation in zip(examples["image"], example...

[View in documentation](run_instance_segmentation.py_docs.md)

### `pixel_mask`

Occurrences: 3

Context: ...e["mask_labels"] for example in examples]     if "pixel_mask" in examples[0]:         batch["pixel_mask"] = to...

[View in documentation](run_instance_segmentation.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...ocessor ) -> BatchFeature:     batch = {         "pixel_values": [],         "mask_labels": [],         "class_l...

[View in documentation](run_instance_segmentation.py_docs.md)

### `post_process_instance_segmentation`

Occurrences: 2

Context: ...eProcessor): Image processor for                 `post_process_instance_segmentation` method.             id2label (Mapping[int, str])...

[View in documentation](run_instance_segmentation.py_docs.md)

### `post_processed_image_prediction`

Occurrences: 3

Context: ...age_predictions["segments_info"]:                 post_processed_image_prediction = {                     "masks": image_prediction...

[View in documentation](run_instance_segmentation.py_docs.md)

### `post_processed_output`

Occurrences: 2

Context: ...masks_queries_logits=prediction_batch[1])         post_processed_output = self.image_processor.post_process_instance_segm...

[View in documentation](run_instance_segmentation.py_docs.md)

### `post_processed_predictions`

Occurrences: 5

Context: ...      return_binary_maps=True,         )          post_processed_predictions = []         for image_predictions, target_size i...

[View in documentation](run_instance_segmentation.py_docs.md)

### `post_processed_targets`

Occurrences: 8

Context: ...0]         batch_labels = target_batch[1]         post_processed_targets = []         for masks, labels in zip(batch_masks...

[View in documentation](run_instance_segmentation.py_docs.md)

### `postprocess_prediction_batch`

Occurrences: 2

Context: ....shape[-2:])         return target_sizes      def postprocess_prediction_batch(self, prediction_batch, target_sizes) -> list[dic...

[View in documentation](run_instance_segmentation.py_docs.md)

### `postprocess_target_batch`

Occurrences: 2

Context: ...etric(self):         self.metric.reset()      def postprocess_target_batch(self, target_batch) -> list[dict[str, torch.Tenso...

[View in documentation](run_instance_segmentation.py_docs.md)

### `prediction_batch`

Occurrences: 5

Context: ...sizes      def postprocess_prediction_batch(self, prediction_batch, target_sizes) -> list[dict[str, torch.Tensor]]: ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...ion"] if training_args.do_eval else None,         processing_class=image_processor,         data_collator=collate_fn...

[View in documentation](run_instance_segmentation.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...mentation", "vision"],     }     if training_args.push_to_hub:         trainer.push_to_hub(**kwargs)     else: ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `reduce_labels`

Occurrences: 1

Context: ...  do_reduce_labels=args.do_reduce_labels,         reduce_labels=args.do_reduce_labels,  # TODO: remove when mask2...

[View in documentation](run_instance_segmentation.py_docs.md)

### `remove_unused_columns`

Occurrences: 1

Context: ..._args.batch_eval_metrics = True     training_args.remove_unused_columns = False      # Setup logging and log on each proc...

[View in documentation](run_instance_segmentation.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   logger = logging.getLogger(__name__)  # Will er...

[View in documentation](run_instance_segmentation.py_docs.md)

### `reset_metric`

Occurrences: 2

Context: ...lass_metrics=True)         return metric      def reset_metric(self):         self.metric.reset()      def postp...

[View in documentation](run_instance_segmentation.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 3

Context: ...`."""      checkpoint = None     if training_args.resume_from_checkpoint is not None:         checkpoint = training_args.r...

[View in documentation](run_instance_segmentation.py_docs.md)

### `return_binary_maps`

Occurrences: 1

Context: ...           target_sizes=target_sizes,             return_binary_maps=True,         )          post_processed_predictio...

[View in documentation](run_instance_segmentation.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...mantic_id=instance_id_to_semantic_id,             return_tensors="pt",         )          batch["pixel_values"].ap...

[View in documentation](run_instance_segmentation.py_docs.md)

### `save_metrics`

Occurrences: 2

Context: ...cs("train", train_result.metrics)         trainer.save_metrics("train", train_result.metrics)         trainer.sa...

[View in documentation](run_instance_segmentation.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...esume_from_checkpoint=checkpoint)         trainer.save_model()         trainer.log_metrics("train", train_resu...

[View in documentation](run_instance_segmentation.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...cs("train", train_result.metrics)         trainer.save_state()      # Final evaluation     if training_args.do...

[View in documentation](run_instance_segmentation.py_docs.md)

### `segmentation_maps`

Occurrences: 1

Context: ...ssor(             images=[aug_image],             segmentation_maps=[aug_instance_mask],             instance_id_to_s...

[View in documentation](run_instance_segmentation.py_docs.md)

### `segments_info`

Occurrences: 3

Context: ... target_sizes):             if image_predictions["segments_info"]:                 post_processed_image_predictio...

[View in documentation](run_instance_segmentation.py_docs.md)

### `semantic`

Occurrences: 2

Context: ... 1]          # Create mapping from instance id to semantic id         unique_semantic_id_instance_id_pairs =...

[View in documentation](run_instance_segmentation.py_docs.md)

### `semantic_and_instance_masks`

Occurrences: 2

Context: ...n"]):         image = np.array(pil_image)         semantic_and_instance_masks = np.array(pil_annotation)[..., :2]          # Ap...

[View in documentation](run_instance_segmentation.py_docs.md)

### `semantic_class_to_id`

Occurrences: 1

Context: ... 1, "dog": 2}     label2id = dataset["train"][0]["semantic_class_to_id"]      if args.do_reduce_labels:         label2id...

[View in documentation](run_instance_segmentation.py_docs.md)

### `semantic_id`

Occurrences: 2

Context: ...ce_id_to_semantic_id = {             instance_id: semantic_id for semantic_id, instance_id in unique_semantic_i...

[View in documentation](run_instance_segmentation.py_docs.md)

### `set_verbosity`

Occurrences: 1

Context: ...etLevel(log_level)     transformers.utils.logging.set_verbosity(log_level)     transformers.utils.logging.enable_...

[View in documentation](run_instance_segmentation.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... that default.         transformers.utils.logging.set_verbosity_info()      log_level = training_args.get_process_log_...

[View in documentation](run_instance_segmentation.py_docs.md)

### `setup_logging`

Occurrences: 2

Context: ...self.reset_metric()          return metrics   def setup_logging(training_args: TrainingArguments) -> None:     ""...

[View in documentation](run_instance_segmentation.py_docs.md)

### `should_log`

Occurrences: 1

Context: ...Handler(sys.stdout)],     )      if training_args.should_log:         # The default of training_args.log_level...

[View in documentation](run_instance_segmentation.py_docs.md)

### `target_batch`

Occurrences: 5

Context: ...c.reset()      def postprocess_target_batch(self, target_batch) -> list[dict[str, torch.Tensor]]:         """Col...

[View in documentation](run_instance_segmentation.py_docs.md)

### `target_size`

Occurrences: 2

Context: ...d_predictions = []         for image_predictions, target_size in zip(post_processed_output, target_sizes):     ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `target_sizes`

Occurrences: 9

Context: ...st_processed_targets) -> list[list[int]]:         target_sizes = []         for target in post_processed_targets...

[View in documentation](run_instance_segmentation.py_docs.md)

### `torch`

Occurrences: 17

Context: ...ort albumentations as A import numpy as np import torch from datasets import load_dataset from torchmetri...

[View in documentation](run_instance_segmentation.py_docs.md)

### `torchmetrics.detection.mean_ap`

Occurrences: 1

Context: ...port torch from datasets import load_dataset from torchmetrics.detection.mean_ap import MeanAveragePrecision  import transformers ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `train_augment_and_transform`

Occurrences: 2

Context: ...---------------------------------------------     train_augment_and_transform = A.Compose(         [             A.HorizontalFl...

[View in documentation](run_instance_segmentation.py_docs.md)

### `train_dataset`

Occurrences: 1

Context: ... model=model,         args=training_args,         train_dataset=dataset["train"] if training_args.do_train else N...

[View in documentation](run_instance_segmentation.py_docs.md)

### `train_result`

Occurrences: 3

Context: ...# Training     if training_args.do_train:         train_result = trainer.train(resume_from_checkpoint=checkpoint...

[View in documentation](run_instance_segmentation.py_docs.md)

### `train_transform_batch`

Occurrences: 2

Context: ...ctions for batch and apply for dataset splits     train_transform_batch = partial(         augment_and_transform_batch, t...

[View in documentation](run_instance_segmentation.py_docs.md)

### `training_args`

Occurrences: 28

Context: ...ric()          return metrics   def setup_logging(training_args: TrainingArguments) -> None:     """Setup logging...

[View in documentation](run_instance_segmentation.py_docs.md)

### `transformers`

Occurrences: 14

Context: ...sions and  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_instance_segmentation.py_docs.md)

### `transformers.image_processing_utils`

Occurrences: 1

Context: ...arser,     Trainer,     TrainingArguments, ) from transformers.image_processing_utils import BatchFeature from transformers.trainer imp...

[View in documentation](run_instance_segmentation.py_docs.md)

### `transformers.trainer`

Occurrences: 1

Context: ...s.image_processing_utils import BatchFeature from transformers.trainer import EvalPrediction from transformers.utils imp...

[View in documentation](run_instance_segmentation.py_docs.md)

### `transformers.utils`

Occurrences: 6

Context: ...m transformers.trainer import EvalPrediction from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_instance_segmentation.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   logger = logging.getLogg...

[View in documentation](run_instance_segmentation.py_docs.md)

### `trust_remote_code`

Occurrences: 3

Context: ...dataset hosted on the hub)."         },     )     trust_remote_code: bool = field(         default=False,         met...

[View in documentation](run_instance_segmentation.py_docs.md)

### `typing`

Occurrences: 1

Context: ...taclass, field from functools import partial from typing import Any, Optional  import albumentations as A ...

[View in documentation](run_instance_segmentation.py_docs.md)

### `unique_semantic_id_instance_id_pairs`

Occurrences: 2

Context: ...e mapping from instance id to semantic id         unique_semantic_id_instance_id_pairs = np.unique(aug_semantic_and_instance_masks.resha...

[View in documentation](run_instance_segmentation.py_docs.md)

### `validation_transform`

Occurrences: 2

Context: ...A.HueSaturationValue(p=0.1),         ],     )     validation_transform = A.Compose(         [A.NoOp()],     )      # Mak...

[View in documentation](run_instance_segmentation.py_docs.md)

### `validation_transform_batch`

Occurrences: 2

Context: ...nsform, image_processor=image_processor     )     validation_transform_batch = partial(         augment_and_transform_batch, t...

[View in documentation](run_instance_segmentation.py_docs.md)

### `with_transform`

Occurrences: 2

Context: ...or     )      dataset["train"] = dataset["train"].with_transform(train_transform_batch)     dataset["validation"] ...

[View in documentation](run_instance_segmentation.py_docs.md)

