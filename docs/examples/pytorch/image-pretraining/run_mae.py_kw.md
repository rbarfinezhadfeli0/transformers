# Keywords: run_mae.py

**File**: `examples/pytorch/image-pretraining/run_mae.py`
**Keywords extracted**: 112

---

## Keyword Index

### `Compose`

Occurrences: 2

Context: ...t load_dataset from torchvision.transforms import Compose, Lambda, Normalize, RandomHorizontalFlip, RandomR...

[View in documentation](run_mae.py_docs.md)

### `CustomTrainingArguments`

Occurrences: 2

Context: ...ixel values as target."}     )   @dataclass class CustomTrainingArguments(TrainingArguments):     base_learning_rate: float...

[View in documentation](run_mae.py_docs.md)

### `DataTrainingArguments`

Occurrences: 2

Context: ...pretraining/requirements.txt")   @dataclass class DataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](run_mae.py_docs.md)

### `HfArgumentParser`

Occurrences: 3

Context: ...mport transformers from transformers import (     HfArgumentParser,     Trainer,     TrainingArguments,     ViTImage...

[View in documentation](run_mae.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_mae.py_docs.md)

### `InterpolationMode`

Occurrences: 2

Context: ...sor from torchvision.transforms.functional import InterpolationMode  import transformers from transformers import (  ...

[View in documentation](run_mae.py_docs.md)

### `ModelArguments`

Occurrences: 2

Context: ..._files if data_files else None   @dataclass class ModelArguments:     """     Arguments pertaining to which model/...

[View in documentation](run_mae.py_docs.md)

### `Optional`

Occurrences: 12

Context: ...lasses import dataclass, field from typing import Optional  import torch from datasets import load_dataset f...

[View in documentation](run_mae.py_docs.md)

### `RandomHorizontalFlip`

Occurrences: 2

Context: ...ion.transforms import Compose, Lambda, Normalize, RandomHorizontalFlip, RandomResizedCrop, ToTensor from torchvision.tra...

[View in documentation](run_mae.py_docs.md)

### `RandomResizedCrop`

Occurrences: 2

Context: ...Compose, Lambda, Normalize, RandomHorizontalFlip, RandomResizedCrop, ToTensor from torchvision.transforms.functional ...

[View in documentation](run_mae.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )      if training_args.should_...

[View in documentation](run_mae.py_docs.md)

### `ToTensor`

Occurrences: 2

Context: ...rmalize, RandomHorizontalFlip, RandomResizedCrop, ToTensor from torchvision.transforms.functional import Int...

[View in documentation](run_mae.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...s import (     HfArgumentParser,     Trainer,     TrainingArguments,     ViTImageProcessor,     ViTMAEConfig,     ViT...

[View in documentation](run_mae.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...:         if "train" not in ds:             raise ValueError("--do_train requires a train dataset")         if...

[View in documentation](run_mae.py_docs.md)

### `__post_init__`

Occurrences: 1

Context: ... if set."             )         },     )      def __post_init__(self):         data_files = {}         if self.tr...

[View in documentation](run_mae.py_docs.md)

### `_mp_fn`

Occurrences: 1

Context: ...        trainer.create_model_card(**kwargs)   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   i...

[View in documentation](run_mae.py_docs.md)

### `absolute_lr`

Occurrences: 1

Context: ...ault=1e-3, metadata={"help": "Base learning rate: absolute_lr = base_lr * total_batch_size / 256."}     )   def...

[View in documentation](run_mae.py_docs.md)

### `base_learning_rate`

Occurrences: 3

Context: ...s CustomTrainingArguments(TrainingArguments):     base_learning_rate: float = field(         default=1e-3, metadata={"...

[View in documentation](run_mae.py_docs.md)

### `base_lr`

Occurrences: 1

Context: ...adata={"help": "Base learning rate: absolute_lr = base_lr * total_batch_size / 256."}     )   def collate_f...

[View in documentation](run_mae.py_docs.md)

### `cache_dir`

Occurrences: 7

Context: ...ype=cls_index"             )         },     )     cache_dir: Optional[str] = field(         default=None, met...

[View in documentation](run_mae.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...EForPreTraining, ) from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_mae.py_docs.md)

### `class`

Occurrences: 4

Context: ...image-pretraining/requirements.txt")   @dataclass class DataTrainingArguments:     """     Arguments pert...

[View in documentation](run_mae.py_docs.md)

### `cls_index`

Occurrences: 1

Context: ...d_pdrop=0.2,scale_attn_weights=false,summary_type=cls_index"             )         },     )     cache_dir: Op...

[View in documentation](run_mae.py_docs.md)

### `collate_fn`

Occurrences: 2

Context: ...= base_lr * total_batch_size / 256."}     )   def collate_fn(examples):     pixel_values = torch.stack([exampl...

[View in documentation](run_mae.py_docs.md)

### `column_names`

Occurrences: 7

Context: ...g(config)      if training_args.do_train:         column_names = ds["train"].column_names     else:         colu...

[View in documentation](run_mae.py_docs.md)

### `config_kwargs`

Occurrences: 5

Context: ...an concurrently     # download model & vocab.     config_kwargs = {         "cache_dir": model_args.cache_dir,   ...

[View in documentation](run_mae.py_docs.md)

### `config_name`

Occurrences: 3

Context: ...from scratch."             )         },     )     config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_mae.py_docs.md)

### `config_overrides`

Occurrences: 4

Context: ...if not the same as model_name_or_path"}     )     config_overrides: Optional[str] = field(         default=None,    ...

[View in documentation](run_mae.py_docs.md)

### `create_model_card`

Occurrences: 1

Context: ...r.push_to_hub(**kwargs)     else:         trainer.create_model_card(**kwargs)   def _mp_fn(index):     # For xla_spaw...

[View in documentation](run_mae.py_docs.md)

### `data_args`

Occurrences: 18

Context: ...arse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_file(json_file...

[View in documentation](run_mae.py_docs.md)

### `data_collator`

Occurrences: 1

Context: ...        processing_class=image_processor,         data_collator=collate_fn,     )      # Training     if training...

[View in documentation](run_mae.py_docs.md)

### `data_files`

Occurrences: 8

Context: ...   },     )      def __post_init__(self):         data_files = {}         if self.train_dir is not None:      ...

