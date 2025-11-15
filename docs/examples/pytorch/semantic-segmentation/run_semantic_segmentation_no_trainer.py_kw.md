# Keywords: run_semantic_segmentation_no_trainer.py

**File**: `examples/pytorch/semantic-segmentation/run_semantic_segmentation_no_trainer.py`
**Keywords extracted**: 170

---

## Keyword Index

### `Accelerator`

Occurrences: 3

Context: ...t numpy as np import torch from accelerate import Accelerator from accelerate.logging import get_logger from ac...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... labels   def parse_args():     parser = argparse.ArgumentParser(description="Finetune a transformers model on a i...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...mport transformers from transformers import (     AutoConfig,     AutoImageProcessor,     AutoModelForSemantic...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...rs from transformers import (     AutoConfig,     AutoImageProcessor,     AutoModelForSemanticSegmentation,     Schedu...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `AutoModelForSemanticSegmentation`

Occurrences: 3

Context: ..."Finetuning any 🤗 Transformers model supported by AutoModelForSemanticSegmentation for semantic segmentation."""  import argparse im...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `DataLoader`

Occurrences: 3

Context: ...Api, hf_hub_download from torch.utils.data import DataLoader from tqdm.auto import tqdm  import transformers f...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...ase use `do_reduce_labels` instead.",             FutureWarning,         )      if args.output_dir is not None:  ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ...s import load_dataset from huggingface_hub import HfApi, hf_hub_download from torch.utils.data import Dat...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `HorizontalFlip`

Occurrences: 1

Context: ...height=height, width=width, p=1.0),             A.HorizontalFlip(p=0.5),             A.Normalize(mean=image_proces...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `PadIfNeeded`

Occurrences: 1

Context: ... 255, because it is ignored by loss             A.PadIfNeeded(min_height=height, min_width=width, border_mode=0...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `Path`

Occurrences: 4

Context: ...from functools import partial from pathlib import Path  import albumentations as A import datasets impor...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `RandomCrop`

Occurrences: 1

Context: ..., border_mode=0, value=255, p=1.0),             A.RandomCrop(height=height, width=width, p=1.0),             A...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `SchedulerType`

Occurrences: 2

Context: ...cessor,     AutoModelForSemanticSegmentation,     SchedulerType,     default_data_collator,     get_scheduler, ) ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `TensorBoard`

Occurrences: 1

Context: ...         experiment_config = vars(args)         # TensorBoard cannot log Enums, need the raw value         expe...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `ToTensorV2`

Occurrences: 3

Context: ...mport set_seed from albumentations.pytorch import ToTensorV2 from datasets import load_dataset from huggingfac...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...    if args.output_dir is None:             raise ValueError(                 "Need an `output_dir` to create ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `accelerate`

Occurrences: 4

Context: ..."datasets >= 2.0.0", #     "torch >= 1.3", #     "accelerate", #     "evaluate"" #     "Pillow", #     "albume...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `accelerate.logging`

Occurrences: 1

Context: ...ort torch from accelerate import Accelerator from accelerate.logging import get_logger from accelerate.utils import se...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...or from accelerate.logging import get_logger from accelerate.utils import set_seed from albumentations.pytorch impor...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `accelerator_log_kwargs`

Occurrences: 4

Context: ...l supported trackers     # in the environment     accelerator_log_kwargs = {}      if args.with_tracking:         accelera...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `active_dataloader`

Occurrences: 3

Context: ...oader when resuming from a checkpoint             active_dataloader = accelerator.skip_first_batches(train_dataloader...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `adam_epsilon`

Occurrences: 2

Context: ...mizer",     )     parser.add_argument(         "--adam_epsilon",         type=float,         default=1e-8,      ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `add_argument`

Occurrences: 27

Context: ...n a image semantic segmentation task")     parser.add_argument(         "--model_name_or_path",         type=str...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `add_batch`

Occurrences: 1

Context: ...redictions, batch["labels"]))              metric.add_batch(                 predictions=predictions,        ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `albumentations`

Occurrences: 4

Context: ...lerate", #     "evaluate"" #     "Pillow", #     "albumentations >= 1.4.16", # ] # ///  """Finetuning any 🤗 Transf...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `albumentations.pytorch`

Occurrences: 1

Context: ...logger from accelerate.utils import set_seed from albumentations.pytorch import ToTensorV2 from datasets import load_datas...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `align_corners`

Occurrences: 1

Context: ...size=batch["labels"].shape[-2:], mode="bilinear", align_corners=False             )             predictions = ups...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `all_results`

