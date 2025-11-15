# Keywords: run_image_classification_no_trainer.py

**File**: `examples/pytorch/image-classification/run_image_classification_no_trainer.py`
**Keywords extracted**: 161

---

## Keyword Index

### `Accelerator`

Occurrences: 3

Context: ...port evaluate import torch from accelerate import Accelerator from accelerate.logging import get_logger from ac...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ...s.txt")   def parse_args():     parser = argparse.ArgumentParser(description="Fine-tune a Transformers model on an...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `AutoConfig`

Occurrences: 2

Context: ...qdm  import transformers from transformers import AutoConfig, AutoImageProcessor, AutoModelForImageClassificat...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...transformers from transformers import AutoConfig, AutoImageProcessor, AutoModelForImageClassification, SchedulerType, ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `AutoModelForImageClassification`

Occurrences: 2

Context: ...ansformers import AutoConfig, AutoImageProcessor, AutoModelForImageClassification, SchedulerType, get_scheduler from transformers.u...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `CenterCrop`

Occurrences: 2

Context: ...taLoader from torchvision.transforms import (     CenterCrop,     Compose,     Lambda,     Normalize,     Rand...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `DataLoader`

Occurrences: 3

Context: ...ace_hub import HfApi from torch.utils.data import DataLoader from torchvision.transforms import (     CenterCr...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `DataLoaders`

Occurrences: 1

Context: ...alidation"].with_transform(preprocess_val)      # DataLoaders creation:     def collate_fn(examples):         p...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ...s import load_dataset from huggingface_hub import HfApi from torch.utils.data import DataLoader from torc...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...decay and the other not.     no_decay = ["bias", "LayerNorm.weight"]     optimizer_grouped_parameters = [    ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `Path`

Occurrences: 3

Context: ...logging import math import os from pathlib import Path  import datasets import evaluate import torch fro...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `RandomHorizontalFlip`

Occurrences: 2

Context: ...Crop,     Compose,     Lambda,     Normalize,     RandomHorizontalFlip,     RandomResizedCrop,     Resize,     ToTensor,...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `RandomResizedCrop`

Occurrences: 2

Context: ...bda,     Normalize,     RandomHorizontalFlip,     RandomResizedCrop,     Resize,     ToTensor, ) from tqdm.auto impor...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `SchedulerType`

Occurrences: 2

Context: ...oImageProcessor, AutoModelForImageClassification, SchedulerType, get_scheduler from transformers.utils import che...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `TensorBoard`

Occurrences: 1

Context: ...         experiment_config = vars(args)         # TensorBoard cannot log Enums, need the raw value         expe...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `ToTensor`

Occurrences: 3

Context: ...ontalFlip,     RandomResizedCrop,     Resize,     ToTensor, ) from tqdm.auto import tqdm  import transformer...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...ne and args.validation_dir is None:         raise ValueError("Need either a dataset name or a training/validat...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `accelerate`

Occurrences: 4

Context: .../github.com/huggingface/transformers.git", #     "accelerate>=0.12.0", #     "torch>=1.5.0", #     "torchvisio...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `accelerate.logging`

Occurrences: 1

Context: ...ort torch from accelerate import Accelerator from accelerate.logging import get_logger from accelerate.utils import se...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...or from accelerate.logging import get_logger from accelerate.utils import set_seed from datasets import load_dataset...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `accelerator_log_kwargs`

Occurrences: 4

Context: ...l supported trackers     # in the environment     accelerator_log_kwargs = {}      if args.with_tracking:         accelera...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `active_dataloader`

Occurrences: 3

Context: ...oader when resuming from a checkpoint             active_dataloader = accelerator.skip_first_batches(train_dataloader...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `add_argument`

Occurrences: 29

Context: ...l on an image classification dataset")     parser.add_argument(         "--dataset_name",         type=str,     ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `add_batch`

Occurrences: 1

Context: ...predictions, batch["labels"]))             metric.add_batch(                 predictions=predictions,        ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `all_results`

Occurrences: 3

Context: ...ken=args.hub_token,                 )             all_results = {f"eval_{k}": v for k, v in eval_metric.items()...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...lassification leveraging 🤗 Accelerate."""  import argparse import json import logging import math import os ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...ain_dataset, shuffle=True, collate_fn=collate_fn, batch_size=args.per_device_train_batch_size     )     eval_d...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...ype, get_scheduler from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `checkpoint`

Occurrences: 6

Context: ...     help="If the training should continue from a checkpoint folder.",     )     parser.add_argument(         ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ...or args.resume_from_checkpoint != "":             checkpoint_path = args.resume_from_checkpoint             path = ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `checkpointing_steps`

Occurrences: 10

Context: ...     ),     )     parser.add_argument(         "--checkpointing_steps",         type=str,         default=None,        ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `collate_fn`

Occurrences: 5

Context: ...process_val)      # DataLoaders creation:     def collate_fn(examples):         pixel_values = torch.stack([ex...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `column_names`

Occurrences: 2

Context: ...der.      dataset_column_names = dataset["train"].column_names if "train" in dataset else dataset["validation"]....

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `comet_ml`

Occurrences: 1

Context: ... are `"tensorboard"`,'             ' `"wandb"`, `"comet_ml"` and `"clearml"`. Use `"all"` (default) to repor...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `commit_message`

Occurrences: 3

Context: ...pi.upload_folder(                                 commit_message=f"Training in progress epoch {epoch}",           ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `completed_steps`

Occurrences: 10

Context: ...isable=not accelerator.is_local_main_process)     completed_steps = 0     starting_epoch = 0     # Potentially load...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `constant_with_warmup`

Occurrences: 1

Context: ...cosine_with_restarts", "polynomial", "constant", "constant_with_warmup"],     )     parser.add_argument(         "--num_...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `cosine_with_restarts`

Occurrences: 1

Context: ...e to use.",         choices=["linear", "cosine", "cosine_with_restarts", "polynomial", "constant", "constant_with_warmup...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `create_repo`

Occurrences: 1

Context: ...          api = HfApi()             repo_id = api.create_repo(repo_name, exist_ok=True, token=args.hub_token).r...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `data_files`

Occurrences: 5

Context: ...te_code=args.trust_remote_code)     else:         data_files = {}         if args.train_dir is not None:      ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `dataset_column_names`

Occurrences: 5

Context: ...atasets/v2.0.0/en/image_process#imagefolder.      dataset_column_names = dataset["train"].column_names if "train" in dat...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `dataset_name`

Occurrences: 6

Context: ...ion dataset")     parser.add_argument(         "--dataset_name",         type=str,         default="cifar10",   ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `datasets`

Occurrences: 11

Context: ...torch>=1.5.0", #     "torchvision>=0.6.0", #     "datasets>=2.14.0", #     "evaluate", #     "scikit-learn",...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `end_training`

Occurrences: 1

Context: ...  accelerator.wait_for_everyone()     accelerator.end_training()   if __name__ == "__main__":     main() ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `eval_dataloader`

Occurrences: 4

Context: ...h_size=args.per_device_train_batch_size     )     eval_dataloader = DataLoader(eval_dataset, collate_fn=collate_fn,...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `eval_dataset`

Occurrences: 2

Context: ...)         # Set the validation transforms         eval_dataset = dataset["validation"].with_transform(preprocess...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `eval_metric`

Occurrences: 4

Context: ...    references=references,             )          eval_metric = metric.compute()         logger.info(f"epoch {e...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `evaluate`

Occurrences: 3

Context: ...hvision>=0.6.0", #     "datasets>=2.14.0", #     "evaluate", #     "scikit-learn", # ] # ///  """Finetuning ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `example_batch`

Occurrences: 8

Context: ...malize,         ]     )      def preprocess_train(example_batch):         """Apply _train_transforms across a bat...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `exist_ok`

Occurrences: 3

Context: ...is not None:         os.makedirs(args.output_dir, exist_ok=True)      return args   def main():     args = p...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `experiment_config`

Occurrences: 4

Context: ... main process.     if args.with_tracking:         experiment_config = vars(args)         # TensorBoard cannot log Enu...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `finetuning_task`

Occurrences: 1

Context: ...abel=id2label,         label2id=label2id,         finetuning_task="image-classification",         trust_remote_code...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `folder_path`

Occurrences: 3

Context: ...s epoch {epoch}",                                 folder_path=args.output_dir,                                 ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...ocessor     #     # In distributed training, the .from_pretrained methods guarantee that only one local process can...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...trained(         args.model_name_or_path,         from_tf=bool(".ckpt" in args.model_name_or_path),        ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `gather_for_metrics`

Occurrences: 1

Context: ...            predictions, references = accelerator.gather_for_metrics((predictions, batch["labels"]))             metri...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `get_logger`

Occurrences: 2

Context: ...import Accelerator from accelerate.logging import get_logger from accelerate.utils import set_seed from datase...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `get_scheduler`

Occurrences: 2

Context: ..., AutoModelForImageClassification, SchedulerType, get_scheduler from transformers.utils import check_min_version ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 10

Context: ...ochs.",     )     parser.add_argument(         "--gradient_accumulation_steps",         type=int,         default=1,         he...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `hub_model_id`

Occurrences: 2

Context: ...to the Hub.")     parser.add_argument(         "--hub_model_id", type=str, help="The name of the repository to k...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `hub_token`

Occurrences: 5

Context: ...l `output_dir`."     )     parser.add_argument("--hub_token", type=str, help="The token to use to push to the...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `huggingface.co`

Occurrences: 2

Context: ...Path to pretrained model or model identifier from huggingface.co/models.",         default="google/vit-base-patch1...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...t set_seed from datasets import load_dataset from huggingface_hub import HfApi from torch.utils.data import DataLoa...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 3

Context: ...     ),     )     parser.add_argument(         "--ignore_mismatched_sizes",         action="store_true",         help="Whet...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `image_classification_no_trainer`

Occurrences: 1

Context: ...r_type"].value         accelerator.init_trackers("image_classification_no_trainer", experiment_config)      # Get the metric functi...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `image_column_name`

Occurrences: 7

Context: ...rent.",     )     parser.add_argument(         "--image_column_name",         type=str,         default="image",     ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `image_mean`

Occurrences: 2

Context: ...malize = (         Normalize(mean=image_processor.image_mean, std=image_processor.image_std)         if hasatt...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `image_process`

Occurrences: 1

Context: ... # https://huggingface.co/docs/datasets/v2.0.0/en/image_process#imagefolder.      dataset_column_names = dataset[...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `image_processor`

Occurrences: 12

Context: ...ust_remote_code=args.trust_remote_code,     )     image_processor = AutoImageProcessor.from_pretrained(         arg...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `image_std`

Occurrences: 2

Context: ...n=image_processor.image_mean, std=image_processor.image_std)         if hasattr(image_processor, "image_mean"...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `init_trackers`

Occurrences: 1

Context: ...ig["lr_scheduler_type"].value         accelerator.init_trackers("image_classification_no_trainer", experiment_con...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `is_dir`

Occurrences: 1

Context: ...s = [f.name for f in os.scandir(os.getcwd()) if f.is_dir()]             dirs.sort(key=os.path.getctime)   ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `is_local_main_process`

Occurrences: 2

Context: ...tate, main_process_only=False)     if accelerator.is_local_main_process:         datasets.utils.logging.set_verbosity_war...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `is_main_process`

Occurrences: 10

Context: ...Handle the repository creation     if accelerator.is_main_process:         if args.push_to_hub:             # Retri...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `json`

Occurrences: 3

Context: ...veraging 🤗 Accelerate."""  import argparse import json import logging import math import os from pathlib...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `label_column_name`

