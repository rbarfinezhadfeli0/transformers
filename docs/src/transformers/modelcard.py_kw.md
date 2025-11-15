# Keywords: modelcard.py

**File**: `src/transformers/modelcard.py`
**Keywords extracted**: 170

---

## Keyword Index

### `.utils`

Occurrences: 1

Context: ...s import OfflineModeIsEnabled from huggingface_hub.utils import HFValidationError  from . import __version...

[View in documentation](modelcard.py_docs.md)

### `AttributeError`

Occurrences: 1

Context: ...     setattr(self, key, value)             except AttributeError as err:                 logger.error(f"Can't set ...

[View in documentation](modelcard.py_docs.md)

### `Dataset`

Occurrences: 3

Context: ...):         return False      from datasets import Dataset, IterableDataset      return isinstance(dataset, ...

[View in documentation](modelcard.py_docs.md)

### `FutureWarning`

Occurrences: 1

Context: ...nd will be removed in version 5 of Transformers", FutureWarning         )         # Recommended attributes from h...

[View in documentation](modelcard.py_docs.md)

### `HFValidationError`

Occurrences: 2

Context: ...neModeIsEnabled from huggingface_hub.utils import HFValidationError  from . import __version__ from .models.auto.mode...

[View in documentation](modelcard.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2018 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](modelcard.py_docs.md)

### `IterableDataset`

Occurrences: 2

Context: ...  return False      from datasets import Dataset, IterableDataset      return isinstance(dataset, (Dataset, Iterabl...

[View in documentation](modelcard.py_docs.md)

### `ModelCard`

Occurrences: 12

Context: ... }  logger = logging.get_logger(__name__)   class ModelCard:     r"""     Structured Model Card class. Store ...

[View in documentation](modelcard.py_docs.md)

### `OfflineModeIsEnabled`

Occurrences: 2

Context: ...ort model_info from huggingface_hub.errors import OfflineModeIsEnabled from huggingface_hub.utils import HFValidationErr...

[View in documentation](modelcard.py_docs.md)

### `ParallelMode`

Occurrences: 4

Context: ...ATION_MAPPING_NAMES, ) from .training_args import ParallelMode from .utils import (     MODEL_CARD_NAME,     cac...

[View in documentation](modelcard.py_docs.md)

### `Path`

Occurrences: 3

Context: ... dataclasses import dataclass from pathlib import Path from typing import Any, Optional, Union  import h...

[View in documentation](modelcard.py_docs.md)

### `TrainingSummary`

Occurrences: 1

Context: ...lt.append(v)     return result   @dataclass class TrainingSummary:     model_name: str     language: Optional[Union...

[View in documentation](modelcard.py_docs.md)

### `__eq__`

Occurrences: 1

Context: ...ads(text)         return cls(**dict_obj)      def __eq__(self, other):         return self.__dict__ == oth...

[View in documentation](modelcard.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...can be loaded and saved to disk.     """      def __init__(self, **kwargs):         warnings.warn(          ...

[View in documentation](modelcard.py_docs.md)

### `__post_init__`

Occurrences: 1

Context: ...ne     source: Optional[str] = "trainer"      def __post_init__(self):         # Infer default license from the c...

[View in documentation](modelcard.py_docs.md)

### `__repr__`

Occurrences: 1

Context: ...  return self.__dict__ == other.__dict__      def __repr__(self):         return str(self.to_json_string()) ...

[View in documentation](modelcard.py_docs.md)

### `__version__`

Occurrences: 5

Context: ...hub.utils import HFValidationError  from . import __version__ from .models.auto.modeling_auto import (     MODE...

[View in documentation](modelcard.py_docs.md)

### `_get_mapping_values`

Occurrences: 2

Context: ...stance(dataset, (Dataset, IterableDataset))   def _get_mapping_values(mapping):     result = []     for v in mapping.va...

[View in documentation](modelcard.py_docs.md)

### `_insert_value`

Occurrences: 4

Context: ...    result["rouge"] = key     return result   def _insert_value(metadata, name, value):     if value is None:    ...

[View in documentation](modelcard.py_docs.md)

### `_insert_values_as_list`

Occurrences: 5

Context: ...  return [obj]     else:         return obj   def _insert_values_as_list(metadata, name, values):     if values is None:  ...

[View in documentation](modelcard.py_docs.md)

### `_listify`

Occurrences: 6

Context: ... "sacrebleu",     "spearmanr",     "wer", ]   def _listify(obj):     if obj is None:         return []     e...

[View in documentation](modelcard.py_docs.md)

### `_maybe_round`

Occurrences: 5

Context: ...            model_card += "\n".join([f"- {name}: {_maybe_round(value)}" for name, value in self.eval_results.ite...

[View in documentation](modelcard.py_docs.md)

### `_regular_table_line`

Occurrences: 3

Context: ...eturn f"{v:.{decimals}f}"     return str(v)   def _regular_table_line(values, col_widths):     values_with_space = [f"|...

[View in documentation](modelcard.py_docs.md)

### `_second_table_line`

Occurrences: 2

Context: ...  return "".join(values_with_space) + "|\n"   def _second_table_line(col_widths):     values = ["|:" + "-" * w + ":" f...

[View in documentation](modelcard.py_docs.md)

### `adam_epsilon`

Occurrences: 1

Context: ...2}) and"                 f" epsilon={trainer.args.adam_epsilon} and optimizer_args={optimizer_args}"            ...

[View in documentation](modelcard.py_docs.md)

### `all_possibilities`

Occurrences: 2

Context: ...     # One entry per dataset and per task         all_possibilities = [(task_tag, ds_tag) for task_tag in task_mappin...

[View in documentation](modelcard.py_docs.md)

### `base_model`

Occurrences: 1

Context: ...:             metadata = _insert_value(metadata, "base_model", self.finetuned_from)         metadata = _insert...

[View in documentation](modelcard.py_docs.md)

### `builder_name`

Occurrences: 1

Context: ...a is None):             default_tag = one_dataset.builder_name             # Those are not real datasets from th...

[View in documentation](modelcard.py_docs.md)

### `cache`

Occurrences: 4

Context: ...ained model card should be cached if the standard cache                 should not be used.              ...

[View in documentation](modelcard.py_docs.md)

### `cache_dir`

Occurrences: 5

Context: .../my_model_directory/modelcard.json`.              cache_dir: (*optional*) string:                 Path to a d...

[View in documentation](modelcard.py_docs.md)

### `cached_file`

Occurrences: 2

Context: ...ode from .utils import (     MODEL_CARD_NAME,     cached_file,     is_datasets_available,     is_offline_mode, ...

[View in documentation](modelcard.py_docs.md)

### `camel_cased_key`

Occurrences: 2

Context: ...ps_per_second", "epoch", "step"]:                 camel_cased_key = " ".join([part.capitalize() for part in key.spl...

[View in documentation](modelcard.py_docs.md)

### `caveats_and_recommendations`

Occurrences: 2

Context: ...gs.pop("ethical_considerations", {})         self.caveats_and_recommendations = kwargs.pop("caveats_and_recommendations", {})  ...

[View in documentation](modelcard.py_docs.md)

### `class`

Occurrences: 5

Context: ...itations under the License. """Configuration base class and utilities."""  import copy import json import...

[View in documentation](modelcard.py_docs.md)

### `col_widths`

Occurrences: 10

Context: ...  return str(v)   def _regular_table_line(values, col_widths):     values_with_space = [f"| {v}" + " " * (w - ...

[View in documentation](modelcard.py_docs.md)

### `config_name`

Occurrences: 2

Context: ...       dataset_metadata = [{"config": one_dataset.config_name, "split": str(one_dataset.split)}]               ...

[View in documentation](modelcard.py_docs.md)

### `copy`

Occurrences: 4

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](modelcard.py_docs.md)

### `create_metadata`

Occurrences: 2

Context: ...{result}")          return [model_index]      def create_metadata(self):         metric_mapping = infer_metric_tags...

[View in documentation](modelcard.py_docs.md)

### `create_model_index`

Occurrences: 2

Context: ...lineModeIsEnabled):                 pass      def create_model_index(self, metric_mapping):         model_index = {"na...

[View in documentation](modelcard.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...import os import warnings from dataclasses import dataclass from pathlib import Path from typing import Any, ...

[View in documentation](modelcard.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...t copy import json import os import warnings from dataclasses import dataclass from pathlib import Path from ty...

[View in documentation](modelcard.py_docs.md)

### `dataset`

Occurrences: 27

Context: ...] = value     return metadata   def is_hf_dataset(dataset):     if not is_datasets_available():         ret...

[View in documentation](modelcard.py_docs.md)

### `dataset_arg_mapping`

Occurrences: 3

Context: ... = dict(zip(dataset_tags, dataset_names))         dataset_arg_mapping = dict(zip(dataset_tags, dataset_args))         d...

[View in documentation](modelcard.py_docs.md)

### `dataset_args`

Occurrences: 14

Context: ..._tags: Optional[Union[str, list[str]]] = None     dataset_args: Optional[Union[str, list[str]]] = None     datas...

[View in documentation](modelcard.py_docs.md)

### `dataset_mapping`

Occurrences: 6

Context: ...* (len(dataset_tags) - len(dataset_args))         dataset_mapping = dict(zip(dataset_tags, dataset_names))         ...

[View in documentation](modelcard.py_docs.md)

### `dataset_metadata`

Occurrences: 10

Context: ..._args: Optional[Union[str, list[str]]] = None     dataset_metadata: Optional[dict[str, Any]] = None     eval_results...

[View in documentation](modelcard.py_docs.md)

### `dataset_metadata_mapping`

Occurrences: 2

Context: ...g = dict(zip(dataset_tags, dataset_args))         dataset_metadata_mapping = dict(zip(dataset_tags, dataset_metadata))      ...

[View in documentation](modelcard.py_docs.md)

### `dataset_names`

Occurrences: 2

Context: ...e}          # Dataset mapping tag -> name         dataset_names = _listify(self.dataset)         dataset_tags = _...

[View in documentation](modelcard.py_docs.md)

### `dataset_tags`

Occurrences: 17

Context: ...taset: Optional[Union[str, list[str]]] = None     dataset_tags: Optional[Union[str, list[str]]] = None     datas...

[View in documentation](modelcard.py_docs.md)

### `datasets`

Occurrences: 6

Context: ...asets_available():         return False      from datasets import Dataset, IterableDataset      return isins...

[View in documentation](modelcard.py_docs.md)

### `default_tag`

Occurrences: 3

Context: ...is None or dataset_metadata is None):             default_tag = one_dataset.builder_name             # Those ar...

[View in documentation](modelcard.py_docs.md)

### `dict_obj`

Occurrences: 2

Context: ... reader:             text = reader.read()         dict_obj = json.loads(text)         return cls(**dict_obj)...

[View in documentation](modelcard.py_docs.md)

### `distributed_type`

Occurrences: 1

Context: ...elMode.NOT_DISTRIBUTED]:         hyperparameters["distributed_type"] = (             "multi-GPU" if trainer.args.par...

[View in documentation](modelcard.py_docs.md)

### `ds_tag`

Occurrences: 9

Context: ... per task         all_possibilities = [(task_tag, ds_tag) for task_tag in task_mapping for ds_tag in datas...

[View in documentation](modelcard.py_docs.md)

### `ethical_considerations`

Occurrences: 2

Context: ...rgs.pop("quantitative_analyses", {})         self.ethical_considerations = kwargs.pop("ethical_considerations", {})       ...

[View in documentation](modelcard.py_docs.md)

### `eval_batch_size`

Occurrences: 3

Context: ...    "learning_rate",     "train_batch_size",     "eval_batch_size",     "seed", ]   def extract_hyperparameters_fro...

[View in documentation](modelcard.py_docs.md)

### `eval_dataset`

Occurrences: 2

Context: ...efault from dataset         one_dataset = trainer.eval_dataset if trainer.eval_dataset is not None else trainer....

[View in documentation](modelcard.py_docs.md)

### `eval_lines`

Occurrences: 6

Context: ...al_results: Optional[dict[str, float]] = None     eval_lines: Optional[list[str]] = None     hyperparameters: ...

[View in documentation](modelcard.py_docs.md)

### `eval_loss`

Occurrences: 4

Context: ...ry):         idx -= 1         while idx >= 0 and "eval_loss" not in log_history[idx]:             idx -= 1   ...

[View in documentation](modelcard.py_docs.md)

### `eval_results`

Occurrences: 14

Context: ...etadata   def infer_metric_tags_from_eval_results(eval_results):     if eval_results is None:         return {} ...

[View in documentation](modelcard.py_docs.md)

### `eval_runtime`

Occurrences: 1

Context: ...cs.pop("step", None)             _ = metrics.pop("eval_runtime", None)             _ = metrics.pop("eval_samples...

[View in documentation](modelcard.py_docs.md)

### `eval_samples_per_second`

Occurrences: 1

Context: ...eval_runtime", None)             _ = metrics.pop("eval_samples_per_second", None)             _ = metrics.pop("eval_steps_p...

[View in documentation](modelcard.py_docs.md)

### `eval_steps_per_second`

Occurrences: 1

Context: ...s_per_second", None)             _ = metrics.pop("eval_steps_per_second", None)             values = {"Training Loss": tr...

[View in documentation](modelcard.py_docs.md)

### `evaluation_data`

Occurrences: 2

Context: ....metrics = kwargs.pop("metrics", {})         self.evaluation_data = kwargs.pop("evaluation_data", {})         self....

[View in documentation](modelcard.py_docs.md)

### `extract_hyperparameters_from_trainer`

Occurrences: 2

Context: ...iner.state.log_history)         hyperparameters = extract_hyperparameters_from_trainer(trainer)          return cls(             languag...

[View in documentation](modelcard.py_docs.md)

### `file_type`

Occurrences: 1

Context: ...p("_from_pipeline", None)          user_agent = {"file_type": "model_card"}         if from_pipeline is not N...

[View in documentation](modelcard.py_docs.md)

### `finetuned_from`

Occurrences: 18

Context: ... tags: Optional[Union[str, list[str]]] = None     finetuned_from: Optional[str] = None     tasks: Optional[Union[s...

[View in documentation](modelcard.py_docs.md)

### `from`

Occurrences: 23

Context: ...import copy import json import os import warnings from dataclasses import dataclass from pathlib import ...

[View in documentation](modelcard.py_docs.md)

### `from_dict`

Occurrences: 1

Context: ...       return modelcard      @classmethod     def from_dict(cls, json_object):         """Constructs a `Model...

[View in documentation](modelcard.py_docs.md)

### `from_json_file`

Occurrences: 2

Context: ...# Load model card                 modelcard = cls.from_json_file(resolved_model_card_file)              except (OS...

[View in documentation](modelcard.py_docs.md)

### `from_pipeline`

Occurrences: 3

Context: ...kwargs.pop("return_unused_kwargs", False)         from_pipeline = kwargs.pop("_from_pipeline", None)          use...

[View in documentation](modelcard.py_docs.md)

### `from_pretrained`

Occurrences: 6

Context: ...ve using the predefined names, we can load using `from_pretrained`             output_model_card_file = os.path.joi...

[View in documentation](modelcard.py_docs.md)

### `from_trainer`

Occurrences: 1

Context: ...      return model_card      @classmethod     def from_trainer(         cls,         trainer,         language=N...

[View in documentation](modelcard.py_docs.md)

### `generated_from_trainer`

Occurrences: 6

Context: ...      model_name = finetuned_from          # Add `generated_from_trainer` to the tags         if tags is None:            ...

[View in documentation](modelcard.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...E_TEXT_TO_TEXT_MAPPING_NAMES, }  logger = logging.get_logger(__name__)   class ModelCard:     r"""     Structu...

[View in documentation](modelcard.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 4

Context: ...s"] = trainer.args.world_size     if trainer.args.gradient_accumulation_steps > 1:         hyperparameters["gradient_accumulati...

[View in documentation](modelcard.py_docs.md)

### `https`

Occurrences: 3

Context: ... Gebru for the proposal behind model cards. Link: https://huggingface.co/papers/1810.03993      Note: A m...

[View in documentation](modelcard.py_docs.md)

### `httpx`

Occurrences: 2

Context: ...h from typing import Any, Optional, Union  import httpx import yaml from huggingface_hub import model_inf...

[View in documentation](modelcard.py_docs.md)

### `huggingface.co`

Occurrences: 5

Context: ...or the proposal behind model cards. Link: https://huggingface.co/papers/1810.03993      Note: A model card can be ...

[View in documentation](modelcard.py_docs.md)

### `huggingface_hub`

Occurrences: 3

Context: ...y, Optional, Union  import httpx import yaml from huggingface_hub import model_info from huggingface_hub.errors imp...

[View in documentation](modelcard.py_docs.md)

### `huggingface_hub.errors`

Occurrences: 1

Context: ... yaml from huggingface_hub import model_info from huggingface_hub.errors import OfflineModeIsEnabled from huggingface_hub....

[View in documentation](modelcard.py_docs.md)

### `huggingface_hub.utils`

Occurrences: 1

Context: ...gface_hub.errors import OfflineModeIsEnabled from huggingface_hub.utils import HFValidationError  from . import __version...

[View in documentation](modelcard.py_docs.md)

### `infer_metric_tags_from_eval_results`

Occurrences: 2

Context: ...metadata[name] = values     return metadata   def infer_metric_tags_from_eval_results(eval_results):     if eval_results is None:      ...

[View in documentation](modelcard.py_docs.md)

### `intended_use`

Occurrences: 2

Context: ...ls = kwargs.pop("model_details", {})         self.intended_use = kwargs.pop("intended_use", {})         self.fac...

[View in documentation](modelcard.py_docs.md)

### `is_datasets_available`

Occurrences: 3

Context: ...mport (     MODEL_CARD_NAME,     cached_file,     is_datasets_available,     is_offline_mode,     is_tokenizers_available...

[View in documentation](modelcard.py_docs.md)

### `is_hf_dataset`

Occurrences: 2

Context: ... metadata[name] = value     return metadata   def is_hf_dataset(dataset):     if not is_datasets_available():    ...

[View in documentation](modelcard.py_docs.md)

### `is_local`

Occurrences: 3

Context: ..._agent["using_pipeline"] = from_pipeline          is_local = os.path.isdir(pretrained_model_name_or_path)   ...

[View in documentation](modelcard.py_docs.md)

### `is_offline_mode`

Occurrences: 2

Context: ...,     cached_file,     is_datasets_available,     is_offline_mode,     is_tokenizers_available,     is_torch_availa...

[View in documentation](modelcard.py_docs.md)

### `is_tokenizers_available`

Occurrences: 2

Context: ...  is_datasets_available,     is_offline_mode,     is_tokenizers_available,     is_torch_available,     logging, )   TASK_MA...

[View in documentation](modelcard.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...is_offline_mode,     is_tokenizers_available,     is_torch_available,     logging, )   TASK_MAPPING = {     "text-gene...

[View in documentation](modelcard.py_docs.md)

### `json`

Occurrences: 9

Context: ... base class and utilities."""  import copy import json import os import warnings from dataclasses import...

[View in documentation](modelcard.py_docs.md)

### `json_file`

Occurrences: 2

Context: ...ct)      @classmethod     def from_json_file(cls, json_file):         """Constructs a `ModelCard` from a json...

[View in documentation](modelcard.py_docs.md)

### `json_file_path`

Occurrences: 2

Context: ...ort_keys=True) + "\n"      def to_json_file(self, json_file_path):         """Save this instance to a json file.""...

[View in documentation](modelcard.py_docs.md)

### `json_object`

Occurrences: 2

Context: ...odelcard      @classmethod     def from_dict(cls, json_object):         """Constructs a `ModelCard` from a Pyth...

[View in documentation](modelcard.py_docs.md)

### `label_smoothing_factor`

Occurrences: 3

Context: ...on_training"] = "Native AMP"      if trainer.args.label_smoothing_factor != 0.0:         hyperparameters["label_smoothing_...

[View in documentation](modelcard.py_docs.md)

### `learning_rate`

Occurrences: 1

Context: ...)     return table   _TRAINING_ARGS_KEYS = [     "learning_rate",     "train_batch_size",     "eval_batch_size", ...

[View in documentation](modelcard.py_docs.md)

### `library_name`

Occurrences: 1

Context: ... = {}         metadata = _insert_value(metadata, "library_name", "transformers")         metadata = _insert_valu...

[View in documentation](modelcard.py_docs.md)

### `log_history`

Occurrences: 16

Context: ...s, eval_results = parse_log_history(trainer.state.log_history)         hyperparameters = extract_hyperparameter...

[View in documentation](modelcard.py_docs.md)

### `lr_scheduler_type`

Occurrences: 2

Context: ...rgs are:\n{optimizer_args}"      hyperparameters["lr_scheduler_type"] = trainer.args.lr_scheduler_type.value     if t...

[View in documentation](modelcard.py_docs.md)

### `lr_scheduler_warmup_steps`

Occurrences: 1

Context: ...rgs.warmup_steps != 0.0:         hyperparameters["lr_scheduler_warmup_steps"] = trainer.args.warmup_steps     if trainer.args...

[View in documentation](modelcard.py_docs.md)

### `make_markdown_table`

Occurrences: 2

Context: ...# Training results\n\n"             model_card += make_markdown_table(self.eval_lines)             model_card += "\n"  ...

[View in documentation](modelcard.py_docs.md)

### `matthews_correlation`

Occurrences: 1

Context: ...GS = [     "accuracy",     "bleu",     "f1",     "matthews_correlation",     "pearsonr",     "precision",     "recall", ...

[View in documentation](modelcard.py_docs.md)

### `max_steps`

Occurrences: 2

Context: ...] = trainer.args.warmup_steps     if trainer.args.max_steps != -1:         hyperparameters["training_steps"] ...

[View in documentation](modelcard.py_docs.md)

### `metric_mapping`

Occurrences: 6

Context: ...           pass      def create_model_index(self, metric_mapping):         model_index = {"name": self.model_name}...

[View in documentation](modelcard.py_docs.md)

### `metric_name`

Occurrences: 3

Context: ...t["metrics"] = []                 for metric_tag, metric_name in metric_mapping.items():                     re...

[View in documentation](modelcard.py_docs.md)

### `metric_tag`

Occurrences: 2

Context: ...       result["metrics"] = []                 for metric_tag, metric_name in metric_mapping.items():          ...

[View in documentation](modelcard.py_docs.md)

### `mixed_precision_training`

Occurrences: 1

Context: ...   if trainer.args.fp16:         hyperparameters["mixed_precision_training"] = "Native AMP"      if trainer.args.label_smoot...

[View in documentation](modelcard.py_docs.md)

### `model_card`

Occurrences: 32

Context: ...line", None)          user_agent = {"file_type": "model_card"}         if from_pipeline is not None:          ...

[View in documentation](modelcard.py_docs.md)

### `model_class_name`

Occurrences: 2

Context: ...t task tag:         if tasks is None:             model_class_name = trainer.model.__class__.__name__             fo...

[View in documentation](modelcard.py_docs.md)

### `model_details`

Occurrences: 2

Context: ...ce.co/papers/1810.03993 (see papers)         self.model_details = kwargs.pop("model_details", {})         self.in...

[View in documentation](modelcard.py_docs.md)

### `model_index`

Occurrences: 5

Context: ...create_model_index(self, metric_mapping):         model_index = {"name": self.model_name}          # Dataset ma...

[View in documentation](modelcard.py_docs.md)

### `model_info`

Occurrences: 2

Context: ...ort httpx import yaml from huggingface_hub import model_info from huggingface_hub.errors import OfflineModeIsE...

[View in documentation](modelcard.py_docs.md)

### `model_name`

Occurrences: 10

Context: ...rn result   @dataclass class TrainingSummary:     model_name: str     language: Optional[Union[str, list[str]]...

[View in documentation](modelcard.py_docs.md)

### `modeling_auto`

Occurrences: 1

Context: ...rror  from . import __version__ from .models.auto.modeling_auto import (     MODEL_FOR_AUDIO_CLASSIFICATION_MAPPI...

[View in documentation](modelcard.py_docs.md)

### `my_model_directory`

Occurrences: 2

Context: ...e_pretrained`]                   method, e.g.: `./my_model_directory/`.                 - a path or url to a saved mod...

[View in documentation](modelcard.py_docs.md)

### `num_devices`

Occurrences: 1

Context: ...ner.args.world_size > 1:         hyperparameters["num_devices"] = trainer.args.world_size     if trainer.args.g...

[View in documentation](modelcard.py_docs.md)

### `num_epochs`

Occurrences: 1

Context: ...args.max_steps     else:         hyperparameters["num_epochs"] = trainer.args.num_train_epochs      if trainer...

[View in documentation](modelcard.py_docs.md)

### `num_train_epochs`

Occurrences: 1

Context: ...     hyperparameters["num_epochs"] = trainer.args.num_train_epochs      if trainer.args.fp16:         hyperparameter...

[View in documentation](modelcard.py_docs.md)

### `one_dataset`

Occurrences: 6

Context: ...  ):         # Infer default from dataset         one_dataset = trainer.eval_dataset if trainer.eval_dataset is...

[View in documentation](modelcard.py_docs.md)

### `optim_args`

Occurrences: 2

Context: ....args.optim         optimizer_args = trainer.args.optim_args if trainer.args.optim_args else "No additional op...

[View in documentation](modelcard.py_docs.md)

### `optimizer_args`

Occurrences: 4

Context: ...      optimizer_name = trainer.args.optim         optimizer_args = trainer.args.optim_args if trainer.args.optim_a...

[View in documentation](modelcard.py_docs.md)

### `optimizer_name`

Occurrences: 4

Context: ...al_batch_size      if trainer.args.optim:         optimizer_name = trainer.args.optim         optimizer_args = tra...

[View in documentation](modelcard.py_docs.md)

### `output_attentions`

Occurrences: 1

Context: ....from_pretrained("google-bert/bert-base-uncased", output_attentions=True, foo=False)         ```"""         cache_dir...

[View in documentation](modelcard.py_docs.md)

### `output_dir`

Occurrences: 1

Context: ... None:             model_name = Path(trainer.args.output_dir).name         if len(model_name) == 0:           ...

[View in documentation](modelcard.py_docs.md)

### `output_model_card_file`

Occurrences: 4

Context: ..., we can load using `from_pretrained`             output_model_card_file = os.path.join(save_directory_or_file, MODEL_CARD...

[View in documentation](modelcard.py_docs.md)

### `parallel_mode`

Occurrences: 3

Context: ...or k in _TRAINING_ARGS_KEYS}      if trainer.args.parallel_mode not in [ParallelMode.NOT_PARALLEL, ParallelMode.N...

[View in documentation](modelcard.py_docs.md)

### `parse_log_history`

Occurrences: 2

Context: ..._trainer")          _, eval_lines, eval_results = parse_log_history(trainer.state.log_history)         hyperparameter...

[View in documentation](modelcard.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...t warnings from dataclasses import dataclass from pathlib import Path from typing import Any, Optional, Uni...

[View in documentation](modelcard.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 6

Context: ...")      @classmethod     def from_pretrained(cls, pretrained_model_name_or_path, **kwargs):         r"""         Instantiate a [`...

[View in documentation](modelcard.py_docs.md)

### `quantitative_analyses`

Occurrences: 2

Context: ...ta = kwargs.pop("training_data", {})         self.quantitative_analyses = kwargs.pop("quantitative_analyses", {})        ...

[View in documentation](modelcard.py_docs.md)

### `resolved_model_card_file`

Occurrences: 5

Context: ...sfile(pretrained_model_name_or_path):             resolved_model_card_file = pretrained_model_name_or_path             is_lo...

[View in documentation](modelcard.py_docs.md)

### `return_unused_kwargs`

Occurrences: 5

Context: ...ttributes is controlled by the                   *return_unused_kwargs* keyword parameter.              proxies: (*optio...

[View in documentation](modelcard.py_docs.md)

### `samples_per_second`

Occurrences: 1

Context: ...x("eval_")             if key not in ["runtime", "samples_per_second", "steps_per_second", "epoch", "step"]:          ...

[View in documentation](modelcard.py_docs.md)

### `save_directory_or_file`

Occurrences: 5

Context: ...         raise err      def save_pretrained(self, save_directory_or_file):         """Save a model card object to the dire...

[View in documentation](modelcard.py_docs.md)

### `save_pretrained`

Occurrences: 3

Context: ...} for {self}")                 raise err      def save_pretrained(self, save_directory_or_file):         """Save a ...

[View in documentation](modelcard.py_docs.md)

### `saved_model`

Occurrences: 3

Context: ...del card was saved using *save_pretrained('./test/saved_model/')*         modelcard = ModelCard.from_pretrained...

[View in documentation](modelcard.py_docs.md)

### `scratch`

Occurrences: 1

Context: ...       model_card += "This model was trained from scratch on "         else:             model_card += (   ...

[View in documentation](modelcard.py_docs.md)

### `sort_keys`

Occurrences: 2

Context: ...      return json.dumps(self.to_dict(), indent=2, sort_keys=True) + "\n"      def to_json_file(self, json_fil...

[View in documentation](modelcard.py_docs.md)

### `steps_per_second`

Occurrences: 1

Context: ... if key not in ["runtime", "samples_per_second", "steps_per_second", "epoch", "step"]:                 camel_cased_k...

[View in documentation](modelcard.py_docs.md)

### `task_mapping`

Occurrences: 6

Context: ...ict(zip(dataset_tags, dataset_metadata))          task_mapping = {             task: TASK_TAG_TO_NAME_MAPPING[ta...

[View in documentation](modelcard.py_docs.md)

### `task_tag`

Occurrences: 6

Context: ...ataset and per task         all_possibilities = [(task_tag, ds_tag) for task_tag in task_mapping for ds_tag ...

[View in documentation](modelcard.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...       return str(self.to_json_string())      def to_dict(self):         """Serializes this instance to a P...

[View in documentation](modelcard.py_docs.md)

### `to_json_file`

Occurrences: 2

Context: ..._card_file = save_directory_or_file          self.to_json_file(output_model_card_file)         logger.info(f"Mod...

[View in documentation](modelcard.py_docs.md)

### `to_json_string`

Occurrences: 3

Context: ...      def __repr__(self):         return str(self.to_json_string())      def to_dict(self):         """Serializes ...

[View in documentation](modelcard.py_docs.md)

### `to_model_card`

Occurrences: 1

Context: ...metric_mapping)          return metadata      def to_model_card(self):         model_card = ""          metadata ...

[View in documentation](modelcard.py_docs.md)

### `to_remove`

Occurrences: 3

Context: ...# Update model card with kwargs if needed         to_remove = []         for key, value in kwargs.items():   ...

[View in documentation](modelcard.py_docs.md)

### `tokenizers`

Occurrences: 2

Context: ... if is_tokenizers_available():             import tokenizers              model_card += f"- Tokenizers {tokeni...

[View in documentation](modelcard.py_docs.md)

### `torch`

Occurrences: 2

Context: ...ner" and is_torch_available():             import torch              model_card += f"- Pytorch {torch.__v...

[View in documentation](modelcard.py_docs.md)

### `total_eval_batch_size`

Occurrences: 4

Context: ...l_train_batch_size"] = total_train_batch_size     total_eval_batch_size = trainer.args.eval_batch_size * trainer.args.wor...

[View in documentation](modelcard.py_docs.md)

### `total_flos`

Occurrences: 1

Context: ...og_history[i].copy()             _ = metrics.pop("total_flos", None)             epoch = metrics.pop("epoch", ...

[View in documentation](modelcard.py_docs.md)

### `total_train_batch_size`

Occurrences: 4

Context: ...] = trainer.args.gradient_accumulation_steps      total_train_batch_size = (         trainer.args.train_batch_size * train...

[View in documentation](modelcard.py_docs.md)

### `train_batch_size`

Occurrences: 3

Context: ..._TRAINING_ARGS_KEYS = [     "learning_rate",     "train_batch_size",     "eval_batch_size",     "seed", ]   def extr...

[View in documentation](modelcard.py_docs.md)

### `train_dataset`

Occurrences: 1

Context: ... if trainer.eval_dataset is not None else trainer.train_dataset         if is_hf_dataset(one_dataset) and (datase...

[View in documentation](modelcard.py_docs.md)

### `train_log`

Occurrences: 3

Context: ... now one we can assume we have training logs:     train_log = log_history[idx]     lines = []     training_lo...

[View in documentation](modelcard.py_docs.md)

### `train_runtime`

Occurrences: 1

Context: ...    idx = 0     while idx < len(log_history) and "train_runtime" not in log_history[idx]:         idx += 1      #...

[View in documentation](modelcard.py_docs.md)

### `training_args`

Occurrences: 1

Context: ..._SHOT_IMAGE_CLASSIFICATION_MAPPING_NAMES, ) from .training_args import ParallelMode from .utils import (     MODE...

[View in documentation](modelcard.py_docs.md)

### `training_data`

Occurrences: 2

Context: ... = kwargs.pop("evaluation_data", {})         self.training_data = kwargs.pop("training_data", {})         self.qu...

[View in documentation](modelcard.py_docs.md)

### `training_loss`

Occurrences: 3

Context: ...  train_log = log_history[idx]     lines = []     training_loss = "No log"     for i in range(idx):         if "l...

[View in documentation](modelcard.py_docs.md)

### `training_steps`

Occurrences: 1

Context: ...er.args.max_steps != -1:         hyperparameters["training_steps"] = trainer.args.max_steps     else:         hype...

[View in documentation](modelcard.py_docs.md)

### `typing`

Occurrences: 1

Context: ...es import dataclass from pathlib import Path from typing import Any, Optional, Union  import httpx import ...

[View in documentation](modelcard.py_docs.md)

### `unused_kwargs`

Occurrences: 2

Context: ...then this functions returns a tuple *(model card, unused_kwargs)* where *unused_kwargs* is a                   di...

[View in documentation](modelcard.py_docs.md)

### `user_agent`

Occurrences: 4

Context: ...ine = kwargs.pop("_from_pipeline", None)          user_agent = {"file_type": "model_card"}         if from_pip...

[View in documentation](modelcard.py_docs.md)

### `using_pipeline`

Occurrences: 1

Context: ...rom_pipeline is not None:             user_agent["using_pipeline"] = from_pipeline          is_local = os.path.isd...

[View in documentation](modelcard.py_docs.md)

### `values_with_space`

Occurrences: 2

Context: ... def _regular_table_line(values, col_widths):     values_with_space = [f"| {v}" + " " * (w - len(v) + 1) for v, w in ...

[View in documentation](modelcard.py_docs.md)

### `warmup_steps`

Occurrences: 2

Context: ....args.lr_scheduler_type.value     if trainer.args.warmup_steps != 0.0:         hyperparameters["lr_scheduler_war...

[View in documentation](modelcard.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...ies."""  import copy import json import os import warnings from dataclasses import dataclass from pathlib im...

[View in documentation](modelcard.py_docs.md)

### `world_size`

Occurrences: 4

Context: ...parallel_mode.value         )     if trainer.args.world_size > 1:         hyperparameters["num_devices"] = tra...

[View in documentation](modelcard.py_docs.md)

### `yaml`

Occurrences: 2

Context: ... import Any, Optional, Union  import httpx import yaml from huggingface_hub import model_info from huggi...

[View in documentation](modelcard.py_docs.md)