Occurrences: 3

Context: ...en=args.hub_token,                 )              all_results = {                 f"eval_{k}": v.tolist() if is...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...egmentation for semantic segmentation."""  import argparse import json import math import os import warnings...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ..., shuffle=True, collate_fn=default_data_collator, batch_size=args.per_device_train_batch_size     )     eval_d...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `border_mode`

Occurrences: 1

Context: ...A.PadIfNeeded(min_height=height, min_width=width, border_mode=0, value=255, p=1.0),             A.RandomCrop(he...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `cache_dir`

Occurrences: 5

Context: ...tion.",     )     parser.add_argument(         "--cache_dir",         type=str,         help="Path to a folde...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...  get_scheduler, ) from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `checkpoint`

Occurrences: 6

Context: ...     help="If the training should continue from a checkpoint folder.",     )     parser.add_argument(         ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ...or args.resume_from_checkpoint != "":             checkpoint_path = args.resume_from_checkpoint             path = ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `checkpointing_steps`

Occurrences: 10

Context: ...     ),     )     parser.add_argument(         "--checkpointing_steps",         type=str,         default=None,        ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `collate_fn`

Occurrences: 2

Context: ... DataLoader(         train_dataset, shuffle=True, collate_fn=default_data_collator, batch_size=args.per_device...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `column_names`

Occurrences: 2

Context: ...resent)     if "pixel_values" in dataset["train"].column_names:         dataset = dataset.rename_columns({"pixel...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `comet_ml`

Occurrences: 1

Context: ... are `"tensorboard"`,'             ' `"wandb"`, `"comet_ml"` and `"clearml"`. Use `"all"` (default) to repor...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `commit_message`

Occurrences: 3

Context: ...pi.upload_folder(                                 commit_message=f"Training in progress epoch {epoch}",           ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `completed_steps`

Occurrences: 10

Context: ...isable=not accelerator.is_local_main_process)     completed_steps = 0     starting_epoch = 0      # Potentially loa...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `constant_with_warmup`

Occurrences: 1

Context: ...cosine_with_restarts", "polynomial", "constant", "constant_with_warmup"],     )     parser.add_argument(         "--num_...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `cosine_with_restarts`

Occurrences: 1

Context: ...e to use.",         choices=["linear", "cosine", "cosine_with_restarts", "polynomial", "constant", "constant_with_warmup...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `create_repo`

Occurrences: 1

Context: ...          api = HfApi()             repo_id = api.create_repo(repo_name, exist_ok=True, token=args.hub_token).r...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `dataset_name`

Occurrences: 4

Context: ...it-b0",     )     parser.add_argument(         "--dataset_name",         type=str,         help="Name of the dat...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `datasets`

Occurrences: 8

Context: .../github.com/huggingface/transformers.git", #     "datasets >= 2.0.0", #     "torch >= 1.3", #     "accelerat...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `default_data_collator`

Occurrences: 3

Context: ...elForSemanticSegmentation,     SchedulerType,     default_data_collator,     get_scheduler, ) from transformers.utils imp...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `device_specific`

Occurrences: 2

Context: ...ed along, set the training seed now.     # We set device_specific to True as we want different data augmentation pe...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `do_reduce_labels`

Occurrences: 7

Context: ...antic",     )     parser.add_argument(         "--do_reduce_labels",         action="store_true",         help="Whet...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `end_training`

Occurrences: 1

Context: ...  accelerator.wait_for_everyone()     accelerator.end_training()   if __name__ == "__main__":     main() ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `eval_dataloader`

Occurrences: 4

Context: ...h_size=args.per_device_train_batch_size     )     eval_dataloader = DataLoader(         eval_dataset, collate_fn=de...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `eval_dataset`

Occurrences: 2

Context: ...with_transform(preprocess_train_batch_fn)         eval_dataset = dataset["validation"].with_transform(preprocess...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `eval_metrics`

Occurrences: 6

Context: ...    references=references,             )          eval_metrics = metric.compute(             num_labels=len(id2l...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `evaluate`

Occurrences: 3

Context: ... #     "torch >= 1.3", #     "accelerate", #     "evaluate"" #     "Pillow", #     "albumentations >= 1.4.16...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `example_batch`

Occurrences: 3

Context: ...orV2(),         ]     )      def preprocess_batch(example_batch, transforms: A.Compose):         pixel_values = [...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `exist_ok`

Occurrences: 3

Context: ...is not None:         os.makedirs(args.output_dir, exist_ok=True)      return args   def main():     args = p...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `experiment_config`

Occurrences: 4

Context: ... main process.     if args.with_tracking:         experiment_config = vars(args)         # TensorBoard cannot log Enu...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `folder_path`

Occurrences: 3

Context: ...s epoch {epoch}",                                 folder_path=args.output_dir,                                 ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ...model and image processor     config = AutoConfig.from_pretrained(         args.model_name_or_path, id2label=id2lab...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `functools`

Occurrences: 1

Context: ...t json import math import os import warnings from functools import partial from pathlib import Path  import a...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `gather_for_metrics`

Occurrences: 1

Context: ...            predictions, references = accelerator.gather_for_metrics((predictions, batch["labels"]))              metr...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `get_logger`

Occurrences: 2

Context: ...import Accelerator from accelerate.logging import get_logger from accelerate.utils import set_seed from albume...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `get_scheduler`

Occurrences: 2

Context: ...    SchedulerType,     default_data_collator,     get_scheduler, ) from transformers.utils import check_min_versi...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 10

Context: ...ochs.",     )     parser.add_argument(         "--gradient_accumulation_steps",         type=int,         default=1,         he...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `hf_hub_download`

Occurrences: 2

Context: ...t load_dataset from huggingface_hub import HfApi, hf_hub_download from torch.utils.data import DataLoader from tqdm...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `hub_model_id`

Occurrences: 2

Context: ...to the Hub.")     parser.add_argument(         "--hub_model_id", type=str, help="The name of the repository to k...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `hub_token`

Occurrences: 5

Context: ...l `output_dir`."     )     parser.add_argument("--hub_token", type=str, help="The token to use to push to the...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `huggingface.co`

Occurrences: 1

Context: ...th to a pretrained model or model identifier from huggingface.co/models.",         default="nvidia/mit-b0",     ) ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ToTensorV2 from datasets import load_dataset from huggingface_hub import HfApi, hf_hub_download from torch.utils.da...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `ignore_index`

Occurrences: 1

Context: ...            num_labels=len(id2label),             ignore_index=255,             reduce_labels=False,  # we've al...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `image_mean`

Occurrences: 2

Context: ....5),             A.Normalize(mean=image_processor.image_mean, std=image_processor.image_std, max_pixel_value=2...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `image_processor`

Occurrences: 13

Context: ...rust_remote_code=args.trust_remote_code     )     image_processor = AutoImageProcessor.from_pretrained(         arg...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `image_std`

Occurrences: 2

Context: ...n=image_processor.image_mean, std=image_processor.image_std, max_pixel_value=255.0, p=1.0),             ToTen...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `init_trackers`

Occurrences: 1

Context: ...ig["lr_scheduler_type"].value         accelerator.init_trackers("semantic_segmentation_no_trainer", experiment_co...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `is_dir`

Occurrences: 1

Context: ...s = [f.name for f in os.scandir(os.getcwd()) if f.is_dir()]             dirs.sort(key=os.path.getctime)   ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `is_local_main_process`

Occurrences: 3

Context: ...tate, main_process_only=False)     if accelerator.is_local_main_process:         datasets.utils.logging.set_verbosity_war...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `is_main_process`

Occurrences: 10

Context: ...Handle the repository creation     if accelerator.is_main_process:         if args.push_to_hub:             # Retri...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `json`

Occurrences: 6

Context: ...semantic segmentation."""  import argparse import json import math import os import warnings from functo...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `labels`

Occurrences: 21

Context: .../requirements.txt")   def reduce_labels_transform(labels: np.ndarray, **kwargs) -> np.ndarray:     """Set ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `learning_rate`

Occurrences: 2

Context: ...ader.",     )     parser.add_argument(         "--learning_rate",         type=float,         default=5e-5,      ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...ns.pytorch import ToTensorV2 from datasets import load_dataset from huggingface_hub import HfApi, hf_hub_downloa...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `load_state`

Occurrences: 1

Context: ...eckpoint: {checkpoint_path}")         accelerator.load_state(checkpoint_path)         # Extract `epoch_{i}` or...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `local`

Occurrences: 4

Context: ...e name of the repository to keep in sync with the local `output_dir`."     )     parser.add_argument("--h...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `log_with`

Occurrences: 1

Context: ...gs.with_tracking:         accelerator_log_kwargs["log_with"] = args.report_to         accelerator_log_kwargs...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `lr_scheduler`

Occurrences: 4

Context: ...poch         overrode_max_train_steps = True      lr_scheduler = get_scheduler(         name=args.lr_scheduler_t...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `lr_scheduler_type`

Occurrences: 4

Context: ...pass.",     )     parser.add_argument(         "--lr_scheduler_type",         type=SchedulerType,         default="po...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `main_process_first`

Occurrences: 1

Context: ... transforms=val_transforms)      with accelerator.main_process_first():         train_dataset = dataset["train"].with_...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `main_process_only`

Occurrences: 1

Context: ...r_log_kwargs)      logger.info(accelerator.state, main_process_only=False)     if accelerator.is_local_main_process: ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `math`

