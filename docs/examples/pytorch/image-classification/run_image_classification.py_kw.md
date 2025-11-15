# Keywords: run_image_classification.py

**File**: `examples/pytorch/image-classification/run_image_classification.py`
**Keywords extracted**: 110

---

## Keyword Index

### `AutoConfig`

Occurrences: 2

Context: ...(     MODEL_FOR_IMAGE_CLASSIFICATION_MAPPING,     AutoConfig,     AutoImageProcessor,     AutoModelForImageCla...

[View in documentation](run_image_classification.py_docs.md)

### `AutoImageProcessor`

Occurrences: 2

Context: ...IMAGE_CLASSIFICATION_MAPPING,     AutoConfig,     AutoImageProcessor,     AutoModelForImageClassification,     HfArgum...

[View in documentation](run_image_classification.py_docs.md)

### `AutoModelForImageClassification`

Occurrences: 2

Context: ...PING,     AutoConfig,     AutoImageProcessor,     AutoModelForImageClassification,     HfArgumentParser,     TimmWrapperImageProces...

[View in documentation](run_image_classification.py_docs.md)

### `CenterCrop`

Occurrences: 2

Context: ...rt Image from torchvision.transforms import (     CenterCrop,     Compose,     Lambda,     Normalize,     Rand...

[View in documentation](run_image_classification.py_docs.md)

### `DataTrainingArguments`

Occurrences: 2

Context: ...      return im.convert("RGB")   @dataclass class DataTrainingArguments:     """     Arguments pertaining to what data we...

[View in documentation](run_image_classification.py_docs.md)

### `EvalPrediction`

Occurrences: 1

Context: ...Define our compute_metrics function. It takes an `EvalPrediction` object (a namedtuple with a     # predictions an...

[View in documentation](run_image_classification.py_docs.md)

### `HfArgumentParser`

Occurrences: 3

Context: ...ocessor,     AutoModelForImageClassification,     HfArgumentParser,     TimmWrapperImageProcessor,     Trainer,     ...

[View in documentation](run_image_classification.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python # Copyright 2021 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](run_image_classification.py_docs.md)

### `Image`

Occurrences: 2

Context: ...from datasets import load_dataset from PIL import Image from torchvision.transforms import (     CenterCr...

[View in documentation](run_image_classification.py_docs.md)

### `ModelArguments`

Occurrences: 2

Context: ...tion directory."             )   @dataclass class ModelArguments:     """     Arguments pertaining to which model/...

[View in documentation](run_image_classification.py_docs.md)

### `Optional`

Occurrences: 11

Context: ...lasses import dataclass, field from typing import Optional  import evaluate import numpy as np import torch ...

[View in documentation](run_image_classification.py_docs.md)

### `RandomHorizontalFlip`

Occurrences: 2

Context: ...Crop,     Compose,     Lambda,     Normalize,     RandomHorizontalFlip,     RandomResizedCrop,     Resize,     ToTensor,...

[View in documentation](run_image_classification.py_docs.md)

### `RandomResizedCrop`

Occurrences: 2

Context: ...bda,     Normalize,     RandomHorizontalFlip,     RandomResizedCrop,     Resize,     ToTensor, )  import transformers...

[View in documentation](run_image_classification.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ...mt="%m/%d/%Y %H:%M:%S",         handlers=[logging.StreamHandler(sys.stdout)],     )      if training_args.should_...

[View in documentation](run_image_classification.py_docs.md)

### `TimmWrapperImageProcessor`

Occurrences: 2

Context: ...ForImageClassification,     HfArgumentParser,     TimmWrapperImageProcessor,     Trainer,     TrainingArguments,     set_seed...

[View in documentation](run_image_classification.py_docs.md)

### `ToTensor`

Occurrences: 3

Context: ...ontalFlip,     RandomResizedCrop,     Resize,     ToTensor, )  import transformers from transformers import ...

[View in documentation](run_image_classification.py_docs.md)