Occurrences: 7

Context: ...age'.",     )     parser.add_argument(         "--label_column_name",         type=str,         default="label",     ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `learning_rate`

Occurrences: 2

Context: ...ader.",     )     parser.add_argument(         "--learning_rate",         type=float,         default=5e-5,      ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `load_dataset`

Occurrences: 4

Context: ...lerate.utils import set_seed from datasets import load_dataset from huggingface_hub import HfApi from torch.util...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `load_state`

Occurrences: 1

Context: ...eckpoint: {checkpoint_path}")         accelerator.load_state(checkpoint_path)         # Extract `epoch_{i}` or...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `log_with`

Occurrences: 1

Context: ...gs.with_tracking:         accelerator_log_kwargs["log_with"] = args.report_to         accelerator_log_kwargs...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `logging`

Occurrences: 9

Context: ...ccelerate."""  import argparse import json import logging import math import os from pathlib import Path  i...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `lr_scheduler`

Occurrences: 4

Context: ...poch         overrode_max_train_steps = True      lr_scheduler = get_scheduler(         name=args.lr_scheduler_t...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `lr_scheduler_type`

Occurrences: 4

Context: ...pass.",     )     parser.add_argument(         "--lr_scheduler_type",         type=SchedulerType,         default="li...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `main_process_first`

Occurrences: 1

Context: ...       return example_batch      with accelerator.main_process_first():         if args.max_train_samples is not None:...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `main_process_only`

Occurrences: 1

Context: ...ng.INFO,     )     logger.info(accelerator.state, main_process_only=False)     if accelerator.is_local_main_process: ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `math`

Occurrences: 5

Context: ...import argparse import json import logging import math import os from pathlib import Path  import datase...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `max_eval_samples`

Occurrences: 3

Context: ...     ),     )     parser.add_argument(         "--max_eval_samples",         type=int,         default=None,        ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `max_train_samples`

Occurrences: 3

Context: ...ation data.")     parser.add_argument(         "--max_train_samples",         type=int,         default=None,        ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `max_train_steps`

Occurrences: 10

Context: ...to perform.")     parser.add_argument(         "--max_train_steps",         type=int,         default=None,        ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `model_name_or_path`

Occurrences: 5

Context: ...ation",     )     parser.add_argument(         "--model_name_or_path",         type=str,         help="Path to pretrai...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `named_parameters`

Occurrences: 2

Context: ...     {             "params": [p for n, p in model.named_parameters() if not any(nd in n for nd in no_decay)],       ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `no_decay`

Occurrences: 3

Context: ...ups, one with weight decay and the other not.     no_decay = ["bias", "LayerNorm.weight"]     optimizer_grou...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...numerate(eval_dataloader):             with torch.no_grad():                 outputs = model(**batch)      ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...trained(         args.model_name_or_path,         num_labels=len(labels),         id2label=id2label,         l...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `num_processes`

Occurrences: 3

Context: ..._warmup_steps=args.num_warmup_steps * accelerator.num_processes,         num_training_steps=args.max_train_steps ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `num_train_epochs`

Occurrences: 9

Context: ...Weight decay to use.")     parser.add_argument("--num_train_epochs", type=int, default=3, help="Total number of trai...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `num_training_steps`

Occurrences: 1

Context: ...warmup_steps * accelerator.num_processes,         num_training_steps=args.max_train_steps         if overrode_max_trai...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `num_update_steps_per_epoch`

Occurrences: 6

Context: ...g steps.     overrode_max_train_steps = False     num_update_steps_per_epoch = math.ceil(len(train_dataloader) / args.gradient...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `num_warmup_steps`

Occurrences: 3

Context: ...rmup"],     )     parser.add_argument(         "--num_warmup_steps", type=int, default=0, help="Number of steps for ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `optimizer_grouped_parameters`

Occurrences: 2

Context: ....     no_decay = ["bias", "LayerNorm.weight"]     optimizer_grouped_parameters = [         {             "params": [p for n, p i...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `output_dir`

Occurrences: 34

Context: ...e lr scheduler."     )     parser.add_argument("--output_dir", type=str, default=None, help="Where to store th...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `overrode_max_train_steps`

Occurrences: 4

Context: ...and math around the number of training steps.     overrode_max_train_steps = False     num_update_steps_per_epoch = math.cei...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `parse_args`

Occurrences: 3

Context: ...rch/image-classification/requirements.txt")   def parse_args():     parser = argparse.ArgumentParser(descripti...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...rt json import logging import math import os from pathlib import Path  import datasets import evaluate impo...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 2

Context: ...ader.",     )     parser.add_argument(         "--per_device_eval_batch_size",         type=int,         default=8,         he...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 4

Context: ...in21k",     )     parser.add_argument(         "--per_device_train_batch_size",         type=int,         default=8,         he...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ...nsforms across a batch."""         example_batch["pixel_values"] = [             train_transforms(image.convert(...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `preprocess_train`

Occurrences: 2

Context: ...,             normalize,         ]     )      def preprocess_train(example_batch):         """Apply _train_transform...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `preprocess_val`

Occurrences: 2

Context: ...]         ]         return example_batch      def preprocess_val(example_batch):         """Apply _val_transforms ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `progress_bar`

Occurrences: 4

Context: ...y show the progress bar once on each machine.     progress_bar = tqdm(range(args.max_train_steps), disable=not a...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `project_dir`

Occurrences: 1

Context: ... = args.report_to         accelerator_log_kwargs["project_dir"] = args.output_dir      accelerator = Accelerato...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `push_to_hub`

Occurrences: 7

Context: ...producible training.")     parser.add_argument("--push_to_hub", action="store_true", help="Whether or not to pu...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `repo_id`

Occurrences: 9

Context: ...ute().name             # Create repo and retrieve repo_id             api = HfApi()             repo_id = a...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `repo_name`

Occurrences: 5

Context: ...args.push_to_hub:             # Retrieve of infer repo_name             repo_name = args.hub_model_id        ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `repo_type`

Occurrences: 3

Context: ... repo_id=repo_id,                                 repo_type="model",                                 token=ar...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `report_to`

Occurrences: 2

Context: ...ging.",     )     parser.add_argument(         "--report_to",         type=str,         default="all",       ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   # Will error if the minimal version of Transfor...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 7

Context: ...poch.",     )     parser.add_argument(         "--resume_from_checkpoint",         type=str,         default=None,        ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `resume_step`

Occurrences: 7

Context: ...difference.replace("epoch_", "")) + 1             resume_step = None             completed_steps = starting_epo...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `save_function`

Occurrences: 3

Context: ...ator.is_main_process,                             save_function=accelerator.save,                         )      ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `save_pretrained`

