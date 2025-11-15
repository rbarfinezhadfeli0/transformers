# Keywords: run_clip.py

**File**: `examples/pytorch/contrastive-image-text/run_clip.py`
**Keywords extracted**: 139

---

## Keyword Index

### `AutoImageProcessor`

Occurrences: 2

Context: ...mport transformers from transformers import (     AutoImageProcessor,     AutoModel,     AutoTokenizer,     HfArgument...

[View in documentation](run_clip.py_docs.md)

### `AutoModel`

Occurrences: 2

Context: ...transformers import (     AutoImageProcessor,     AutoModel,     AutoTokenizer,     HfArgumentParser,     Tra...

[View in documentation](run_clip.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...port (     AutoImageProcessor,     AutoModel,     AutoTokenizer,     HfArgumentParser,     Trainer,     TrainingA...

[View in documentation](run_clip.py_docs.md)

### `CenterCrop`

Occurrences: 2

Context: ...de, read_image from torchvision.transforms import CenterCrop, ConvertImageDtype, Normalize, Resize from torchv...

[View in documentation](run_clip.py_docs.md)

### `ConvertImageDtype`

Occurrences: 2

Context: ...ge from torchvision.transforms import CenterCrop, ConvertImageDtype, Normalize, Resize from torchvision.transforms.fu...

[View in documentation](run_clip.py_docs.md)

### `DataFrame`

Occurrences: 1

Context: ...r custom dataset (from files, python dict, pandas DataFrame, etc) at     # https://huggingface.co/docs/datase...

[View in documentation](run_clip.py_docs.md)

### `DataTrainingArguments`

Occurrences: 2

Context: ...del parameters or not."}     )   @dataclass class DataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](run_clip.py_docs.md)

### `HfArgumentParser`

Occurrences: 2

Context: ...eProcessor,     AutoModel,     AutoTokenizer,     HfArgumentParser,     Trainer,     TrainingArguments,     set_seed...

[View in documentation](run_clip.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2022 The HuggingFace Team All rights reserved. # # Licensed under the ...

[View in documentation](run_clip.py_docs.md)

### `Image`

Occurrences: 4

Context: ...from datasets import load_dataset from PIL import Image from torchvision.io import ImageReadMode, read_im...

[View in documentation](run_clip.py_docs.md)

### `ImageReadMode`

Occurrences: 2

Context: ... from PIL import Image from torchvision.io import ImageReadMode, read_image from torchvision.transforms import Ce...

[View in documentation](run_clip.py_docs.md)

### `InterpolationMode`

Occurrences: 2

Context: ...ize from torchvision.transforms.functional import InterpolationMode  import transformers from transformers import (  ...

[View in documentation](run_clip.py_docs.md)

### `ModelArguments`

Occurrences: 2

Context: ...-image-text/requirements.txt")   @dataclass class ModelArguments:     """     Arguments pertaining to which model/...

[View in documentation](run_clip.py_docs.md)

### `Optional`

Occurrences: 15

Context: ...lasses import dataclass, field from typing import Optional  import torch from datasets import load_dataset f...

[View in documentation](run_clip.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )      if training_args.should_...

[View in documentation](run_clip.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...Tokenizer,     HfArgumentParser,     Trainer,     TrainingArguments,     set_seed, ) from transformers.utils import c...

[View in documentation](run_clip.py_docs.md)

### `Transform`

Occurrences: 4

Context: ... as nn.Module, # so we jit it to be faster. class Transform(torch.nn.Module):     def __init__(self, image_si...

[View in documentation](run_clip.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...d self.validation_file is None:             raise ValueError("Need either a dataset name or a training/validat...

[View in documentation](run_clip.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...faster. class Transform(torch.nn.Module):     def __init__(self, image_size, mean, std):         super().__i...

[View in documentation](run_clip.py_docs.md)

### `__post_init__`

Occurrences: 1

Context: ...s to use for the preprocessing."},     )      def __post_init__(self):         if self.dataset_name is None and s...

[View in documentation](run_clip.py_docs.md)

### `_freeze_params`

Occurrences: 3

Context: ...te_code,     )     config = model.config      def _freeze_params(module):         for param in module.parameters()...

[View in documentation](run_clip.py_docs.md)

### `another`

Occurrences: 1

Context: ...by this script. "             "You can do it from another script, save it, and load it from here, using --t...

[View in documentation](run_clip.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...] for example in examples], dtype=torch.long)     attention_mask = torch.tensor([example["attention_mask"] for exa...

[View in documentation](run_clip.py_docs.md)

### `cache_dir`

Occurrences: 13

Context: ...lp": "Name or path of preprocessor config."})     cache_dir: Optional[str] = field(         default=None, met...

[View in documentation](run_clip.py_docs.md)

### `caption_column`

Occurrences: 10

Context: ...ontaining the full image file paths."},     )     caption_column: Optional[str] = field(         default="caption"...

[View in documentation](run_clip.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...s,     set_seed, ) from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_clip.py_docs.md)

### `class`

Occurrences: 3

Context: ...astive-image-text/requirements.txt")   @dataclass class ModelArguments:     """     Arguments pertaining ...

[View in documentation](run_clip.py_docs.md)

### `collate_fn`

Occurrences: 2

Context: ...    x = self.transforms(x)         return x   def collate_fn(examples):     pixel_values = torch.stack([exampl...

[View in documentation](run_clip.py_docs.md)

### `column_names`

Occurrences: 12

Context: ...d targets.     if training_args.do_train:         column_names = dataset["train"].column_names     elif training...

[View in documentation](run_clip.py_docs.md)

### `config_name`

Occurrences: 1

Context: ...dentifier from huggingface.co/models"},     )     config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_clip.py_docs.md)

### `create_model_card`

Occurrences: 1

Context: ...r.push_to_hub(**kwargs)     else:         trainer.create_model_card(**kwargs)   if __name__ == "__main__":     main()...

[View in documentation](run_clip.py_docs.md)

### `data_args`

Occurrences: 37

Context: ...arse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_file(json_file...

[View in documentation](run_clip.py_docs.md)

### `data_collator`

Occurrences: 1

Context: ...taset if training_args.do_eval else None,         data_collator=collate_fn,     )      # 9. Training     if train...

[View in documentation](run_clip.py_docs.md)

### `data_dir`

Occurrences: 3

Context: ...et to use (via the datasets library)."}     )     data_dir: Optional[str] = field(default=None, metadata={"h...

[View in documentation](run_clip.py_docs.md)

### `data_files`

Occurrences: 5

Context: ...gs.trust_remote_code,         )     else:         data_files = {}         if data_args.train_file is not None:...

[View in documentation](run_clip.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...ging import os import sys from dataclasses import dataclass, field from typing import Optional  import torch ...

[View in documentation](run_clip.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...sk) """  import logging import os import sys from dataclasses import dataclass, field from typing import Option...

[View in documentation](run_clip.py_docs.md)

### `dataset_args`

Occurrences: 1

Context: ...aset_config_name is not None:             kwargs["dataset_args"] = data_args.dataset_config_name             kwa...

[View in documentation](run_clip.py_docs.md)

### `dataset_columns`

Occurrences: 5

Context: ...  # 6. Get the column names for input/target.     dataset_columns = dataset_name_mapping.get(data_args.dataset_name...

[View in documentation](run_clip.py_docs.md)

### `dataset_config_name`

Occurrences: 5

Context: ...et to use (via the datasets library)."}     )     dataset_config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_clip.py_docs.md)

### `dataset_name`

Occurrences: 9

Context: ...put our model for training and eval.     """      dataset_name: Optional[str] = field(         default=None, met...

[View in documentation](run_clip.py_docs.md)

### `dataset_name_mapping`

Occurrences: 2

Context: ...lidation_file` should be a csv or a json file."   dataset_name_mapping = {     "image_caption_dataset.py": ("image_path"...

[View in documentation](run_clip.py_docs.md)

### `dataset_tags`

Occurrences: 1

Context: ...ta_args.dataset_name is not None:         kwargs["dataset_tags"] = data_args.dataset_name         if data_args.d...

[View in documentation](run_clip.py_docs.md)

### `datasets`

Occurrences: 16

Context: ...torch>=1.5.0", #     "torchvision>=0.6.0", #     "datasets>=1.8.0", # ] # ///  """ Training a CLIP like dual...

[View in documentation](run_clip.py_docs.md)

### `do_eval`

Occurrences: 6

Context: ...aset["train"].column_names     elif training_args.do_eval:         column_names = dataset["validation"].col...

[View in documentation](run_clip.py_docs.md)

### `do_predict`

Occurrences: 1

Context: ... to do. Please pass `do_train`, `do_eval` and/or `do_predict`.")         return      # 6. Get the column names...

[View in documentation](run_clip.py_docs.md)

### `do_train`

Occurrences: 6

Context: ...tokenize inputs and targets.     if training_args.do_train:         column_names = dataset["train"].column_n...

[View in documentation](run_clip.py_docs.md)

### `enable_default_handler`

Occurrences: 1

Context: ...rbosity(log_level)     transformers.utils.logging.enable_default_handler()     transformers.utils.logging.enable_explicit_...

[View in documentation](run_clip.py_docs.md)

### `enable_explicit_format`

Occurrences: 1

Context: ..._default_handler()     transformers.utils.logging.enable_explicit_format()      # Log on each process the small summary:  ...

[View in documentation](run_clip.py_docs.md)

### `eval_dataset`

Occurrences: 11

Context: ...("--do_eval requires a train validation")         eval_dataset = dataset["validation"]         if data_args.max_...

[View in documentation](run_clip.py_docs.md)

### `files`

Occurrences: 5

Context: ...en to use as HTTP bearer authorization for remote files. If not specified, will use the token "          ...

[View in documentation](run_clip.py_docs.md)

### `filter_corrupt_images`

Occurrences: 3

Context: ...image in images]         return examples      def filter_corrupt_images(examples):         """remove problematic images""...

[View in documentation](run_clip.py_docs.md)

### `finetuned_from`

Occurrences: 6

Context: ...  # 11. Write Training Stats and push to hub.     finetuned_from = model_args.model_name_or_path     # If from a l...

[View in documentation](run_clip.py_docs.md)

### `forward`

Occurrences: 1

Context: ...         Normalize(mean, std),         )      def forward(self, x) -> torch.Tensor:         """`x` should b...

[View in documentation](run_clip.py_docs.md)

### `freeze_text_model`

Occurrences: 2

Context: ...e the vision model parameters or not."}     )     freeze_text_model: bool = field(         default=False, metadata={"...

[View in documentation](run_clip.py_docs.md)

### `freeze_vision_model`

Occurrences: 2

Context: ...ocal machine."             )         },     )     freeze_vision_model: bool = field(         default=False, metadata={"...

[View in documentation](run_clip.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...tokenizer_name:         tokenizer = AutoTokenizer.from_pretrained(             model_args.tokenizer_name,          ...

[View in documentation](run_clip.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...t_verbosity_info()      log_level = training_args.get_process_log_level()     logger.setLevel(log_level)     transformers...

[View in documentation](run_clip.py_docs.md)

### `here`

Occurrences: 2

Context: ...log_level is passive, so we set log level at info here to have that default.         transformers.utils....

[View in documentation](run_clip.py_docs.md)

### `huggingface.co`

Occurrences: 6

Context: ...ision and text models: Vision models: ViT(https://huggingface.co/models?filter=vit), CLIP (https://huggingface.co/...

[View in documentation](run_clip.py_docs.md)

### `image_caption_dataset`

Occurrences: 1

Context: ... or a json file."   dataset_name_mapping = {     "image_caption_dataset.py": ("image_path", "caption"), }   # We use torc...

[View in documentation](run_clip.py_docs.md)

### `image_column`

Occurrences: 13

Context: ...The data directory containing input files."})     image_column: Optional[str] = field(         default="image_pa...

[View in documentation](run_clip.py_docs.md)

### `image_file`

Occurrences: 4

Context: ...rm_images(examples):         images = [read_image(image_file, mode=ImageReadMode.RGB) for image_file in exampl...

[View in documentation](run_clip.py_docs.md)

### `image_mean`

Occurrences: 1

Context: ... config.vision_config.image_size, image_processor.image_mean, image_processor.image_std     )     image_transf...

[View in documentation](run_clip.py_docs.md)

### `image_path`

Occurrences: 2

Context: ...e_column: Optional[str] = field(         default="image_path",         metadata={"help": "The name of the colu...

[View in documentation](run_clip.py_docs.md)

### `image_processor`

Occurrences: 5

Context: ...e, using --tokenizer_name."         )      # Load image_processor, in this script we only use this to get the mean ...

[View in documentation](run_clip.py_docs.md)

### `image_processor_name`

Occurrences: 2

Context: ...or path if not the same as model_name"}     )     image_processor_name: str = field(default=None, metadata={"help": "Nam...

[View in documentation](run_clip.py_docs.md)

### `image_size`

Occurrences: 4

Context: ...ransform(torch.nn.Module):     def __init__(self, image_size, mean, std):         super().__init__()         s...

[View in documentation](run_clip.py_docs.md)

### `image_std`

Occurrences: 1

Context: ...size, image_processor.image_mean, image_processor.image_std     )     image_transformations = torch.jit.scrip...

[View in documentation](run_clip.py_docs.md)

### `image_transformations`

Occurrences: 4

Context: ... transforms and jit it for faster processing.     image_transformations = Transform(         config.vision_config.image_s...

[View in documentation](run_clip.py_docs.md)

### `input_ids`

Occurrences: 6

Context: ...ple["pixel_values"] for example in examples])     input_ids = torch.tensor([example["input_ids"] for example ...

[View in documentation](run_clip.py_docs.md)

### `json_file`

Occurrences: 1

Context: ...data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:         m...

[View in documentation](run_clip.py_docs.md)

### `keep_in_memory`

Occurrences: 1

Context: ...      cache_dir=model_args.cache_dir,             keep_in_memory=False,             data_dir=data_args.data_dir,  ...

[View in documentation](run_clip.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...mport Optional  import torch from datasets import load_dataset from PIL import Image from torchvision.io import ...

[View in documentation](run_clip.py_docs.md)

### `load_from_cache_file`

Occurrences: 2

Context: ...=data_args.preprocessing_num_workers,             load_from_cache_file=not data_args.overwrite_cache,             desc="...

[View in documentation](run_clip.py_docs.md)

### `loading_datasets`

Occurrences: 1

Context: ...tc) at     # https://huggingface.co/docs/datasets/loading_datasets.      # 5. Load pretrained model, tokenizer, and ...

[View in documentation](run_clip.py_docs.md)

### `local_process_index`

Occurrences: 1

Context: ...r.warning(         f"Process rank: {training_args.local_process_index}, device: {training_args.device}, n_gpu: {trainin...

[View in documentation](run_clip.py_docs.md)

### `log_level`

Occurrences: 4

Context: ...hould_log:         # The default of training_args.log_level is passive, so we set log level at info here to h...

[View in documentation](run_clip.py_docs.md)

### `log_metrics`

Occurrences: 2

Context: ...trained(training_args.output_dir)         trainer.log_metrics("train", train_result.metrics)         trainer.sa...

[View in documentation](run_clip.py_docs.md)

### `logging`

Occurrences: 9

Context: ...ggingface.co/models?filter=fill-mask) """  import logging import os import sys from dataclasses import data...

[View in documentation](run_clip.py_docs.md)

### `max_eval_samples`

Occurrences: 5

Context: ...value if set."             )         },     )     max_eval_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_clip.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...olumn])         text_inputs = tokenizer(captions, max_length=data_args.max_seq_length, padding="max_length", t...

[View in documentation](run_clip.py_docs.md)

### `max_seq_length`

Occurrences: 2

Context: ...uation data file (a jsonlines file)."},     )     max_seq_length: Optional[int] = field(         default=128,     ...

[View in documentation](run_clip.py_docs.md)

### `max_train_samples`

Occurrences: 5

Context: ...ll be padded."             )         },     )     max_train_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_clip.py_docs.md)

### `model_args`

Occurrences: 33

Context: ...   # let's parse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_fil...

[View in documentation](run_clip.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...Pretrained config name or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field...

[View in documentation](run_clip.py_docs.md)

### `model_name_or_path`

Occurrences: 6

Context: ...to fine-tune, or train from scratch.     """      model_name_or_path: str = field(         metadata={"help": "Path to ...

[View in documentation](run_clip.py_docs.md)

### `model_revision`

Occurrences: 3

Context: ... pretrained models downloaded from s3"}     )     model_revision: str = field(         default="main",         met...

[View in documentation](run_clip.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}, "         + f"distributed...

[View in documentation](run_clip.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...stance of `PIL.Image.Image`"""         with torch.no_grad():             x = self.transforms(x)         ret...

[View in documentation](run_clip.py_docs.md)

### `num_proc`

Occurrences: 4

Context: ...             filter_corrupt_images, batched=True, num_proc=data_args.preprocessing_num_workers         )    ...

[View in documentation](run_clip.py_docs.md)

### `output_dir`

Occurrences: 2

Context: ...)         tokenizer.save_pretrained(training_args.output_dir)         image_processor.save_pretrained(training...

[View in documentation](run_clip.py_docs.md)

### `overwrite_cache`

Occurrences: 3

Context: ...value if set."             )         },     )     overwrite_cache: bool = field(         default=False, metadata={"...

[View in documentation](run_clip.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ...         + f"distributed training: {training_args.parallel_mode.value == 'distributed'}, 16-bits training: {train...

[View in documentation](run_clip.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_args_into_dataclasses()      # 2. Setup logging     logging.basicConfig...

[View in documentation](run_clip.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:...

[View in documentation](run_clip.py_docs.md)

### `pixel_values`

Occurrences: 5

Context: ...         return x   def collate_fn(examples):     pixel_values = torch.stack([example["pixel_values"] for exampl...

[View in documentation](run_clip.py_docs.md)

### `preprocessing_num_workers`

Occurrences: 5

Context: ...e cached training and evaluation sets"}     )     preprocessing_num_workers: Optional[int] = field(         default=None,    ...

[View in documentation](run_clip.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ..."] = data_args.dataset_name      if training_args.push_to_hub:         trainer.push_to_hub(**kwargs)     else: ...

[View in documentation](run_clip.py_docs.md)

### `read_image`

Occurrences: 2

Context: ...t Image from torchvision.io import ImageReadMode, read_image from torchvision.transforms import CenterCrop, Co...

[View in documentation](run_clip.py_docs.md)

### `remove_columns`

Occurrences: 2

Context: ...e_captions,             batched=True,             remove_columns=[col for col in column_names if col != image_colu...

[View in documentation](run_clip.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   logger = logging.getLogger(__name__)  # Will er...

[View in documentation](run_clip.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...r param in module.parameters():             param.requires_grad = False      if model_args.freeze_vision_model:  ...

[View in documentation](run_clip.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 3

Context: ...       checkpoint = None         if training_args.resume_from_checkpoint is not None:             checkpoint = training_ar...

[View in documentation](run_clip.py_docs.md)

### `return_loss`

Occurrences: 1

Context: ...       "attention_mask": attention_mask,         "return_loss": True,     }   def main():     # 1. Parse input ...

[View in documentation](run_clip.py_docs.md)

### `save_metrics`

Occurrences: 2

Context: ...cs("train", train_result.metrics)         trainer.save_metrics("train", train_result.metrics)         trainer.sa...

[View in documentation](run_clip.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...esume_from_checkpoint=checkpoint)         trainer.save_model()         tokenizer.save_pretrained(training_args...

[View in documentation](run_clip.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...t)         trainer.save_model()         tokenizer.save_pretrained(training_args.output_dir)         image_processor...

[View in documentation](run_clip.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...cs("train", train_result.metrics)         trainer.save_state()      # 10. Evaluation     if training_args.do_e...

[View in documentation](run_clip.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...ntParser,     Trainer,     TrainingArguments,     set_seed, ) from transformers.utils import check_min_versi...

[View in documentation](run_clip.py_docs.md)

### `set_transform`

Occurrences: 2

Context: ...ataset takes too much time.         train_dataset.set_transform(transform_images)      if training_args.do_eval: ...

[View in documentation](run_clip.py_docs.md)

### `set_verbosity`

Occurrences: 1

Context: ...etLevel(log_level)     transformers.utils.logging.set_verbosity(log_level)     transformers.utils.logging.enable_...

[View in documentation](run_clip.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... that default.         transformers.utils.logging.set_verbosity_info()      log_level = training_args.get_process_log_...

[View in documentation](run_clip.py_docs.md)

### `should_log`

Occurrences: 1

Context: ...Handler(sys.stdout)],     )      if training_args.should_log:         # The default of training_args.log_level...

[View in documentation](run_clip.py_docs.md)

### `text_inputs`

Occurrences: 3

Context: ...captions = list(examples[caption_column])         text_inputs = tokenizer(captions, max_length=data_args.max_se...

[View in documentation](run_clip.py_docs.md)

### `text_model`

Occurrences: 1

Context: ...s.freeze_text_model:         _freeze_params(model.text_model)      # set seed for torch dataloaders     set_se...

[View in documentation](run_clip.py_docs.md)

### `tokenize_captions`

Occurrences: 3

Context: ... input captions and transform the images.     def tokenize_captions(examples):         captions = list(examples[capti...

[View in documentation](run_clip.py_docs.md)

### `tokenizer_name`

Occurrences: 4

Context: ...or path if not the same as model_name"}     )     tokenizer_name: Optional[str] = field(         default=None, met...

[View in documentation](run_clip.py_docs.md)

### `torch`

Occurrences: 14

Context: .../github.com/huggingface/transformers.git", #     "torch>=1.5.0", #     "torchvision>=0.6.0", #     "datas...

[View in documentation](run_clip.py_docs.md)

### `torchvision.io`

Occurrences: 1

Context: ...ts import load_dataset from PIL import Image from torchvision.io import ImageReadMode, read_image from torchvision...

[View in documentation](run_clip.py_docs.md)

### `torchvision.transforms`

Occurrences: 2

Context: ...chvision.io import ImageReadMode, read_image from torchvision.transforms import CenterCrop, ConvertImageDtype, Normalize, ...

[View in documentation](run_clip.py_docs.md)

### `torchvision.transforms.functional`

Occurrences: 1

Context: ...erCrop, ConvertImageDtype, Normalize, Resize from torchvision.transforms.functional import InterpolationMode  import transformers fro...

[View in documentation](run_clip.py_docs.md)

### `train_dataset`

Occurrences: 11

Context: ...or("--do_train requires a train dataset")         train_dataset = dataset["train"]         if data_args.max_train...

[View in documentation](run_clip.py_docs.md)

### `train_file`

Occurrences: 8

Context: ...asets containing the image captions."},     )     train_file: Optional[str] = field(         default=None, met...

[View in documentation](run_clip.py_docs.md)

### `train_result`

Occurrences: 3

Context: ...nt = training_args.resume_from_checkpoint         train_result = trainer.train(resume_from_checkpoint=checkpoint...

[View in documentation](run_clip.py_docs.md)

### `training_args`

Occurrences: 27

Context: ... # See all possible arguments in src/transformers/training_args.py     # or by passing the --help flag to this sc...

[View in documentation](run_clip.py_docs.md)

### `transform_images`

Occurrences: 3

Context: ...s.attention_mask         return examples      def transform_images(examples):         images = [read_image(image_fil...

[View in documentation](run_clip.py_docs.md)

### `transformers`

Occurrences: 11

Context: ... License.  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_clip.py_docs.md)

### `transformers.utils`

Occurrences: 6

Context: ...iner,     TrainingArguments,     set_seed, ) from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_clip.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   logger = logging.getLogg...

[View in documentation](run_clip.py_docs.md)

### `trust_remote_code`

Occurrences: 11

Context: ...uggingface`)."             )         },     )     trust_remote_code: bool = field(         default=False,         met...

[View in documentation](run_clip.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sys from dataclasses import dataclass, field from typing import Optional  import torch from datasets impor...

[View in documentation](run_clip.py_docs.md)

### `use_fast`

Occurrences: 2

Context: ...      cache_dir=model_args.cache_dir,             use_fast=model_args.use_fast_tokenizer,             token=...

[View in documentation](run_clip.py_docs.md)

### `use_fast_tokenizer`

Occurrences: 3

Context: ...branch name, tag name or commit id)."},     )     use_fast_tokenizer: bool = field(         default=True,         meta...

[View in documentation](run_clip.py_docs.md)

### `valid_images`

Occurrences: 4

Context: ...:         """remove problematic images"""         valid_images = []         for image_file in examples[image_col...

[View in documentation](run_clip.py_docs.md)

### `validation_file`

Occurrences: 8

Context: ...raining data file (a jsonlines file)."}     )     validation_file: Optional[str] = field(         default=None,    ...

[View in documentation](run_clip.py_docs.md)

### `vision_config`

Occurrences: 1

Context: ...image_transformations = Transform(         config.vision_config.image_size, image_processor.image_mean, image_pro...

[View in documentation](run_clip.py_docs.md)

### `vision_model`

Occurrences: 1

Context: ...freeze_vision_model:         _freeze_params(model.vision_model)      if model_args.freeze_text_model:         _f...

[View in documentation](run_clip.py_docs.md)

