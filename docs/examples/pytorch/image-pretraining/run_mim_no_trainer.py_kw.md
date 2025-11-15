# Keywords: run_mim_no_trainer.py

**File**: `examples/pytorch/image-pretraining/run_mim_no_trainer.py`
**Keywords extracted**: 181

---

## Keyword Index

### `Accelerator`

Occurrences: 3

Context: ...t numpy as np import torch from accelerate import Accelerator, DistributedType from accelerate.utils import set...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ...LASSES)   def parse_args():     parser = argparse.ArgumentParser(         description="Finetune a transformers mod...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `AutoConfig`

Occurrences: 3

Context: ...     MODEL_FOR_MASKED_IMAGE_MODELING_MAPPING,     AutoConfig,     AutoImageProcessor,     AutoModelForMaskedIm...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `AutoImageProcessor`

Occurrences: 3

Context: ...ASKED_IMAGE_MODELING_MAPPING,     AutoConfig,     AutoImageProcessor,     AutoModelForMaskedImageModeling,     Schedul...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `AutoModelForMaskedImageModeling`

Occurrences: 4

Context: ...PING,     AutoConfig,     AutoImageProcessor,     AutoModelForMaskedImageModeling,     SchedulerType,     get_scheduler, ) from tra...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `Compose`

Occurrences: 2

Context: ...ort DataLoader from torchvision.transforms import Compose, Lambda, Normalize, RandomHorizontalFlip, RandomR...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `DataLoader`

Occurrences: 3

Context: ...ace_hub import HfApi from torch.utils.data import DataLoader from torchvision.transforms import Compose, Lambd...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `DataLoaders`

Occurrences: 1

Context: ...idation"].set_transform(preprocess_images)      # DataLoaders creation:     train_dataloader = DataLoader(     ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `DistributedType`

Occurrences: 2

Context: ... import torch from accelerate import Accelerator, DistributedType from accelerate.utils import set_seed from datase...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ...s import load_dataset from huggingface_hub import HfApi from torch.utils.data import DataLoader from torc...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...#!/usr/bin/env python # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `LayerNorm`

Occurrences: 1