Occurrences: 6

Context: ...el(model)                         unwrapped_model.save_pretrained(                             args.output_dir,    ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `save_state`

Occurrences: 2

Context: ..._dir, output_dir)                     accelerator.save_state(output_dir)                      if args.push_to_...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...ng import get_logger from accelerate.utils import set_seed from datasets import load_dataset from huggingfac...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `set_verbosity_error`

Occurrences: 2

Context: ...y_info()     else:         datasets.utils.logging.set_verbosity_error()         transformers.utils.logging.set_verbosit...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...sity_warning()         transformers.utils.logging.set_verbosity_info()     else:         datasets.utils.logging.set_ve...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `set_verbosity_warning`

Occurrences: 1

Context: ...ocal_main_process:         datasets.utils.logging.set_verbosity_warning()         transformers.utils.logging.set_verbosit...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `shortest_edge`

Occurrences: 2

Context: ...n transforms to be applied to each image.     if "shortest_edge" in image_processor.size:         size = image_pr...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `skip_first_batches`

Occurrences: 1

Context: ...point             active_dataloader = accelerator.skip_first_batches(train_dataloader, resume_step)         else:     ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `starting_epoch`

Occurrences: 7

Context: ...s_local_main_process)     completed_steps = 0     starting_epoch = 0     # Potentially load in the weights and sta...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `store_true`