[View in documentation](run_mae.py_docs.md)

### `dataclass`

Occurrences: 4

Context: ...ging import os import sys from dataclasses import dataclass, field from typing import Optional  import torch ...

[View in documentation](run_mae.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...] # ///  import logging import os import sys from dataclasses import dataclass, field from typing import Option...

[View in documentation](run_mae.py_docs.md)

### `dataset_config_name`

Occurrences: 2

Context: ...f a dataset from the datasets package"}     )     dataset_config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_mae.py_docs.md)

### `dataset_name`

Occurrences: 3

Context: ...pecify them on     the command line.     """      dataset_name: Optional[str] = field(         default="cifar10"...

[View in documentation](run_mae.py_docs.md)

### `datasets`

Occurrences: 6

Context: ...torch>=1.5.0", #     "torchvision>=0.6.0", #     "datasets>=1.8.0", # ] # ///  import logging import os impo...

[View in documentation](run_mae.py_docs.md)

### `do_eval`

Occurrences: 4

Context: ...ransform(preprocess_images)      if training_args.do_eval:         if "validation" not in ds:             r...

[View in documentation](run_mae.py_docs.md)

### `do_train`

Occurrences: 5

Context: ...iTMAEForPreTraining(config)      if training_args.do_train:         column_names = ds["train"].column_names ...

[View in documentation](run_mae.py_docs.md)

### `enable_default_handler`

Occurrences: 1

Context: ...rbosity(log_level)     transformers.utils.logging.enable_default_handler()     transformers.utils.logging.enable_explicit_...

[View in documentation](run_mae.py_docs.md)

### `enable_explicit_format`

Occurrences: 1

Context: ..._default_handler()     transformers.utils.logging.enable_explicit_format()      # Log on each process the small summary:  ...

[View in documentation](run_mae.py_docs.md)

### `eval_dataset`

Occurrences: 1

Context: ...in"] if training_args.do_train else None,         eval_dataset=ds["validation"] if training_args.do_eval else No...

[View in documentation](run_mae.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...ssor     #     # Distributed training:     # The .from_pretrained methods guarantee that only one local process can...

[View in documentation](run_mae.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...       model_args.model_name_or_path,             from_tf=bool(".ckpt" in model_args.model_name_or_path),  ...

[View in documentation](run_mae.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...t_verbosity_info()      log_level = training_args.get_process_log_level()     logger.setLevel(log_level)     transformers...

[View in documentation](run_mae.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 1

Context: ...   training_args.train_batch_size * training_args.gradient_accumulation_steps * training_args.world_size     )     if training_...

[View in documentation](run_mae.py_docs.md)

### `image_column_name`

Occurrences: 8

Context: ...ocal machine."             )         },     )     image_column_name: Optional[str] = field(         default=None, met...

[View in documentation](run_mae.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ...sor(),             Normalize(mean=image_processor.image_mean, std=image_processor.image_std),         ]     ) ...

[View in documentation](run_mae.py_docs.md)

### `image_processor`

Occurrences: 10

Context: ...r     if model_args.image_processor_name:         image_processor = ViTImageProcessor.from_pretrained(model_args.im...

[View in documentation](run_mae.py_docs.md)

### `image_processor_name`

Occurrences: 3

Context: ...branch name, tag name or commit id)."},     )     image_processor_name: str = field(default=None, metadata={"help": "Nam...

[View in documentation](run_mae.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...n=image_processor.image_mean, std=image_processor.image_std),         ]     )      def preprocess_images(exam...

[View in documentation](run_mae.py_docs.md)

### `into`

Occurrences: 1

Context: ...ing `HfArgumentParser` we can turn this class     into argparse arguments to be able to specify them on ...

[View in documentation](run_mae.py_docs.md)

### `json_file`

Occurrences: 1

Context: ...data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:         m...

[View in documentation](run_mae.py_docs.md)

### `learning_rate`

Occurrences: 1

Context: ..._learning_rate is not None:         training_args.learning_rate = training_args.base_learning_rate * total_train_...

[View in documentation](run_mae.py_docs.md)

### `load_dataset`

Occurrences: 2

Context: ...mport Optional  import torch from datasets import load_dataset from torchvision.transforms import Compose, Lambd...

[View in documentation](run_mae.py_docs.md)

### `local_process_index`

Occurrences: 1

Context: ...r.warning(         f"Process rank: {training_args.local_process_index}, device: {training_args.device}, n_gpu: {trainin...

[View in documentation](run_mae.py_docs.md)

### `log_level`

Occurrences: 4

Context: ...hould_log:         # The default of training_args.log_level is passive, so we set log level at info here to h...

[View in documentation](run_mae.py_docs.md)

### `log_metrics`

Occurrences: 2

Context: ...int)         trainer.save_model()         trainer.log_metrics("train", train_result.metrics)         trainer.sa...

[View in documentation](run_mae.py_docs.md)

### `logging`

Occurrences: 9

Context: ....6.0", #     "datasets>=1.8.0", # ] # ///  import logging import os import sys from dataclasses import data...

[View in documentation](run_mae.py_docs.md)

### `main_pretrain`

Occurrences: 1

Context: ...https://github.com/facebookresearch/mae/blob/main/main_pretrain.py     if "shortest_edge" in image_processor.size...

[View in documentation](run_mae.py_docs.md)

### `mask_ratio`

Occurrences: 3

Context: ...uggingface`)."             )         },     )     mask_ratio: float = field(         default=0.75, metadata={"...

[View in documentation](run_mae.py_docs.md)

### `max_eval_samples`

Occurrences: 3

Context: ...value if set."             )         },     )     max_eval_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_mae.py_docs.md)

### `max_train_samples`

Occurrences: 3

Context: ...to split off of train for validation."}     )     max_train_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_mae.py_docs.md)

### `model_args`

Occurrences: 26

Context: ...   # let's parse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_fil...

[View in documentation](run_mae.py_docs.md)

### `model_name_or_path`

Occurrences: 9

Context: ...processor we are going to pre-train.     """      model_name_or_path: str = field(         default=None,         metad...

[View in documentation](run_mae.py_docs.md)

### `model_revision`

Occurrences: 3

Context: ... pretrained models downloaded from s3"}     )     model_revision: str = field(         default="main",         met...

[View in documentation](run_mae.py_docs.md)

### `n_embd`

Occurrences: 1

Context: ...trained from scratch. Example: "                 "n_embd=10,resid_pdrop=0.2,scale_attn_weights=false,summa...

[View in documentation](run_mae.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}, "         + f"distributed...

[View in documentation](run_mae.py_docs.md)

### `norm_pix_loss`

Occurrences: 3

Context: ... masked tokens in the input sequence."}     )     norm_pix_loss: bool = field(         default=True, metadata={"h...

[View in documentation](run_mae.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ...         + f"distributed training: {training_args.parallel_mode.value == 'distributed'}, 16-bits training: {train...

[View in documentation](run_mae.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_args_into_dataclasses()      # Setup logging     logging.basicConfig(  ...

[View in documentation](run_mae.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:...

[View in documentation](run_mae.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...ze / 256."}     )   def collate_fn(examples):     pixel_values = torch.stack([example["pixel_values"] for exampl...

[View in documentation](run_mae.py_docs.md)

### `preprocess_images`

Occurrences: 3

Context: ...ge_processor.image_std),         ]     )      def preprocess_images(examples):         """Preprocess a batch of image...

[View in documentation](run_mae.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...ion"] if training_args.do_eval else None,         processing_class=image_processor,         data_collator=collate_fn...

[View in documentation](run_mae.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...asked-auto-encoding"],     }     if training_args.push_to_hub:         trainer.push_to_hub(**kwargs)     else: ...

[View in documentation](run_mae.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   """ Pre-training a 🤗 ViT model as an MAE (maske...

[View in documentation](run_mae.py_docs.md)

### `resid_pdrop`

Occurrences: 1

Context: ...om scratch. Example: "                 "n_embd=10,resid_pdrop=0.2,scale_attn_weights=false,summary_type=cls_ind...

[View in documentation](run_mae.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 3

Context: ...       checkpoint = None         if training_args.resume_from_checkpoint is not None:             checkpoint = training_ar...

[View in documentation](run_mae.py_docs.md)

### `save_metrics`

Occurrences: 2

Context: ...cs("train", train_result.metrics)         trainer.save_metrics("train", train_result.metrics)         trainer.sa...

[View in documentation](run_mae.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...esume_from_checkpoint=checkpoint)         trainer.save_model()         trainer.log_metrics("train", train_resu...

[View in documentation](run_mae.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...cs("train", train_result.metrics)         trainer.save_state()      # Evaluation     if training_args.do_eval:...

[View in documentation](run_mae.py_docs.md)

### `scale_attn_weights`

Occurrences: 1

Context: ...ple: "                 "n_embd=10,resid_pdrop=0.2,scale_attn_weights=false,summary_type=cls_index"             )      ...

[View in documentation](run_mae.py_docs.md)

### `scratch`

Occurrences: 4

Context: ...tion. Don't set if you want to train a model from scratch."             )         },     )     config_name:...

[View in documentation](run_mae.py_docs.md)

### `set_transform`

Occurrences: 2

Context: ...# Set the training transforms         ds["train"].set_transform(preprocess_images)      if training_args.do_eval:...

[View in documentation](run_mae.py_docs.md)

### `set_verbosity`

Occurrences: 1

Context: ...etLevel(log_level)     transformers.utils.logging.set_verbosity(log_level)     transformers.utils.logging.enable_...

[View in documentation](run_mae.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... that default.         transformers.utils.logging.set_verbosity_info()      log_level = training_args.get_process_log_...

[View in documentation](run_mae.py_docs.md)

### `shortest_edge`

Occurrences: 2

Context: ...okresearch/mae/blob/main/main_pretrain.py     if "shortest_edge" in image_processor.size:         size = image_pr...

[View in documentation](run_mae.py_docs.md)

### `should_log`

Occurrences: 1

Context: ...Handler(sys.stdout)],     )      if training_args.should_log:         # The default of training_args.log_level...

[View in documentation](run_mae.py_docs.md)

### `summary_type`

Occurrences: 1

Context: ..._embd=10,resid_pdrop=0.2,scale_attn_weights=false,summary_type=cls_index"             )         },     )     cac...

[View in documentation](run_mae.py_docs.md)

### `torch`

Occurrences: 3

Context: .../github.com/huggingface/transformers.git", #     "torch>=1.5.0", #     "torchvision>=0.6.0", #     "datas...

[View in documentation](run_mae.py_docs.md)

### `torchvision.transforms`

Occurrences: 2

Context: ...port torch from datasets import load_dataset from torchvision.transforms import Compose, Lambda, Normalize, RandomHorizont...

[View in documentation](run_mae.py_docs.md)

### `torchvision.transforms.functional`

Occurrences: 1

Context: ...mHorizontalFlip, RandomResizedCrop, ToTensor from torchvision.transforms.functional import InterpolationMode  import transformers fro...

[View in documentation](run_mae.py_docs.md)

### `total_batch_size`

Occurrences: 1

Context: ...lp": "Base learning rate: absolute_lr = base_lr * total_batch_size / 256."}     )   def collate_fn(examples):     pi...

[View in documentation](run_mae.py_docs.md)

### `total_train_batch_size`

Occurrences: 2

Context: ...images)      # Compute absolute learning rate     total_train_batch_size = (         training_args.train_batch_size * trai...

[View in documentation](run_mae.py_docs.md)

### `train_batch_size`

Occurrences: 1

Context: ... total_train_batch_size = (         training_args.train_batch_size * training_args.gradient_accumulation_steps * tra...

[View in documentation](run_mae.py_docs.md)

### `train_dataset`

Occurrences: 1

Context: ... model=model,         args=training_args,         train_dataset=ds["train"] if training_args.do_train else None, ...

[View in documentation](run_mae.py_docs.md)

### `train_dir`

Occurrences: 3

Context: ...lumn name of the images in the files."}     )     train_dir: Optional[str] = field(default=None, metadata={"h...

[View in documentation](run_mae.py_docs.md)

### `train_result`

Occurrences: 3

Context: ...nt = training_args.resume_from_checkpoint         train_result = trainer.train(resume_from_checkpoint=checkpoint...

[View in documentation](run_mae.py_docs.md)

### `train_test_split`

Occurrences: 1

Context: ...rain_val_split > 0.0:         split = ds["train"].train_test_split(data_args.train_val_split)         ds["train"] = ...

[View in documentation](run_mae.py_docs.md)

### `train_val_split`

Occurrences: 6

Context: ... "A folder containing the validation data."})     train_val_split: Optional[float] = field(         default=0.15, m...

[View in documentation](run_mae.py_docs.md)

### `training_args`

Occurrences: 31

Context: ... # See all possible arguments in src/transformers/training_args.py     # or by passing the --help flag to this sc...

[View in documentation](run_mae.py_docs.md)

### `transformers`

Occurrences: 11

Context: ...sions and  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_mae.py_docs.md)

### `transformers.utils`

Occurrences: 6

Context: ...   ViTMAEConfig,     ViTMAEForPreTraining, ) from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_mae.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   """ Pre-training a 🤗 ViT...

[View in documentation](run_mae.py_docs.md)

### `trust_remote_code`

Occurrences: 3

Context: ...et to use (via the datasets library)."}     )     trust_remote_code: bool = field(         default=False,         met...

[View in documentation](run_mae.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sys from dataclasses import dataclass, field from typing import Optional  import torch from datasets impor...

[View in documentation](run_mae.py_docs.md)

### `update_from_string`

Occurrences: 1

Context: ...model_args.config_overrides}")             config.update_from_string(model_args.config_overrides)             logger.i...

[View in documentation](run_mae.py_docs.md)

### `validation_dir`

Occurrences: 3

Context: ...": "A folder containing the training data."})     validation_dir: Optional[str] = field(default=None, metadata={"h...

[View in documentation](run_mae.py_docs.md)

### `world_size`

Occurrences: 1

Context: ..._args.gradient_accumulation_steps * training_args.world_size     )     if training_args.base_learning_rate is ...

[View in documentation](run_mae.py_docs.md)

### `xla_spawn`

Occurrences: 1

Context: ...del_card(**kwargs)   def _mp_fn(index):     # For xla_spawn (TPUs)     main()   if __name__ == "__main__":   ...

[View in documentation](run_mae.py_docs.md)