### `TrainingArguments`

Occurrences: 2

Context: ...,     TimmWrapperImageProcessor,     Trainer,     TrainingArguments,     set_seed, ) from transformers.utils import c...

[View in documentation](run_image_classification.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...d self.validation_dir is None):             raise ValueError(                 "You must specify either a datas...

[View in documentation](run_image_classification.py_docs.md)

### `__post_init__`

Occurrences: 1

Context: ...he labels. Defaults to 'label'."},     )      def __post_init__(self):         if self.dataset_name is None and (...

[View in documentation](run_image_classification.py_docs.md)

### `cache_dir`

Occurrences: 13

Context: ...or path if not the same as model_name"}     )     cache_dir: Optional[str] = field(         default=None, met...

[View in documentation](run_image_classification.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...s,     set_seed, ) from transformers.utils import check_min_version from transformers.utils.versions import require_v...

[View in documentation](run_image_classification.py_docs.md)

### `class`

Occurrences: 3

Context: ...(f)         return im.convert("RGB")   @dataclass class DataTrainingArguments:     """     Arguments pert...

[View in documentation](run_image_classification.py_docs.md)

### `collate_fn`

Occurrences: 2

Context: ....join(dataset_column_names)}."         )      def collate_fn(examples):         pixel_values = torch.stack([ex...

[View in documentation](run_image_classification.py_docs.md)

### `column_names`

Occurrences: 2

Context: ...   )      dataset_column_names = dataset["train"].column_names if "train" in dataset else dataset["validation"]....

[View in documentation](run_image_classification.py_docs.md)

### `compute_metrics`

Occurrences: 4

Context: ...cache_dir=model_args.cache_dir)      # Define our compute_metrics function. It takes an `EvalPrediction` object (a ...

[View in documentation](run_image_classification.py_docs.md)

### `config_name`

Occurrences: 2

Context: ... the list: " + ", ".join(MODEL_TYPES)},     )     config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_image_classification.py_docs.md)

### `create_model_card`

Occurrences: 1

Context: ...r.push_to_hub(**kwargs)     else:         trainer.create_model_card(**kwargs)   if __name__ == "__main__":     main()...

[View in documentation](run_image_classification.py_docs.md)

### `data_args`

Occurrences: 29

Context: ...arse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_file(json_file...

[View in documentation](run_image_classification.py_docs.md)

### `data_collator`

Occurrences: 1

Context: ...        processing_class=image_processor,         data_collator=collate_fn,     )      # Training     if training...

[View in documentation](run_image_classification.py_docs.md)

### `data_files`

Occurrences: 5

Context: ...gs.trust_remote_code,         )     else:         data_files = {}         if data_args.train_dir is not None: ...

[View in documentation](run_image_classification.py_docs.md)

### `dataclass`

Occurrences: 3

Context: ...ging import os import sys from dataclasses import dataclass, field from typing import Optional  import evalua...

[View in documentation](run_image_classification.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...] # ///  import logging import os import sys from dataclasses import dataclass, field from typing import Option...

[View in documentation](run_image_classification.py_docs.md)

### `dataset_column_names`

Occurrences: 5

Context: ...   cache_dir=model_args.cache_dir,         )      dataset_column_names = dataset["train"].column_names if "train" in dat...

[View in documentation](run_image_classification.py_docs.md)

### `dataset_config_name`

Occurrences: 2

Context: ...dataset hosted on the hub)."         },     )     dataset_config_name: Optional[str] = field(         default=None, met...

[View in documentation](run_image_classification.py_docs.md)

### `dataset_name`

Occurrences: 7

Context: ...pecify     them on the command line.     """      dataset_name: Optional[str] = field(         default=None,    ...

[View in documentation](run_image_classification.py_docs.md)

### `datasets`

Occurrences: 6

Context: ...torch>=1.5.0", #     "torchvision>=0.6.0", #     "datasets>=2.14.0", #     "evaluate", #     "scikit-learn",...

[View in documentation](run_image_classification.py_docs.md)

### `do_eval`

Occurrences: 4

Context: ...transform(train_transforms)      if training_args.do_eval:         if "validation" not in dataset:         ...

[View in documentation](run_image_classification.py_docs.md)

### `do_train`

Occurrences: 4

Context: ...       return example_batch      if training_args.do_train:         if "train" not in dataset:             r...

[View in documentation](run_image_classification.py_docs.md)

### `enable_default_handler`

Occurrences: 1

Context: ...rbosity(log_level)     transformers.utils.logging.enable_default_handler()     transformers.utils.logging.enable_explicit_...

[View in documentation](run_image_classification.py_docs.md)

### `enable_explicit_format`

Occurrences: 1

Context: ..._default_handler()     transformers.utils.logging.enable_explicit_format()      # Log on each process the small summary:  ...

[View in documentation](run_image_classification.py_docs.md)

### `eval_dataset`

Occurrences: 1

Context: ...in"] if training_args.do_train else None,         eval_dataset=dataset["validation"] if training_args.do_eval el...

[View in documentation](run_image_classification.py_docs.md)

### `evaluate`

Occurrences: 4

Context: ...hvision>=0.6.0", #     "datasets>=2.14.0", #     "evaluate", #     "scikit-learn", # ] # ///  import logging...

[View in documentation](run_image_classification.py_docs.md)

### `example_batch`

Occurrences: 8

Context: ...            ]         )      def train_transforms(example_batch):         """Apply _train_transforms across a bat...

[View in documentation](run_image_classification.py_docs.md)

### `finetuned_from`

Occurrences: 1

Context: ... (optionally) push to hub     kwargs = {         "finetuned_from": model_args.model_name_or_path,         "tasks":...

[View in documentation](run_image_classification.py_docs.md)

### `finetuning_task`

Occurrences: 1

Context: ...l2id=label2id,         id2label=id2label,         finetuning_task="image-classification",         cache_dir=model_a...

[View in documentation](run_image_classification.py_docs.md)

### `from_pretrained`

Occurrences: 3

Context: ... references=p.label_ids)      config = AutoConfig.from_pretrained(         model_args.config_name or model_args.mod...

[View in documentation](run_image_classification.py_docs.md)

### `from_tf`

Occurrences: 1

Context: ...d(         model_args.model_name_or_path,         from_tf=bool(".ckpt" in model_args.model_name_or_path),  ...

[View in documentation](run_image_classification.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...t_verbosity_info()      log_level = training_args.get_process_log_level()     logger.setLevel(log_level)     transformers...

[View in documentation](run_image_classification.py_docs.md)

### `huggingface.co`

Occurrences: 1

Context: ...Path to pretrained model or model identifier from huggingface.co/models"},     )     model_type: Optional[str] = f...

[View in documentation](run_image_classification.py_docs.md)

### `ignore_mismatched_sizes`

Occurrences: 3

Context: ...ocal machine."             )         },     )     ignore_mismatched_sizes: bool = field(         default=False,         met...

[View in documentation](run_image_classification.py_docs.md)

### `image_column_name`

Occurrences: 7

Context: ...value if set."             )         },     )     image_column_name: str = field(         default="image",         me...

[View in documentation](run_image_classification.py_docs.md)

### `image_mean`

Occurrences: 2

Context: ...on transform         if hasattr(image_processor, "image_mean") and hasattr(image_processor, "image_std"):     ...

[View in documentation](run_image_classification.py_docs.md)

### `image_processor`

Occurrences: 13

Context: ...zes=model_args.ignore_mismatched_sizes,     )     image_processor = AutoImageProcessor.from_pretrained(         mod...

[View in documentation](run_image_classification.py_docs.md)

### `image_processor_name`

Occurrences: 2

Context: ...branch name, tag name or commit id)."},     )     image_processor_name: str = field(default=None, metadata={"help": "Nam...

[View in documentation](run_image_classification.py_docs.md)

### `image_std`

Occurrences: 2

Context: ...ssor, "image_mean") and hasattr(image_processor, "image_std"):             normalize = Normalize(mean=image_p...

[View in documentation](run_image_classification.py_docs.md)

### `into`

Occurrences: 1

Context: ...  Using `HfArgumentParser` we can turn this class into argparse arguments to be able to specify     them...

[View in documentation](run_image_classification.py_docs.md)

### `json_file`

Occurrences: 1

Context: ...data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:         m...

[View in documentation](run_image_classification.py_docs.md)

### `label_column_name`

Occurrences: 7

Context: ...the image data. Defaults to 'image'."},     )     label_column_name: str = field(         default="label",         me...

[View in documentation](run_image_classification.py_docs.md)

### `label_ids`

Occurrences: 2

Context: ...object (a namedtuple with a     # predictions and label_ids field) and has to return a dictionary string to f...

[View in documentation](run_image_classification.py_docs.md)

### `load_dataset`

Occurrences: 3

Context: ...ort numpy as np import torch from datasets import load_dataset from PIL import Image from torchvision.transforms...

[View in documentation](run_image_classification.py_docs.md)

### `local_process_index`

Occurrences: 1

Context: ...r.warning(         f"Process rank: {training_args.local_process_index}, device: {training_args.device}, n_gpu: {trainin...

[View in documentation](run_image_classification.py_docs.md)

### `log_level`

Occurrences: 4

Context: ...hould_log:         # The default of training_args.log_level is passive, so we set log level at info here to h...

[View in documentation](run_image_classification.py_docs.md)

### `log_metrics`

Occurrences: 2

Context: ...int)         trainer.save_model()         trainer.log_metrics("train", train_result.metrics)         trainer.sa...

[View in documentation](run_image_classification.py_docs.md)

### `logging`

Occurrences: 9

Context: ...valuate", #     "scikit-learn", # ] # ///  import logging import os import sys from dataclasses import data...

[View in documentation](run_image_classification.py_docs.md)

### `max_eval_samples`

Occurrences: 3

Context: ...value if set."             )         },     )     max_eval_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_image_classification.py_docs.md)

### `max_train_samples`

Occurrences: 3

Context: ...to split off of train for validation."}     )     max_train_samples: Optional[int] = field(         default=None,    ...

[View in documentation](run_image_classification.py_docs.md)

### `model_args`

Occurrences: 27

Context: ...   # let's parse it to get our arguments.         model_args, data_args, training_args = parser.parse_json_fil...

[View in documentation](run_image_classification.py_docs.md)

### `model_name`

Occurrences: 1

Context: ...Pretrained config name or path if not the same as model_name"}     )     cache_dir: Optional[str] = field(    ...

[View in documentation](run_image_classification.py_docs.md)

### `model_name_or_path`

Occurrences: 6

Context: ...izer we are going to fine-tune from.     """      model_name_or_path: str = field(         default="google/vit-base-pa...

[View in documentation](run_image_classification.py_docs.md)

### `model_revision`

Occurrences: 4

Context: ... pretrained models downloaded from s3"}     )     model_revision: str = field(         default="main",         met...

[View in documentation](run_image_classification.py_docs.md)

### `model_type`

Occurrences: 2

Context: ...FICATION_MAPPING.keys()) MODEL_TYPES = tuple(conf.model_type for conf in MODEL_CONFIG_CLASSES)   def pil_loade...