Occurrences: 4

Context: ...     parser.add_argument("--push_to_hub", action="store_true", help="Whether or not to push the model to the H...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `sync_gradients`

Occurrences: 2

Context: ...step behind the scenes             if accelerator.sync_gradients:                 progress_bar.update(1)          ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `torch`

Occurrences: 7

Context: ...sformers.git", #     "accelerate>=0.12.0", #     "torch>=1.5.0", #     "torchvision>=0.6.0", #     "datas...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...ad_dataset from huggingface_hub import HfApi from torch.utils.data import DataLoader from torchvision.transforms imp...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `torchvision.transforms`

Occurrences: 1

Context: ...fApi from torch.utils.data import DataLoader from torchvision.transforms import (     CenterCrop,     Compose,     Lambda,...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `total_batch_size`

Occurrences: 2

Context: ...ric = evaluate.load("accuracy")      # Train!     total_batch_size = args.per_device_train_batch_size * accelerator....

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `total_loss`

Occurrences: 3

Context: ...rain()         if args.with_tracking:             total_loss = 0         if args.resume_from_checkpoint and ep...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `tqdm`

Occurrences: 3

Context: ...ndomResizedCrop,     Resize,     ToTensor, ) from tqdm.auto import tqdm  import transformers from transf...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `tqdm.auto`

Occurrences: 1

Context: ...ndomResizedCrop,     Resize,     ToTensor, ) from tqdm.auto import tqdm  import transformers from transformer...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `train_dataloader`