Occurrences: 5

Context: ...mentation."""  import argparse import json import math import os import warnings from functools import p...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `max_pixel_value`

Occurrences: 2

Context: ...cessor.image_mean, std=image_processor.image_std, max_pixel_value=255.0, p=1.0),             ToTensorV2(),         ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `max_train_steps`

Occurrences: 10

Context: ...to perform.")     parser.add_argument(         "--max_train_steps",         type=int,         default=None,        ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `mean_accuracy`

Occurrences: 2

Context: ...": eval_metrics["mean_iou"],                     "mean_accuracy": eval_metrics["mean_accuracy"],                 ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `mean_iou`

Occurrences: 3

Context: ... # Instantiate metric     metric = evaluate.load("mean_iou", cache_dir=args.cache_dir)      # We need to ini...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `min_height`

Occurrences: 1

Context: ...e it is ignored by loss             A.PadIfNeeded(min_height=height, min_width=width, border_mode=0, value=255...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `min_width`

Occurrences: 1

Context: ...loss             A.PadIfNeeded(min_height=height, min_width=width, border_mode=0, value=255, p=1.0),         ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `model_name_or_path`

Occurrences: 4

Context: ...tation task")     parser.add_argument(         "--model_name_or_path",         type=str,         help="Path to a pretr...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...r.is_local_main_process)):             with torch.no_grad():                 outputs = model(**batch)      ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...       eval_metrics = metric.compute(             num_labels=len(id2label),             ignore_index=255,     ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `num_processes`

Occurrences: 3

Context: ..._warmup_steps=args.num_warmup_steps * accelerator.num_processes,         num_training_steps=args.max_train_steps ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `num_train_epochs`

Occurrences: 9

Context: ...damW optimizer",     )     parser.add_argument("--num_train_epochs", type=int, default=3, help="Total number of trai...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `num_training_steps`

Occurrences: 1

Context: ...warmup_steps * accelerator.num_processes,         num_training_steps=args.max_train_steps         if overrode_max_trai...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `num_update_steps_per_epoch`

Occurrences: 6

Context: ...g steps.     overrode_max_train_steps = False     num_update_steps_per_epoch = math.ceil(len(train_dataloader) / args.gradient...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `num_warmup_steps`

Occurrences: 3

Context: ...rmup"],     )     parser.add_argument(         "--num_warmup_steps", type=int, default=0, help="Number of steps for ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...tions as A import datasets import evaluate import numpy as np import torch from accelerate import Acceler...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `output_dir`

Occurrences: 34

Context: ...e lr scheduler."     )     parser.add_argument("--output_dir", type=str, default=None, help="Where to store th...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `overall_accuracy`

Occurrences: 2

Context: ...al_metrics["mean_accuracy"],                     "overall_accuracy": eval_metrics["overall_accuracy"],              ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `overrode_max_train_steps`

Occurrences: 4

Context: ...and math around the number of training steps.     overrode_max_train_steps = False     num_update_steps_per_epoch = math.cei...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `parse_args`

Occurrences: 3

Context: ...bels[labels == 254] = 255     return labels   def parse_args():     parser = argparse.ArgumentParser(descripti...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `partial`

Occurrences: 4

Context: ...h import os import warnings from functools import partial from pathlib import Path  import albumentations a...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...mport warnings from functools import partial from pathlib import Path  import albumentations as A import da...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 2

Context: ...ader.",     )     parser.add_argument(         "--per_device_eval_batch_size",         type=int,         default=8,         he...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 4

Context: ...ched.",     )     parser.add_argument(         "--per_device_train_batch_size",         type=int,         default=8,         he...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ...y "image" and "label" need to be present)     if "pixel_values" in dataset["train"].column_names:         datase...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `preprocess_batch`

Occurrences: 3

Context: ...           ToTensorV2(),         ]     )      def preprocess_batch(example_batch, transforms: A.Compose):         pi...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `preprocess_train_batch_fn`

Occurrences: 2

Context: ...t,     # so we use partial to pass transforms     preprocess_train_batch_fn = partial(preprocess_batch, transforms=train_tran...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `preprocess_val_batch_fn`

Occurrences: 2

Context: ...reprocess_batch, transforms=train_transforms)     preprocess_val_batch_fn = partial(preprocess_batch, transforms=val_transf...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `progress_bar`

Occurrences: 4

Context: ...y show the progress bar once on each machine.     progress_bar = tqdm(range(args.max_train_steps), disable=not a...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `project_dir`

Occurrences: 1

Context: ... = args.report_to         accelerator_log_kwargs["project_dir"] = args.output_dir      accelerator = Accelerato...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `push_to_hub`

Occurrences: 7

Context: ...producible training.")     parser.add_argument("--push_to_hub", action="store_true", help="Whether or not to pu...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `reduce_labels`

Occurrences: 7

Context: ... 255.",     )     parser.add_argument(         "--reduce_labels",         action="store_true",         help="Whet...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `reduce_labels_transform`

Occurrences: 3

Context: ...ch/semantic-segmentation/requirements.txt")   def reduce_labels_transform(labels: np.ndarray, **kwargs) -> np.ndarray:     ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `rename_columns`

Occurrences: 2

Context: ...["train"].column_names:         dataset = dataset.rename_columns({"pixel_values": "image"})     if "annotation" in...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `repo_id`

Occurrences: 12

Context: ...ute().name             # Create repo and retrieve repo_id             api = HfApi()             repo_id = a...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `repo_name`

Occurrences: 5

Context: ...args.push_to_hub:             # Retrieve of infer repo_name             repo_name = args.hub_model_id        ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `repo_type`

Occurrences: 4

Context: ...json.load(open(hf_hub_download(repo_id, filename, repo_type="dataset")))     id2label = {int(k): v for k, v i...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `report_to`

Occurrences: 2

Context: ...ging.",     )     parser.add_argument(         "--report_to",         type=str,         default="all",       ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   # Will error if the minimal version of Transfor...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 7

Context: ...poch.",     )     parser.add_argument(         "--resume_from_checkpoint",         type=str,         default=None,        ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `resume_step`

Occurrences: 7

Context: ...difference.replace("epoch_", "")) + 1             resume_step = None             completed_steps = starting_epo...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `save_function`

Occurrences: 3

Context: ...ator.is_main_process,                             save_function=accelerator.save,                         )      ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `save_pretrained`

Occurrences: 6

Context: ...el(model)                         unwrapped_model.save_pretrained(                             args.output_dir,    ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `save_state`

Occurrences: 2

Context: ..._dir, output_dir)                     accelerator.save_state(output_dir)                      if args.push_to_...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `semantic_segmentation_no_trainer`

Occurrences: 1

Context: ...r_type"].value         accelerator.init_trackers("semantic_segmentation_no_trainer", experiment_config)      # Train!     total_batc...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...ng import get_logger from accelerate.utils import set_seed from albumentations.pytorch import ToTensorV2 fro...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `set_verbosity_error`

Occurrences: 2

Context: ...y_info()     else:         datasets.utils.logging.set_verbosity_error()         transformers.utils.logging.set_verbosit...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...sity_warning()         transformers.utils.logging.set_verbosity_info()     else:         datasets.utils.logging.set_ve...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `set_verbosity_warning`

Occurrences: 1

Context: ...ocal_main_process:         datasets.utils.logging.set_verbosity_warning()         transformers.utils.logging.set_verbosit...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `shortest_edge`

Occurrences: 5

Context: ...s to be applied to each image and target.     if "shortest_edge" in image_processor.size:         # We instead se...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `skip_first_batches`

Occurrences: 1

Context: ...point             active_dataloader = accelerator.skip_first_batches(train_dataloader, resume_step)         else:     ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `starting_epoch`

Occurrences: 7

Context: ...s_local_main_process)     completed_steps = 0     starting_epoch = 0      # Potentially load in the weights and st...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `store_true`

Occurrences: 5

Context: ...nt(         "--do_reduce_labels",         action="store_true",         help="Whether or not to reduce all labe...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `sync_gradients`

Occurrences: 2

Context: ...step behind the scenes             if accelerator.sync_gradients:                 progress_bar.update(1)          ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `torch`

Occurrences: 10

Context: ...nsformers.git", #     "datasets >= 2.0.0", #     "torch >= 1.3", #     "accelerate", #     "evaluate"" # ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...uggingface_hub import HfApi, hf_hub_download from torch.utils.data import DataLoader from tqdm.auto import tqdm  imp...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `total_batch_size`

Occurrences: 2

Context: ...no_trainer", experiment_config)      # Train!     total_batch_size = args.per_device_train_batch_size * accelerator....

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `total_loss`

Occurrences: 3

Context: ...rain()         if args.with_tracking:             total_loss = 0         if args.resume_from_checkpoint and ep...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `tqdm`

Occurrences: 4

Context: ...load from torch.utils.data import DataLoader from tqdm.auto import tqdm  import transformers from transf...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `tqdm.auto`

Occurrences: 1

Context: ...load from torch.utils.data import DataLoader from tqdm.auto import tqdm  import transformers from transformer...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `train_dataloader`

Occurrences: 10

Context: ...on"].with_transform(preprocess_val_batch_fn)      train_dataloader = DataLoader(         train_dataset, shuffle=True...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `train_dataset`

Occurrences: 3

Context: ...   with accelerator.main_process_first():         train_dataset = dataset["train"].with_transform(preprocess_trai...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `train_loss`

Occurrences: 1

Context: ...metrics["overall_accuracy"],                     "train_loss": total_loss.item() / len(train_dataloader),     ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `train_test_split`

Occurrences: 1

Context: ...val_split > 0.0:         split = dataset["train"].train_test_split(args.train_val_split)         dataset["train"] = ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `train_transforms`

Occurrences: 2

Context: ...size["height"], image_processor.size["width"]     train_transforms = A.Compose(         [             A.Lambda(name=...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `train_val_split`

Occurrences: 6

Context: ... 255.",     )     parser.add_argument(         "--train_val_split",         type=float,         default=0.15,      ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `training_difference`

Occurrences: 4

Context: ...      # Extract `epoch_{i}` or `step_{i}`         training_difference = os.path.splitext(path)[0]          if "epoch" i...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `transformers`

Occurrences: 9

Context: ... License.  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `transformers.utils`

Occurrences: 4

Context: ... default_data_collator,     get_scheduler, ) from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   # Will error if the mini...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `trust_remote_code`

Occurrences: 9

Context: ... Model Hub.")     parser.add_argument(         "--trust_remote_code",         action="store_true",         help=(    ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `unwrap_model`

Occurrences: 3

Context: ...                    unwrapped_model = accelerator.unwrap_model(model)                         unwrapped_model.sa...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `unwrapped_model`

Occurrences: 6

Context: ...rator.wait_for_everyone()                         unwrapped_model = accelerator.unwrap_model(model)                ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `upload_folder`

Occurrences: 3

Context: ...(args.output_dir)                             api.upload_folder(                                 commit_message=f...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `upsampled_logits`

Occurrences: 2

Context: ...            outputs = model(**batch)              upsampled_logits = torch.nn.functional.interpolate(               ...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `val_transforms`

Occurrences: 2

Context: ...0),             ToTensorV2(),         ]     )     val_transforms = A.Compose(         [             A.Lambda(name=...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `wait_for_everyone`

Occurrences: 5

Context: ...s(args.output_dir, exist_ok=True)     accelerator.wait_for_everyone()      # Load dataset     # In distributed traini...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...argparse import json import math import os import warnings from functools import partial from pathlib import...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `with_tracking`

Occurrences: 9

Context: ...lder.",     )     parser.add_argument(         "--with_tracking",         required=False,         action="store_t...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `with_transform`

Occurrences: 2

Context: ...first():         train_dataset = dataset["train"].with_transform(preprocess_train_batch_fn)         eval_dataset =...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

### `zero_grad`

Occurrences: 1

Context: ...    lr_scheduler.step()                 optimizer.zero_grad()              # Checks if the accelerator has pe...

[View in documentation](run_semantic_segmentation_no_trainer.py_docs.md)