[View in documentation](run_image_classification.py_docs.md)

### `n_gpu`

Occurrences: 2

Context: ...l_process_index}, device: {training_args.device}, n_gpu: {training_args.n_gpu}, "         + f"distributed...

[View in documentation](run_image_classification.py_docs.md)

### `num_labels`

Occurrences: 1

Context: ...ig_name or model_args.model_name_or_path,         num_labels=len(labels),         label2id=label2id,         i...

[View in documentation](run_image_classification.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...om typing import Optional  import evaluate import numpy as np import torch from datasets import load_data...

[View in documentation](run_image_classification.py_docs.md)

### `parallel_mode`

Occurrences: 1

Context: ...         + f"distributed training: {training_args.parallel_mode.value == 'distributed'}, 16-bits training: {train...

[View in documentation](run_image_classification.py_docs.md)

### `parse_args_into_dataclasses`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_args_into_dataclasses()      # Setup logging     logging.basicConfig(  ...

[View in documentation](run_image_classification.py_docs.md)

### `parse_json_file`

Occurrences: 1

Context: ...    model_args, data_args, training_args = parser.parse_json_file(json_file=os.path.abspath(sys.argv[1]))     else:...

[View in documentation](run_image_classification.py_docs.md)

### `pil_img`

Occurrences: 4

Context: ..."pixel_values"] = [             _train_transforms(pil_img.convert("RGB")) for pil_img in example_batch[data...

[View in documentation](run_image_classification.py_docs.md)

### `pil_loader`

Occurrences: 1

Context: ...odel_type for conf in MODEL_CONFIG_CLASSES)   def pil_loader(path: str):     with open(path, "rb") as f:      ...

[View in documentation](run_image_classification.py_docs.md)

### `pixel_values`

Occurrences: 6

Context: ...         )      def collate_fn(examples):         pixel_values = torch.stack([example["pixel_values"] for exampl...

[View in documentation](run_image_classification.py_docs.md)

### `processing_class`

Occurrences: 1

Context: ...         compute_metrics=compute_metrics,         processing_class=image_processor,         data_collator=collate_fn...

[View in documentation](run_image_classification.py_docs.md)

### `push_to_hub`

Occurrences: 2

Context: ...ification", "vision"],     }     if training_args.push_to_hub:         trainer.push_to_hub(**kwargs)     else: ...

[View in documentation](run_image_classification.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...n_version from transformers.utils.versions import require_version   """ Fine-tuning a 🤗 Transformers model for imag...

[View in documentation](run_image_classification.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 3

Context: ...       checkpoint = None         if training_args.resume_from_checkpoint is not None:             checkpoint = training_ar...

[View in documentation](run_image_classification.py_docs.md)

### `save_metrics`

Occurrences: 2

Context: ...cs("train", train_result.metrics)         trainer.save_metrics("train", train_result.metrics)         trainer.sa...

[View in documentation](run_image_classification.py_docs.md)

### `save_model`

Occurrences: 1

Context: ...esume_from_checkpoint=checkpoint)         trainer.save_model()         trainer.log_metrics("train", train_resu...

[View in documentation](run_image_classification.py_docs.md)

### `save_state`

Occurrences: 1

Context: ...cs("train", train_result.metrics)         trainer.save_state()      # Evaluation     if training_args.do_eval:...

[View in documentation](run_image_classification.py_docs.md)

### `scratch`

Occurrences: 1

Context: ...None,         metadata={"help": "If training from scratch, pass a model type from the list: " + ", ".join(M...

[View in documentation](run_image_classification.py_docs.md)

### `set_seed`

Occurrences: 2

Context: ...rocessor,     Trainer,     TrainingArguments,     set_seed, ) from transformers.utils import check_min_versi...

[View in documentation](run_image_classification.py_docs.md)

### `set_transform`

Occurrences: 2

Context: ... the training transforms         dataset["train"].set_transform(train_transforms)      if training_args.do_eval: ...

[View in documentation](run_image_classification.py_docs.md)

### `set_verbosity`

Occurrences: 1

Context: ...etLevel(log_level)     transformers.utils.logging.set_verbosity(log_level)     transformers.utils.logging.enable_...

[View in documentation](run_image_classification.py_docs.md)

### `set_verbosity_info`

Occurrences: 1

Context: ... that default.         transformers.utils.logging.set_verbosity_info()      log_level = training_args.get_process_log_...

[View in documentation](run_image_classification.py_docs.md)

### `shortest_edge`

Occurrences: 2

Context: ...ge_processor.val_transforms     else:         if "shortest_edge" in image_processor.size:             size = imag...

[View in documentation](run_image_classification.py_docs.md)

### `should_log`

Occurrences: 1

Context: ...Handler(sys.stdout)],     )      if training_args.should_log:         # The default of training_args.log_level...

[View in documentation](run_image_classification.py_docs.md)

### `torch`

Occurrences: 4

Context: ...sformers.git", #     "accelerate>=0.12.0", #     "torch>=1.5.0", #     "torchvision>=0.6.0", #     "datas...

[View in documentation](run_image_classification.py_docs.md)

### `torchvision.transforms`

Occurrences: 1

Context: ...ts import load_dataset from PIL import Image from torchvision.transforms import (     CenterCrop,     Compose,     Lambda,...

[View in documentation](run_image_classification.py_docs.md)

### `train_dataset`

Occurrences: 1

Context: ... model=model,         args=training_args,         train_dataset=dataset["train"] if training_args.do_train else N...

[View in documentation](run_image_classification.py_docs.md)

### `train_dir`

Occurrences: 4

Context: ...et to use (via the datasets library)."}     )     train_dir: Optional[str] = field(default=None, metadata={"h...

[View in documentation](run_image_classification.py_docs.md)

### `train_result`

Occurrences: 3

Context: ...nt = training_args.resume_from_checkpoint         train_result = trainer.train(resume_from_checkpoint=checkpoint...

[View in documentation](run_image_classification.py_docs.md)

### `train_test_split`

Occurrences: 1

Context: ...val_split > 0.0:         split = dataset["train"].train_test_split(data_args.train_val_split)         dataset["train...

[View in documentation](run_image_classification.py_docs.md)

### `train_transforms`

Occurrences: 3

Context: ...sor):         _train_transforms = image_processor.train_transforms         _val_transforms = image_processor.val_tra...

[View in documentation](run_image_classification.py_docs.md)

### `train_val_split`

Occurrences: 6

Context: ... "A folder containing the validation data."})     train_val_split: Optional[float] = field(         default=0.15, m...

[View in documentation](run_image_classification.py_docs.md)

### `training_args`

Occurrences: 25

Context: ... # See all possible arguments in src/transformers/training_args.py     # or by passing the --help flag to this sc...

[View in documentation](run_image_classification.py_docs.md)

### `transformers`

Occurrences: 11

Context: ...sions and  # /// script # dependencies = [ #     "transformers @ git+https://github.com/huggingface/transformers...

[View in documentation](run_image_classification.py_docs.md)

### `transformers.utils`

Occurrences: 6

Context: ...iner,     TrainingArguments,     set_seed, ) from transformers.utils import check_min_version from transformers.utils....

[View in documentation](run_image_classification.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ... transformers.utils import check_min_version from transformers.utils.versions import require_version   """ Fine-tuning a 🤗 Tran...

[View in documentation](run_image_classification.py_docs.md)

### `trust_remote_code`

Occurrences: 9

Context: ...uggingface`)."             )         },     )     trust_remote_code: bool = field(         default=False,         met...

[View in documentation](run_image_classification.py_docs.md)

### `typing`

Occurrences: 1

Context: ...sys from dataclasses import dataclass, field from typing import Optional  import evaluate import numpy as ...

[View in documentation](run_image_classification.py_docs.md)

### `val_transforms`

Occurrences: 3

Context: ...nsforms         _val_transforms = image_processor.val_transforms     else:         if "shortest_edge" in image_pro...

[View in documentation](run_image_classification.py_docs.md)

### `validation_dir`

Occurrences: 4

Context: ...": "A folder containing the training data."})     validation_dir: Optional[str] = field(default=None, metadata={"h...

[View in documentation](run_image_classification.py_docs.md)