Occurrences: 10

Context: ...xel_values": pixel_values, "labels": labels}      train_dataloader = DataLoader(         train_dataset, shuffle=True...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `train_dataset`

Occurrences: 3

Context: ...s))         # Set the training transforms         train_dataset = dataset["train"].with_transform(preprocess_trai...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `train_dir`

Occurrences: 4

Context: ...et)."         ),     )     parser.add_argument("--train_dir", type=str, default=None, help="A folder containi...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `train_loss`

Occurrences: 1

Context: ...    "accuracy": eval_metric,                     "train_loss": total_loss.item() / len(train_dataloader),     ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `train_test_split`

Occurrences: 1

Context: ...val_split > 0.0:         split = dataset["train"].train_test_split(args.train_val_split)         dataset["train"] = ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `train_transforms`

Occurrences: 2

Context: ..._std")         else Lambda(lambda x: x)     )     train_transforms = Compose(         [             RandomResizedCro...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `train_val_split`

Occurrences: 6

Context: ...     ),     )     parser.add_argument(         "--train_val_split",         type=float,         default=0.15,      ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `training_difference`

Occurrences: 4

Context: ...      # Extract `epoch_{i}` or `step_{i}`         training_difference = os.path.splitext(path)[0]          if "epoch" i...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `transformers`

Occurrences: 8

Context: ... License.  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `transformers.utils`

Occurrences: 4

Context: ...Classification, SchedulerType, get_scheduler from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   # Will error if the mini...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `trust_remote_code`

Occurrences: 9

Context: ... Model Hub.")     parser.add_argument(         "--trust_remote_code",         action="store_true",         help=(    ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `unwrap_model`

Occurrences: 3

Context: ...                    unwrapped_model = accelerator.unwrap_model(model)                         unwrapped_model.sa...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `unwrapped_model`

Occurrences: 6

Context: ...rator.wait_for_everyone()                         unwrapped_model = accelerator.unwrap_model(model)                ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `upload_folder`

Occurrences: 3

Context: ...(args.output_dir)                             api.upload_folder(                                 commit_message=f...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `val_transforms`

Occurrences: 2

Context: ...sor(),             normalize,         ]     )     val_transforms = Compose(         [             Resize(size),   ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `validation_dir`

Occurrences: 4

Context: ...g the training data.")     parser.add_argument("--validation_dir", type=str, default=None, help="A folder containi...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `wait_for_everyone`

Occurrences: 5

Context: ...s(args.output_dir, exist_ok=True)     accelerator.wait_for_everyone()      # Get the datasets: you can either provide...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `weight_decay`

Occurrences: 4

Context: ...eriod) to use.",     )     parser.add_argument("--weight_decay", type=float, default=0.0, help="Weight decay to ...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `with_tracking`

Occurrences: 9

Context: ...lder.",     )     parser.add_argument(         "--with_tracking",         action="store_true",         help="Whet...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `with_transform`

Occurrences: 2

Context: ...ansforms         train_dataset = dataset["train"].with_transform(preprocess_train)         if args.max_eval_sample...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

### `zero_grad`

Occurrences: 1

Context: ...    lr_scheduler.step()                 optimizer.zero_grad()              # Checks if the accelerator has pe...

[View in documentation](run_image_classification_no_trainer.py_docs.md)