Context: ...decay and the other not.     no_decay = ["bias", "LayerNorm.weight"]     optimizer_grouped_parameters = [    ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `MaskGenerator`

Occurrences: 2

Context: ...push_to_hub` is passed."      return args   class MaskGenerator:     """     A class to generate boolean masks fo...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `Path`

Occurrences: 2

Context: ...logging import math import os from pathlib import Path  import datasets import numpy as np import torch ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `RandomHorizontalFlip`

Occurrences: 2

Context: ...ion.transforms import Compose, Lambda, Normalize, RandomHorizontalFlip, RandomResizedCrop, ToTensor from tqdm.auto impor...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `RandomResizedCrop`

Occurrences: 2

Context: ...Compose, Lambda, Normalize, RandomHorizontalFlip, RandomResizedCrop, ToTensor from tqdm.auto import tqdm  import tran...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `SchedulerType`

Occurrences: 2

Context: ...ocessor,     AutoModelForMaskedImageModeling,     SchedulerType,     get_scheduler, ) from transformers.utils imp...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `TensorBoard`

Occurrences: 1

Context: ...         experiment_config = vars(args)         # TensorBoard cannot log Enums, need the raw value         expe...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `ToTensor`

Occurrences: 2

Context: ...rmalize, RandomHorizontalFlip, RandomResizedCrop, ToTensor from tqdm.auto import tqdm  import transformers f...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...ze % self.mask_patch_size != 0:             raise ValueError("Input size must be divisible by mask patch size"...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...eil(self.token_count * self.mask_ratio))      def __call__(self):         mask_idx = np.random.permutation(s...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...     where 1 indicates "masked".     """      def __init__(self, input_size=192, mask_patch_size=32, model_p...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `accelerate`

Occurrences: 2

Context: ...ort datasets import numpy as np import torch from accelerate import Accelerator, DistributedType from accelera...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...celerate import Accelerator, DistributedType from accelerate.utils import set_seed from datasets import load_dataset...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `accelerator_log_kwargs`

Occurrences: 4

Context: ...l supported trackers     # in the environment     accelerator_log_kwargs = {}      if args.with_tracking:         accelera...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `active_dataloader`

Occurrences: 3

Context: ...oader when resuming from a checkpoint             active_dataloader = accelerator.skip_first_batches(train_dataloader...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `add_argument`

Occurrences: 38

Context: ...mple Masked Image Modeling task"     )     parser.add_argument(         "--dataset_name",         type=str,     ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `argparse`

Occurrences: 2

Context: ....6.0", #     "datasets>=1.8.0", # ] # ///  import argparse import logging import math import os from pathlib...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...ffle=True,         collate_fn=collate_fn,         batch_size=args.per_device_train_batch_size,     )     eval_...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `bool_masked_pos`

Occurrences: 1

Context: ...ples])     return {"pixel_values": pixel_values, "bool_masked_pos": mask}   def main():     args = parse_args()    ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `cache_dir`

Occurrences: 7

Context: ...     ),     )     parser.add_argument(         "--cache_dir",         type=str,         default=None,        ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...  get_scheduler, ) from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `checkpoint`

Occurrences: 8

Context: ...fault=None,         help=(             "The model checkpoint for weights initialization. Can be a local path t...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `checkpoint_path`

Occurrences: 5

Context: ...or args.resume_from_checkpoint != "":             checkpoint_path = args.resume_from_checkpoint             path = ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `checkpointing_steps`

Occurrences: 10

Context: ...uler.",     )     parser.add_argument(         "--checkpointing_steps",         type=str,         default=None,        ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `cls_index`

Occurrences: 1

Context: ...d_pdrop=0.2,scale_attn_weights=false,summary_type=cls_index"         ),     )     parser.add_argument(       ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `collate_fn`

Occurrences: 5

Context: ...        return torch.tensor(mask.flatten())   def collate_fn(examples):     pixel_values = torch.stack([exampl...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `column_names`

Occurrences: 5

Context: ...emote_code=args.trust_remote_code,         )      column_names = ds["train"].column_names      if args.image_col...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `comet_ml`

Occurrences: 1

Context: ... are `"tensorboard"`,'             ' `"wandb"`, `"comet_ml"` and `"clearml"`. Use `"all"` (default) to repor...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `commit_message`

Occurrences: 2

Context: ...           api.upload_folder(                     commit_message=f"Training in progress epoch {epoch}",           ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `completed_steps`

Occurrences: 10

Context: ...isable=not accelerator.is_local_main_process)     completed_steps = 0     starting_epoch = 0      # Potentially loa...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `config_kwargs`

Occurrences: 5

Context: ...an concurrently     # download model & vocab.     config_kwargs = {         "cache_dir": args.cache_dir,         ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `config_name_or_path`

Occurrences: 3

Context: ...TYPES),     )     parser.add_argument(         "--config_name_or_path",         type=str,         default=None,        ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `config_overrides`

Occurrences: 4

Context: ..._name",     )     parser.add_argument(         "--config_overrides",         type=str,         default=None,        ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `constant_with_warmup`

Occurrences: 1

Context: ...cosine_with_restarts", "polynomial", "constant", "constant_with_warmup"],     )     parser.add_argument(         "--num_...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `cosine_with_restarts`

Occurrences: 1

Context: ...e to use.",         choices=["linear", "cosine", "cosine_with_restarts", "polynomial", "constant", "constant_with_warmup...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `create_repo`

Occurrences: 1

Context: ...          api = HfApi()             repo_id = api.create_repo(repo_name, exist_ok=True, token=args.hub_token).r...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `data_files`

Occurrences: 8

Context: ...gs = parser.parse_args()      # Sanity checks     data_files = {}     if args.train_dir is not None:         d...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `data_simmim`

Occurrences: 1

Context: ...ttps://github.com/microsoft/SimMIM/blob/main/data/data_simmim.py     transforms = Compose(         [           ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `dataset_config_name`

Occurrences: 2

Context: ...ckage",     )     parser.add_argument(         "--dataset_config_name",         type=str,         default=None,        ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `dataset_name`

Occurrences: 2

Context: ...g task"     )     parser.add_argument(         "--dataset_name",         type=str,         default="cifar10",   ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `datasets`

Occurrences: 10

Context: ...torch>=1.5.0", #     "torchvision>=0.6.0", #     "datasets>=1.8.0", # ] # ///  import argparse import loggin...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `decoder_type`

Occurrences: 3

Context: ...nfo(f"New config: {config}")      # make sure the decoder_type is "simmim" (only relevant for BEiT)     if hasat...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `distributed_type`

Occurrences: 1

Context: ...o we need to restore the ties.     if accelerator.distributed_type == DistributedType.TPU:         model.tie_weights...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `encoder_stride`

Occurrences: 7

Context: ...tion.",     )     parser.add_argument(         "--encoder_stride",         type=int,         default=None,        ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `end_training`

Occurrences: 1

Context: ...  accelerator.wait_for_everyone()     accelerator.end_training()   if __name__ == "__main__":     main() ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `eval_dataloader`

Occurrences: 4

Context: ..._size=args.per_device_train_batch_size,     )     eval_dataloader = DataLoader(         ds["validation"],         c...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `eval_loss`

Occurrences: 5

Context: ...ze)))          losses = torch.cat(losses)         eval_loss = torch.mean(losses)          logger.info(f"epoch...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `exist_ok`

Occurrences: 2

Context: ...             repo_id = api.create_repo(repo_name, exist_ok=True, token=args.hub_token).repo_id              ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `experiment_config`

Occurrences: 4

Context: ... main process.     if args.with_tracking:         experiment_config = vars(args)         # TensorBoard cannot log Enu...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `folder_path`

Occurrences: 2

Context: ...g in progress epoch {epoch}",                     folder_path=args.output_dir,                     repo_id=repo...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `from_config`

Occurrences: 1

Context: ...)         model = AutoModelForMaskedImageModeling.from_config(             config,             token=args.token...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...ate config     # Distributed training:     # The .from_pretrained methods guarantee that only one local process can...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...             args.model_name_or_path,             from_tf=bool(".ckpt" in args.model_name_or_path),        ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `gather_for_metrics`

Occurrences: 1

Context: ...utputs.loss             losses.append(accelerator.gather_for_metrics(loss.repeat(args.per_device_eval_batch_size)))   ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `get_scheduler`

Occurrences: 2

Context: ...delForMaskedImageModeling,     SchedulerType,     get_scheduler, ) from transformers.utils import check_min_versi...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 10

Context: ... id).",     )     parser.add_argument(         "--gradient_accumulation_steps",         type=int,         default=1,         he...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `hub_model_id`

Occurrences: 1

Context: ...e of infer repo_name             repo_name = args.hub_model_id             if repo_name is None:                ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `hub_token`

Occurrences: 3

Context: ....create_repo(repo_name, exist_ok=True, token=args.hub_token).repo_id              with open(os.path.join(args...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...t set_seed from datasets import load_dataset from huggingface_hub import HfApi from torch.utils.data import DataLoa...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `image_column_name`

Occurrences: 9

Context: ...ary).",     )     parser.add_argument(         "--image_column_name",         type=str,         default=None,        ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...sor(),             Normalize(mean=image_processor.image_mean, std=image_processor.image_std),         ]     ) ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `image_processor`

Occurrences: 7

Context: ...ocessor     if args.image_processor_name:         image_processor = AutoImageProcessor.from_pretrained(args.image_p...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `image_processor_class`

Occurrences: 2

Context: ..._PROCESSOR_TYPES = {             conf.model_type: image_processor_class for conf, image_processor_class in IMAGE_PROCESSO...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `image_processor_name`

Occurrences: 3

Context: ...pass.",     )     parser.add_argument(         "--image_processor_name",         type=str,         default=None,        ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `image_size`

Occurrences: 10

Context: ...     ),     )     parser.add_argument(         "--image_size",         type=int,         default=None,        ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...n=image_processor.image_mean, std=image_processor.image_std),         ]     )      # create mask generator   ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `init_trackers`

Occurrences: 1

Context: ...ig["lr_scheduler_type"].value         accelerator.init_trackers("mim_no_trainer", experiment_config)      # Train...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `input_size`

Occurrences: 6

Context: ...dicates "masked".     """      def __init__(self, input_size=192, mask_patch_size=32, model_patch_size=4, mask...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `is_dir`

Occurrences: 1

Context: ...s = [f.name for f in os.scandir(os.getcwd()) if f.is_dir()]             dirs.sort(key=os.path.getctime)   ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `is_local_main_process`

Occurrences: 2

Context: ...logger.info(accelerator.state)     if accelerator.is_local_main_process:         datasets.utils.logging.set_verbosity_war...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `is_main_process`

Occurrences: 7

Context: ...Handle the repository creation     if accelerator.is_main_process:         if args.push_to_hub:             # Retri...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `learning_rate`

Occurrences: 2

Context: ...ader.",     )     parser.add_argument(         "--learning_rate",         type=float,         default=5e-5,      ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...lerate.utils import set_seed from datasets import load_dataset from huggingface_hub import HfApi from torch.util...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `load_state`

Occurrences: 1

Context: ...eckpoint: {checkpoint_path}")         accelerator.load_state(checkpoint_path)         # Extract `epoch_{i}` or...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `log_with`

Occurrences: 1

Context: ...gs.with_tracking:         accelerator_log_kwargs["log_with"] = args.report_to         accelerator_log_kwargs...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `logging`

Occurrences: 9

Context: ...tasets>=1.8.0", # ] # ///  import argparse import logging import math import os from pathlib import Path  i...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `lr_scheduler`

Occurrences: 4

Context: ...poch         overrode_max_train_steps = True      lr_scheduler = get_scheduler(         name=args.lr_scheduler_t...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `lr_scheduler_type`

Occurrences: 4

Context: ...ochs.",     )     parser.add_argument(         "--lr_scheduler_type",         type=SchedulerType,         default="li...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `mask_count`

Occurrences: 2

Context: ...self.token_count = self.rand_size**2         self.mask_count = int(np.ceil(self.token_count * self.mask_ratio)...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `mask_generator`

Occurrences: 2

Context: ...         ]     )      # create mask generator     mask_generator = MaskGenerator(         input_size=args.image_si...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `mask_idx`

Occurrences: 2

Context: ...elf.mask_ratio))      def __call__(self):         mask_idx = np.random.permutation(self.token_count)[: self....

[View in documentation](run_mim_no_trainer.py_docs.md)

### `mask_patch_size`

Occurrences: 10

Context: ...tion.",     )     parser.add_argument(         "--mask_patch_size",         type=int,         default=32,         h...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `mask_ratio`

Occurrences: 7

Context: ...king.",     )     parser.add_argument(         "--mask_ratio",         type=float,         default=0.6,       ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `math`

Occurrences: 5

Context: ... # ] # ///  import argparse import logging import math import os from pathlib import Path  import datase...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `max_eval_samples`

Occurrences: 3

Context: ...     ),     )     parser.add_argument(         "--max_eval_samples",         type=int,         default=None,        ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `max_train_samples`

Occurrences: 3

Context: ...mask.",     )     parser.add_argument(         "--max_train_samples",         type=int,         default=None,        ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `max_train_steps`

Occurrences: 10

Context: ...ing).",     )     parser.add_argument(         "--max_train_steps",         type=int,         default=None,        ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `mim_no_trainer`

Occurrences: 1

Context: ...r_type"].value         accelerator.init_trackers("mim_no_trainer", experiment_config)      # Train!     total_batc...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `model_name`

Occurrences: 1

Context: ...Pretrained config name or path if not the same as model_name",     )     parser.add_argument(         "--confi...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `model_name_or_path`

Occurrences: 8

Context: ...     ),     )     parser.add_argument(         "--model_name_or_path",         type=str,         default=None,        ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `model_patch_size`

Occurrences: 7

Context: ...aining task.      A mask is a 1D tensor of shape (model_patch_size**2,) where the value is either 0 or 1,     where ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `model_revision`

Occurrences: 3

Context: ...e hub",     )     parser.add_argument(         "--model_revision",         type=str,         default="main",      ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `model_type`

Occurrences: 5

Context: ...MODELING_MAPPING.keys()) MODEL_TYPES = tuple(conf.model_type for conf in MODEL_CONFIG_CLASSES)   def parse_arg...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `n_embd`

Occurrences: 1

Context: ... is trained from scratch. Example: "             "n_embd=10,resid_pdrop=0.2,scale_attn_weights=false,summa...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `named_parameters`

Occurrences: 2

Context: ...     {             "params": [p for n, p in model.named_parameters() if not any(nd in n for nd in no_decay)],       ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `no_decay`

Occurrences: 3

Context: ...ups, one with weight decay and the other not.     no_decay = ["bias", "LayerNorm.weight"]     optimizer_grou...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...numerate(eval_dataloader):             with torch.no_grad():                 outputs = model(**batch)      ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `num_processes`

Occurrences: 3

Context: ..._warmup_steps=args.num_warmup_steps * accelerator.num_processes,         num_training_steps=args.max_train_steps ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `num_train_epochs`

Occurrences: 8

Context: ... use.",     )     parser.add_argument(         "--num_train_epochs",         type=float,         default=3.0,       ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `num_training_steps`

Occurrences: 1

Context: ...warmup_steps * accelerator.num_processes,         num_training_steps=args.max_train_steps         if overrode_max_trai...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `num_update_steps_per_epoch`

Occurrences: 6

Context: ...g steps.     overrode_max_train_steps = False     num_update_steps_per_epoch = math.ceil(len(train_dataloader) / args.gradient...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `num_warmup_steps`

Occurrences: 3

Context: ...rmup"],     )     parser.add_argument(         "--num_warmup_steps",         type=int,         default=0,         he...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `numpy`

Occurrences: 1

Context: ... from pathlib import Path  import datasets import numpy as np import torch from accelerate import Acceler...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `optimizer_grouped_parameters`

Occurrences: 2

Context: ....     no_decay = ["bias", "LayerNorm.weight"]     optimizer_grouped_parameters = [         {             "params": [p for n, p i...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `output_dir`

Occurrences: 27

Context: ...ader.",     )     parser.add_argument(         "--output_dir",         type=str,         default=None,        ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `overrode_max_train_steps`

Occurrences: 4

Context: ...and math around the number of training steps.     overrode_max_train_steps = False     num_update_steps_per_epoch = math.cei...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `parse_args`

Occurrences: 3

Context: ...odel_type for conf in MODEL_CONFIG_CLASSES)   def parse_args():     parser = argparse.ArgumentParser(         ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `patch_size`

Occurrences: 9

Context: ...tion.",     )     parser.add_argument(         "--patch_size",         type=int,         default=None,        ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...rgparse import logging import math import os from pathlib import Path  import datasets import numpy as np i...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 3

Context: ...lder.",     )     parser.add_argument(         "--per_device_eval_batch_size",         type=int,         default=8,         he...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 4

Context: ...ning.",     )     parser.add_argument(         "--per_device_train_batch_size",         type=int,         default=8,         he...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...r(mask.flatten())   def collate_fn(examples):     pixel_values = torch.stack([example["pixel_values"] for exampl...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `preprocess_images`

Occurrences: 3

Context: ...       mask_ratio=args.mask_ratio,     )      def preprocess_images(examples):         """Preprocess a batch of image...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `progress_bar`

Occurrences: 4

Context: ...y show the progress bar once on each machine.     progress_bar = tqdm(range(int(args.max_train_steps)), disable=...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `project_dir`

Occurrences: 1

Context: ... = args.report_to         accelerator_log_kwargs["project_dir"] = args.output_dir      accelerator = Accelerato...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `push_to_hub`

Occurrences: 6

Context: ...der."},     )     parser.add_argument(         "--push_to_hub",         action="store_true",         help="Whet...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ... weights initialization. Can be a local path to a pytorch_model.bin or a "             "checkpoint identifier on ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `rand_size`

Occurrences: 4

Context: ... be divisible by model patch size")          self.rand_size = self.input_size // self.mask_patch_size        ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `repo_id`

Occurrences: 7

Context: ...ute().name             # Create repo and retrieve repo_id             api = HfApi()             repo_id = a...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `repo_name`

Occurrences: 5

Context: ...args.push_to_hub:             # Retrieve of infer repo_name             repo_name = args.hub_model_id        ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...             repo_id=repo_id,                     repo_type="model",                     token=args.hub_token...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `report_to`

Occurrences: 2

Context: ...ging.",     )     parser.add_argument(         "--report_to",         type=str,         default="all",       ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   """ Pre-training a 🤗 Transformers model for sim...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `resid_pdrop`

Occurrences: 1

Context: ...d from scratch. Example: "             "n_embd=10,resid_pdrop=0.2,scale_attn_weights=false,summary_type=cls_ind...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 7

Context: ...poch.",     )     parser.add_argument(         "--resume_from_checkpoint",         type=str,         default=None,        ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `resume_step`

Occurrences: 7

Context: ...difference.replace("epoch_", "")) + 1             resume_step = None             completed_steps = starting_epo...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `save_function`

Occurrences: 2

Context: ...dir, is_main_process=accelerator.is_main_process, save_function=accelerator.save             )             if acc...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `save_pretrained`

Occurrences: 4

Context: ...r.unwrap_model(model)             unwrapped_model.save_pretrained(                 args.output_dir, is_main_process...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `save_state`

Occurrences: 2

Context: ..._dir, output_dir)                     accelerator.save_state(output_dir)              if completed_steps >= ar...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `scale_attn_weights`

Occurrences: 1

Context: ...Example: "             "n_embd=10,resid_pdrop=0.2,scale_attn_weights=false,summary_type=cls_index"         ),     )   ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `scratch`

Occurrences: 5

Context: ...     "Don't set if you want to train a model from scratch."         ),     )     parser.add_argument(      ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...tor, DistributedType from accelerate.utils import set_seed from datasets import load_dataset from huggingfac...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `set_transform`

Occurrences: 2

Context: ...    # Set the training transforms     ds["train"].set_transform(preprocess_images)      if args.max_eval_samples ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `set_verbosity_error`

Occurrences: 2

Context: ...y_info()     else:         datasets.utils.logging.set_verbosity_error()         transformers.utils.logging.set_verbosit...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ...sity_warning()         transformers.utils.logging.set_verbosity_info()     else:         datasets.utils.logging.set_ve...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `set_verbosity_warning`

Occurrences: 1

Context: ...ocal_main_process:         datasets.utils.logging.set_verbosity_warning()         transformers.utils.logging.set_verbosit...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `skip_first_batches`

Occurrences: 1

Context: ...point             active_dataloader = accelerator.skip_first_batches(train_dataloader, resume_step)         else:     ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `starting_epoch`

Occurrences: 7

Context: ...s_local_main_process)     completed_steps = 0     starting_epoch = 0      # Potentially load in the weights and st...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `store_true`

Occurrences: 3

Context: ...t(         "--trust_remote_code",         action="store_true",         help=(             "Whether to trust th...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `summary_type`

Occurrences: 1

Context: ..._embd=10,resid_pdrop=0.2,scale_attn_weights=false,summary_type=cls_index"         ),     )     parser.add_argume...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `sync_gradients`

Occurrences: 2

Context: ...step behind the scenes             if accelerator.sync_gradients:                 progress_bar.update(1)          ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `tie_weights`

Occurrences: 1

Context: ...ibuted_type == DistributedType.TPU:         model.tie_weights()      # We need to recalculate our total trainin...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `token_count`

Occurrences: 4

Context: ...patch_size // self.model_patch_size          self.token_count = self.rand_size**2         self.mask_count = int...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `torch`

Occurrences: 10

Context: .../github.com/huggingface/transformers.git", #     "torch>=1.5.0", #     "torchvision>=0.6.0", #     "datas...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `torch.utils.data`

Occurrences: 1

Context: ...ad_dataset from huggingface_hub import HfApi from torch.utils.data import DataLoader from torchvision.transforms imp...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `torchvision.transforms`

Occurrences: 1

Context: ...fApi from torch.utils.data import DataLoader from torchvision.transforms import Compose, Lambda, Normalize, RandomHorizont...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `total_batch_size`

Occurrences: 2

Context: ...no_trainer", experiment_config)      # Train!     total_batch_size = args.per_device_train_batch_size * accelerator....

[View in documentation](run_mim_no_trainer.py_docs.md)

### `total_loss`

Occurrences: 3

Context: ...rain()         if args.with_tracking:             total_loss = 0         if args.resume_from_checkpoint and ep...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `tqdm`

Occurrences: 3

Context: ...mHorizontalFlip, RandomResizedCrop, ToTensor from tqdm.auto import tqdm  import transformers from transf...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `tqdm.auto`

Occurrences: 1

Context: ...mHorizontalFlip, RandomResizedCrop, ToTensor from tqdm.auto import tqdm  import transformers from transformer...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `train_dataloader`

Occurrences: 10

Context: ...eprocess_images)      # DataLoaders creation:     train_dataloader = DataLoader(         ds["train"],         shuffl...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `train_dir`

Occurrences: 3

Context: ...img'.",     )     parser.add_argument(         "--train_dir",         type=str,         default=None,        ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `train_loss`

Occurrences: 1

Context: ...     "eval_loss": eval_loss,                     "train_loss": total_loss.item() / len(train_dataloader),     ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `train_test_split`

Occurrences: 1

Context: ...rain_val_split > 0.0:         split = ds["train"].train_test_split(args.train_val_split)         ds["train"] = split...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `train_val_split`

Occurrences: 6

Context: ...data.",     )     parser.add_argument(         "--train_val_split",         type=float,         default=0.15,      ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `training_difference`

Occurrences: 4

Context: ...      # Extract `epoch_{i}` or `step_{i}`         training_difference = os.path.splitext(path)[0]          if "epoch" i...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `transformers`

Occurrences: 9

Context: ...sions and  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `transformers.utils`

Occurrences: 4

Context: ...ing,     SchedulerType,     get_scheduler, ) from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_mim_no_trainer.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   """ Pre-training a 🤗 Tra...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `trust_remote_code`

Occurrences: 9

Context: ...     ),     )     parser.add_argument(         "--trust_remote_code",         action="store_true",         help=(    ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `unwrap_model`

Occurrences: 2

Context: ...ryone()             unwrapped_model = accelerator.unwrap_model(model)             unwrapped_model.save_pretraine...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `unwrapped_model`

Occurrences: 4

Context: ...      accelerator.wait_for_everyone()             unwrapped_model = accelerator.unwrap_model(model)             unw...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `update_from_string`

Occurrences: 1

Context: ...fig: {args.config_overrides}")             config.update_from_string(args.config_overrides)             logger.info(f"...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `upload_folder`

Occurrences: 2

Context: ...e_pretrained(args.output_dir)                 api.upload_folder(                     commit_message=f"Training in...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `validation_dir`

Occurrences: 3

Context: ...data.",     )     parser.add_argument(         "--validation_dir",         type=None,         default=None,       ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `wait_for_everyone`

Occurrences: 4

Context: ...s(args.output_dir, exist_ok=True)     accelerator.wait_for_everyone()      # Initialize our dataset.     ds = load_da...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `weight_decay`

Occurrences: 4

Context: ...izer.",     )     parser.add_argument(         "--weight_decay",         type=float,         default=0.0,       ...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `with_tracking`

Occurrences: 7

Context: ... Hub.",     )     parser.add_argument(         "--with_tracking",         action="store_true",         help="Whet...

[View in documentation](run_mim_no_trainer.py_docs.md)

### `zero_grad`

Occurrences: 1

Context: ...    lr_scheduler.step()                 optimizer.zero_grad()              # Checks if the accelerator has pe...

[View in documentation](run_mim_no_trainer.py_docs.md)

