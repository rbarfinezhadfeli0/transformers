# Keywords: trainer_utils.py

**File**: `src/transformers/trainer_utils.py`
**Keywords extracted**: 234

---

## Keyword Index

### `.utils`

Occurrences: 1

Context: ..._batch_size, "accelerate")         from accelerate.utils import find_executable_batch_size as accelerate_f...

[View in documentation](trainer_utils.py_docs.md)

### `AttributeError`

Occurrences: 2

Context: ...of unsized object         return False     except AttributeError:         # Ray DataSets raises an AttributeError:...

[View in documentation](trainer_utils.py_docs.md)

### `BestRun`

Occurrences: 1

Context: ..."     ALL_CHECKPOINTS = "all_checkpoints"   class BestRun(NamedTuple):     """     The best run found by a ...

[View in documentation](trainer_utils.py_docs.md)

### `Callable`

Occurrences: 3

Context: ...threading import time from collections.abc import Callable from functools import partial from typing import ...

[View in documentation](trainer_utils.py_docs.md)

### `DataSets`

Occurrences: 1

Context: ...rn False     except AttributeError:         # Ray DataSets raises an AttributeError: https://github.com/ray-...

[View in documentation](trainer_utils.py_docs.md)

### `EvalLoopOutput`

Occurrences: 1

Context: ...range")         return self.elements[idx]   class EvalLoopOutput(NamedTuple):     predictions: Union[np.ndarray, t...

[View in documentation](trainer_utils.py_docs.md)

### `EvalPrediction`

Occurrences: 1

Context: ...m_(-mag_norm, mag_norm)     return output   class EvalPrediction:     """     Evaluation output (always contains l...

[View in documentation](trainer_utils.py_docs.md)

### `ExperimentAnalysis`

Occurrences: 1

Context: ...       A summary of tuning experiments. `ray.tune.ExperimentAnalysis` object for Ray backend.     """      run_id: str...

[View in documentation](trainer_utils.py_docs.md)

### `ExplicitEnum`

Occurrences: 7

Context: ...E_WEIGHTS_INDEX_NAME,     WEIGHTS_INDEX_NAME,     ExplicitEnum,     check_torch_load_is_safe,     is_psutil_avai...

[View in documentation](trainer_utils.py_docs.md)

### `FSDPOption`

Occurrences: 1

Context: ...function, batch_size=starting_batch_size)   class FSDPOption(ExplicitEnum):     FULL_SHARD = "full_shard"     ...

[View in documentation](trainer_utils.py_docs.md)

### `HPSearchBackend`

Occurrences: 1

Context: ...s": [4, 8, 16, 32, 64]},         },     }   class HPSearchBackend(ExplicitEnum):     OPTUNA = "optuna"     RAY = "r...

[View in documentation](trainer_utils.py_docs.md)

### `HubStrategy`

Occurrences: 1

Context: ...ps"     EPOCH = "epoch"     BEST = "best"   class HubStrategy(ExplicitEnum):     END = "end"     EVERY_SAVE = "...

[View in documentation](trainer_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020-present the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](trainer_utils.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...e      if not is_wandb_available():         raise ImportError("This function needs wandb installed: `pip instal...

[View in documentation](trainer_utils.py_docs.md)

### `IndexError`

Occurrences: 1

Context: ...0 or idx >= len(self.elements):             raise IndexError("tuple index out of range")         return self.e...

[View in documentation](trainer_utils.py_docs.md)

### `IntervalStrategy`

Occurrences: 1

Context: ...t(_re_checkpoint.search(x).groups()[0])))   class IntervalStrategy(ExplicitEnum):     NO = "no"     STEPS = "steps" ...

[View in documentation](trainer_utils.py_docs.md)

### `NamedTuple`

Occurrences: 6

Context: ... functools import partial from typing import Any, NamedTuple, Optional, Union  import numpy as np  from .utils...

[View in documentation](trainer_utils.py_docs.md)

### `PathLike`

Occurrences: 1

Context: ...load the checkpoint.         folder (`str` or `os.PathLike`): A path to a folder containing the sharded chec...

[View in documentation](trainer_utils.py_docs.md)

### `PredictionOutput`

Occurrences: 1

Context: ...r, float]]     num_samples: Optional[int]   class PredictionOutput(NamedTuple):     predictions: Union[np.ndarray, t...

[View in documentation](trainer_utils.py_docs.md)

### `PyTorch`

Occurrences: 5

Context: ...missions and # limitations under the License. """ PyTorch-independent utilities for the Trainer class. """ ...

[View in documentation](trainer_utils.py_docs.md)

### `RemoveColumnsCollator`

Occurrences: 1

Context: ...D = "offload"     AUTO_WRAP = "auto_wrap"   class RemoveColumnsCollator:     """Wrap the data collator to remove unused c...

[View in documentation](trainer_utils.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...ing key(s): {str_unexpected_keys}."         raise RuntimeError(error_message)      if load_safe:         loader ...

[View in documentation](trainer_utils.py_docs.md)

### `SaveStrategy`

Occurrences: 1

Context: ..."     STEPS = "steps"     EPOCH = "epoch"   class SaveStrategy(ExplicitEnum):     NO = "no"     STEPS = "steps" ...

[View in documentation](trainer_utils.py_docs.md)

### `SchedulerType`

Occurrences: 1

Context: ...d(tokens_per_second, 3)     return result   class SchedulerType(ExplicitEnum):     """     Scheduler names for th...

[View in documentation](trainer_utils.py_docs.md)

### `TrainOutput`

Occurrences: 1

Context: ...]     metrics: Optional[dict[str, float]]   class TrainOutput(NamedTuple):     global_step: int     training_lo...

[View in documentation](trainer_utils.py_docs.md)

### `TrainerMemoryTracker`

Occurrences: 2

Context: ...RMUP_STABLE_DECAY = "warmup_stable_decay"   class TrainerMemoryTracker:     """     A helper class that tracks cpu and g...

[View in documentation](trainer_utils.py_docs.md)

### `TrainingArguments`

Occurrences: 1

Context: ... names for the parameter `lr_scheduler_type` in [`TrainingArguments`].     By default, it uses "linear". Internally, ...

[View in documentation](trainer_utils.py_docs.md)

### `TypeError`

Occurrences: 2

Context: ...       return len(dataset) is not None     except TypeError:         # TypeError: len() of unsized object    ...

[View in documentation](trainer_utils.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...lf.stages[caller]         else:             raise ValueError(                 f"was called from {caller}, but ...

[View in documentation](trainer_utils.py_docs.md)

### `__call__`

Occurrences: 1

Context: ....items() if k in self.signature_columns}      def __call__(self, features: list[dict]):         features = [...

[View in documentation](trainer_utils.py_docs.md)

### `__getitem__`

Occurrences: 1

Context: ...elf):         return iter(self.elements)      def __getitem__(self, idx):         if idx < 0 or idx >= len(self...

[View in documentation](trainer_utils.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...lues computed during evaluation.     """      def __init__(         self,         predictions: Union[np.ndar...

[View in documentation](trainer_utils.py_docs.md)

### `__iter__`

Occurrences: 1

Context: ...         self.elements += (self.losses,)      def __iter__(self):         return iter(self.elements)      de...

[View in documentation](trainer_utils.py_docs.md)

### `_remove_columns`

Occurrences: 2

Context: ...name         self.message_logged = False      def _remove_columns(self, feature: dict) -> dict:         if not isin...

[View in documentation](trainer_utils.py_docs.md)

### `accelerate.utils`

Occurrences: 1

Context: ...executable_batch_size, "accelerate")         from accelerate.utils import find_executable_batch_size as accelerate_f...

[View in documentation](trainer_utils.py_docs.md)

### `accelerate_find_executable_batch_size`

Occurrences: 2

Context: ...lerate.utils import find_executable_batch_size as accelerate_find_executable_batch_size          return accelerate_find_executable_batch_...

[View in documentation](trainer_utils.py_docs.md)

### `after_init_mem_cpu_delta`

Occurrences: 1

Context: ....cpu[stage]["begin"]:             #     metrics[f"after_init_mem_cpu_delta"] = self.cpu[stage]["begin"] - self.cpu["init"]["...

[View in documentation](trainer_utils.py_docs.md)

### `after_init_mem_gpu_delta`

Occurrences: 1

Context: ....gpu[stage]["begin"]:             #     metrics[f"after_init_mem_gpu_delta"] = self.gpu[stage]["begin"] - self.gpu["init"]["...

[View in documentation](trainer_utils.py_docs.md)

### `all_checkpoints`

Occurrences: 1

Context: ... CHECKPOINT = "checkpoint"     ALL_CHECKPOINTS = "all_checkpoints"   class BestRun(NamedTuple):     """     The bes...

[View in documentation](trainer_utils.py_docs.md)

### `alloc_delta`

Occurrences: 1

Context: ...ps.empty_cache()          # concepts:         # - alloc_delta:  the difference of allocated memory between the ...

[View in documentation](trainer_utils.py_docs.md)

### `auto_find_batch_size`

Occurrences: 5

Context: ...Callable] = None, starting_batch_size: int = 128, auto_find_batch_size: bool = False ):     """     Args:     A basic de...

[View in documentation](trainer_utils.py_docs.md)

### `auto_wrap`

Occurrences: 1

Context: ...d_zero2"     OFFLOAD = "offload"     AUTO_WRAP = "auto_wrap"   class RemoveColumnsCollator:     """Wrap the d...

[View in documentation](trainer_utils.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ... passed to `function`. `function` must take in a `batch_size` parameter as     its first argument.         fun...

[View in documentation](trainer_utils.py_docs.md)

### `before_init_mem_cpu`

Occurrences: 1

Context: ...     if stages[0] == "init":             metrics["before_init_mem_cpu"] = self.cpu["init"]["begin"]             if self...

[View in documentation](trainer_utils.py_docs.md)

### `before_init_mem_gpu`

Occurrences: 1

Context: ... self.torch is not None:                 metrics["before_init_mem_gpu"] = self.gpu["init"]["begin"]             # if we...

[View in documentation](trainer_utils.py_docs.md)

### `check_target_module_exists`

Occurrences: 1

Context: ...        return self.data_collator(features)   def check_target_module_exists(optim_target_modules, key: str, return_is_regex: ...

[View in documentation](trainer_utils.py_docs.md)

### `check_torch_load_is_safe`

Occurrences: 2

Context: ...ME,     WEIGHTS_INDEX_NAME,     ExplicitEnum,     check_torch_load_is_safe,     is_psutil_available,     is_torch_available,...

[View in documentation](trainer_utils.py_docs.md)

### `co_name`

Occurrences: 1

Context: ...ler = inspect.currentframe().f_back.f_back.f_code.co_name         if caller in self.stages:             ret...

[View in documentation](trainer_utils.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...andom import re import threading import time from collections.abc import Callable from functools import partial fro...

[View in documentation](trainer_utils.py_docs.md)

### `config`

Occurrences: 2

Context: ...tch object if key matches any target modules from config, False or         None if no match found         ...

[View in documentation](trainer_utils.py_docs.md)

### `constant_with_warmup`

Occurrences: 2

Context: ..."constant" =  [`get_constant_schedule`]        - "constant_with_warmup" = [`get_constant_schedule_with_warmup`]        -...

[View in documentation](trainer_utils.py_docs.md)

### `copy`

Occurrences: 3

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](trainer_utils.py_docs.md)

### `cosine_warmup_with_min_lr`

Occurrences: 2

Context: ...sine_with_min_lr_schedule_with_warmup`]        - "cosine_warmup_with_min_lr" = [`get_cosine_with_min_lr_schedule_with_warmup_...

[View in documentation](trainer_utils.py_docs.md)

### `cosine_with_min_lr`

Occurrences: 2

Context: ...u" = [`get_reduce_on_plateau_schedule`]        - "cosine_with_min_lr" = [`get_cosine_with_min_lr_schedule_with_warmup`...

[View in documentation](trainer_utils.py_docs.md)

### `cosine_with_restarts`

Occurrences: 2

Context: ..." = [`get_cosine_schedule_with_warmup`]        - "cosine_with_restarts" = [`get_cosine_with_hard_restarts_schedule_with_...

[View in documentation](trainer_utils.py_docs.md)

### `cpu_mem_used`

Occurrences: 4

Context: ...e of {self.stages.keys()}"             )      def cpu_mem_used(self):         """get resident set size memory fo...

[View in documentation](trainer_utils.py_docs.md)

### `cpu_mem_used_at_start`

Occurrences: 3

Context: ...nt_allocated_memory()          # cpu         self.cpu_mem_used_at_start = self.cpu_mem_used()          self.peak_monitori...

[View in documentation](trainer_utils.py_docs.md)

### `cpu_mem_used_now`

Occurrences: 4

Context: ...d"] = "Not available"          # cpu         self.cpu_mem_used_now = self.cpu_mem_used()         self.cpu[self.cur_s...

[View in documentation](trainer_utils.py_docs.md)

### `cpu_mem_used_peak`

Occurrences: 4

Context: ...ss      def peak_monitor_func(self):         self.cpu_mem_used_peak = -1          while True:             self.cpu_me...

[View in documentation](trainer_utils.py_docs.md)

### `cur_stage`

Occurrences: 13

Context: ...    self.process = psutil.Process()          self.cur_stage = None         self.cpu = {}         self.init_re...

[View in documentation](trainer_utils.py_docs.md)

### `current_allocated_memory`

Occurrences: 2

Context: ...      self.gpu_mem_used_at_start = self.torch.mps.current_allocated_memory()          # cpu         self.cpu_mem_used_at_sta...

[View in documentation](trainer_utils.py_docs.md)

### `data_collator`

Occurrences: 4

Context: ...ator."""      def __init__(         self,         data_collator,         signature_columns,         logger=None, ...

[View in documentation](trainer_utils.py_docs.md)

### `default_compute_objective`

Occurrences: 1

Context: ... Any]     run_summary: Optional[Any] = None   def default_compute_objective(metrics: dict[str, float]) -> float:     """     ...

[View in documentation](trainer_utils.py_docs.md)

### `default_hp_space_optuna`

Occurrences: 1

Context: ...en(metrics) == 0 else sum(metrics.values())   def default_hp_space_optuna(trial) -> dict[str, float]:     from .integration...

[View in documentation](trainer_utils.py_docs.md)

### `default_hp_space_ray`

Occurrences: 1

Context: ...ain_batch_size", [4, 8, 16, 32, 64]),     }   def default_hp_space_ray(trial) -> dict[str, Any]:     from .integrations ...

[View in documentation](trainer_utils.py_docs.md)

### `default_hp_space_wandb`

Occurrences: 1

Context: ...ze": tune.choice([4, 8, 16, 32, 64]),     }   def default_hp_space_wandb(trial) -> dict[str, Any]:     from .integrations ...

[View in documentation](trainer_utils.py_docs.md)

### `denumpify_detensorize`

Occurrences: 3

Context: .../data/dataset.py#L5616         return False   def denumpify_detensorize(metrics):     """     Recursively calls `.item()`...

[View in documentation](trainer_utils.py_docs.md)

### `derive_stage`

Occurrences: 3

Context: ... = {}         self.init_reported = False      def derive_stage(self):         """derives the stage/caller name a...

[View in documentation](trainer_utils.py_docs.md)

### `dset_description`

Occurrences: 2

Context: ...     if len(ignored_columns) > 0:                 dset_description = "" if self.description is None else f"in the {s...

[View in documentation](trainer_utils.py_docs.md)

### `dynamic_weight_conversion`

Occurrences: 1

Context: ...TODO: Here, update the weigth map with the config.dynamic_weight_conversion     loaded_keys = index["weight_map"].keys()     ...

[View in documentation](trainer_utils.py_docs.md)

### `embed_tokens`

Occurrences: 2

Context: ... follows:     ```python     model = ...     model.embed_tokens.neftune_noise_alpha = 0.1     model.embed_tokens....

[View in documentation](trainer_utils.py_docs.md)

### `empty_cache`

Occurrences: 14

Context: ...ak_memory_stats()                 self.torch.cuda.empty_cache()             elif is_torch_mlu_available():     ...

[View in documentation](trainer_utils.py_docs.md)

### `enable_full_determinism`

Occurrences: 1

Context: ... rank + init_seed     set_seed(worker_seed)   def enable_full_determinism(seed: int, warn_only: bool = False):     """     ...

[View in documentation](trainer_utils.py_docs.md)

### `error_message`

Occurrences: 4

Context: ...g_keys) > 0 or len(unexpected_keys) > 0):         error_message = f"Error(s) in loading state_dict for {model.__c...

[View in documentation](trainer_utils.py_docs.md)

### `eval_loss`

Occurrences: 1

Context: ... = copy.deepcopy(metrics)     loss = metrics.pop("eval_loss", None)     _ = metrics.pop("epoch", None)     # ...

[View in documentation](trainer_utils.py_docs.md)

### `every_save`

Occurrences: 1

Context: ...(ExplicitEnum):     END = "end"     EVERY_SAVE = "every_save"     CHECKPOINT = "checkpoint"     ALL_CHECKPOINT...

[View in documentation](trainer_utils.py_docs.md)

### `exceptions`

Occurrences: 1

Context: ... will try to execute `function`. If it fails from exceptions related to out-of-memory or     CUDNN, the batch ...

[View in documentation](trainer_utils.py_docs.md)

### `f_back`

Occurrences: 2

Context: ...ically"""         caller = inspect.currentframe().f_back.f_back.f_code.co_name         if caller in self.s...

[View in documentation](trainer_utils.py_docs.md)

### `f_code`

Occurrences: 1

Context: ...    caller = inspect.currentframe().f_back.f_back.f_code.co_name         if caller in self.stages:        ...

[View in documentation](trainer_utils.py_docs.md)

### `find_executable_batch_size`

Occurrences: 4

Context: ...urn len(inspect.signature(func).parameters)   def find_executable_batch_size(     function: Optional[Callable] = None, startin...

[View in documentation](trainer_utils.py_docs.md)

### `full_shard`

Occurrences: 1

Context: ...class FSDPOption(ExplicitEnum):     FULL_SHARD = "full_shard"     SHARD_GRAD_OP = "shard_grad_op"     NO_SHARD...

[View in documentation](trainer_utils.py_docs.md)

### `functools`

Occurrences: 5

Context: ...es for the Trainer class. """  import copy import functools import gc import inspect import json import os im...

[View in documentation](trainer_utils.py_docs.md)

### `get_constant_schedule`

Occurrences: 1

Context: ...y_schedule_with_warmup`]        - "constant" =  [`get_constant_schedule`]        - "constant_with_warmup" = [`get_constan...

[View in documentation](trainer_utils.py_docs.md)

### `get_constant_schedule_with_warmup`

Occurrences: 1

Context: ...nt_schedule`]        - "constant_with_warmup" = [`get_constant_schedule_with_warmup`]        - "inverse_sqrt" = [`get_inverse_sqrt_sc...

[View in documentation](trainer_utils.py_docs.md)

### `get_cosine_schedule_with_warmup`

Occurrences: 1

Context: ...near_schedule_with_warmup`]        - "cosine" = [`get_cosine_schedule_with_warmup`]        - "cosine_with_restarts" = [`get_cosine_...

[View in documentation](trainer_utils.py_docs.md)

### `get_cosine_with_hard_restarts_schedule_with_warmup`

Occurrences: 1

Context: ...with_warmup`]        - "cosine_with_restarts" = [`get_cosine_with_hard_restarts_schedule_with_warmup`]        - "polynomial" = [`get_polynomial_decay_...

[View in documentation](trainer_utils.py_docs.md)

### `get_cosine_with_min_lr_schedule_with_warmup`

Occurrences: 1

Context: ...teau_schedule`]        - "cosine_with_min_lr" = [`get_cosine_with_min_lr_schedule_with_warmup`]        - "cosine_warmup_with_min_lr" = [`get_co...

[View in documentation](trainer_utils.py_docs.md)

### `get_cosine_with_min_lr_schedule_with_warmup_lr_rate`

Occurrences: 1

Context: ...warmup`]        - "cosine_warmup_with_min_lr" = [`get_cosine_with_min_lr_schedule_with_warmup_lr_rate`]        - "warmup_stable_decay" = [`get_wsd_sche...

[View in documentation](trainer_utils.py_docs.md)

### `get_inverse_sqrt_schedule`

Occurrences: 1

Context: ...chedule_with_warmup`]        - "inverse_sqrt" = [`get_inverse_sqrt_schedule`]        - "reduce_lr_on_plateau" = [`get_reduce_...

[View in documentation](trainer_utils.py_docs.md)

### `get_last_checkpoint`

Occurrences: 1

Context: ...r"^" + PREFIX_CHECKPOINT_DIR + r"\-(\d+)$")   def get_last_checkpoint(folder):     content = os.listdir(folder)     che...

[View in documentation](trainer_utils.py_docs.md)

### `get_linear_schedule_with_warmup`

Occurrences: 2

Context: ...lt, it uses "linear". Internally, this retrieves `get_linear_schedule_with_warmup` scheduler from [`Trainer`].     Scheduler types:...

[View in documentation](trainer_utils.py_docs.md)

### `get_polynomial_decay_schedule_with_warmup`

Occurrences: 1

Context: ..._schedule_with_warmup`]        - "polynomial" = [`get_polynomial_decay_schedule_with_warmup`]        - "constant" =  [`get_constant_schedule`...

[View in documentation](trainer_utils.py_docs.md)

### `get_reduce_on_plateau_schedule`

Occurrences: 1

Context: ...rt_schedule`]        - "reduce_lr_on_plateau" = [`get_reduce_on_plateau_schedule`]        - "cosine_with_min_lr" = [`get_cosine_wi...

[View in documentation](trainer_utils.py_docs.md)

### `get_world_size`

Occurrences: 1

Context: ...   import torch          return torch.distributed.get_world_size()     return 1   def speed_metrics(split, start_t...

[View in documentation](trainer_utils.py_docs.md)

### `get_wsd_schedule`

Occurrences: 1

Context: ...rmup_lr_rate`]        - "warmup_stable_decay" = [`get_wsd_schedule`]     """      LINEAR = "linear"     COSINE = "co...

[View in documentation](trainer_utils.py_docs.md)

### `global_ordinal`

Occurrences: 2

Context: ...urrent process is the local process, based on `xr.global_ordinal()` (for TPUs) first, then on     `local_rank`.   ...

[View in documentation](trainer_utils.py_docs.md)

### `global_step`

Occurrences: 1

Context: ...str, float]]   class TrainOutput(NamedTuple):     global_step: int     training_loss: float     metrics: dict[s...

[View in documentation](trainer_utils.py_docs.md)

### `gpu_mem_used_at_start`

Occurrences: 9

Context: ...f torch.cuda.is_available():                 self.gpu_mem_used_at_start = self.torch.cuda.memory_allocated()             ...

[View in documentation](trainer_utils.py_docs.md)

### `gpu_mem_used_now`

Occurrences: 10

Context: ...f torch.cuda.is_available():                 self.gpu_mem_used_now = self.torch.cuda.memory_allocated()             ...

[View in documentation](trainer_utils.py_docs.md)

### `gpu_mem_used_peak`

Occurrences: 9

Context: ...orch.cuda.memory_allocated()                 self.gpu_mem_used_peak = self.torch.cuda.max_memory_allocated()         ...

[View in documentation](trainer_utils.py_docs.md)

### `has_length`

Occurrences: 1

Context: ...        self.update_metrics(stage, metrics)   def has_length(dataset):     """     Checks if the dataset imple...

[View in documentation](trainer_utils.py_docs.md)

### `here`

Occurrences: 4

Context: ...epending on the CUDA version, so we set them both here         os.environ["CUDA_LAUNCH_BLOCKING"] = "1" ...

[View in documentation](trainer_utils.py_docs.md)

### `hybrid_shard`

Occurrences: 1

Context: ...op"     NO_SHARD = "no_shard"     HYBRID_SHARD = "hybrid_shard"     HYBRID_SHARD_ZERO2 = "hybrid_shard_zero2"   ...

[View in documentation](trainer_utils.py_docs.md)

### `hyperparameter_search`

Occurrences: 1

Context: ... found by a hyperparameter search (see [`~Trainer.hyperparameter_search`]).      Parameters:         run_id (`str`):     ...

[View in documentation](trainer_utils.py_docs.md)

### `ignored_columns`

Occurrences: 4

Context: ... and self.logger and self.model_name:             ignored_columns = list(set(feature.keys()) - set(self.signature_c...

[View in documentation](trainer_utils.py_docs.md)

### `index_file`

Occurrences: 3

Context: ... unexpected keys     """     # Load the index     index_file = os.path.join(folder, WEIGHTS_INDEX_NAME)     sa...

[View in documentation](trainer_utils.py_docs.md)

### `index_present`

Occurrences: 3

Context: ...s.path.join(folder, SAFE_WEIGHTS_INDEX_NAME)      index_present = os.path.isfile(index_file)     safe_index_prese...

[View in documentation](trainer_utils.py_docs.md)

### `init_reported`

Occurrences: 3

Context: ...r_stage = None         self.cpu = {}         self.init_reported = False      def derive_stage(self):         """d...

[View in documentation](trainer_utils.py_docs.md)

### `init_seed`

Occurrences: 2

Context: ...eed during Dataloader initialization.     """     init_seed = torch.initial_seed() % 2**32     worker_seed = ...

[View in documentation](trainer_utils.py_docs.md)

### `initial_seed`

Occurrences: 1

Context: ...der initialization.     """     init_seed = torch.initial_seed() % 2**32     worker_seed = num_workers * rank + ...

[View in documentation](trainer_utils.py_docs.md)

### `inspect`

Occurrences: 4

Context: ...""  import copy import functools import gc import inspect import json import os import random import re imp...

[View in documentation](trainer_utils.py_docs.md)

### `int_uniform`

Occurrences: 2

Context: ...            "num_train_epochs": {"distribution": "int_uniform", "min": 1, "max": 6},             "seed": {"dist...

[View in documentation](trainer_utils.py_docs.md)

### `inverse_sqrt`

Occurrences: 2

Context: ...= [`get_constant_schedule_with_warmup`]        - "inverse_sqrt" = [`get_inverse_sqrt_schedule`]        - "reduce...

[View in documentation](trainer_utils.py_docs.md)

### `is_available`

Occurrences: 4

Context: ...self.torch is not None:             if torch.cuda.is_available():                 self.torch.cuda.reset_peak_mem...

[View in documentation](trainer_utils.py_docs.md)

### `is_main_process`

Occurrences: 1

Context: ...optuna"     RAY = "ray"     WANDB = "wandb"   def is_main_process(local_rank):     """     Whether or not the curre...

[View in documentation](trainer_utils.py_docs.md)

### `is_optuna_available`

Occurrences: 2

Context: ...> dict[str, float]:     from .integrations import is_optuna_available      assert is_optuna_available(), "This function...

[View in documentation](trainer_utils.py_docs.md)

### `is_psutil_available`

Occurrences: 2

Context: ...  ExplicitEnum,     check_torch_load_is_safe,     is_psutil_available,     is_torch_available,     is_torch_cuda_availa...

[View in documentation](trainer_utils.py_docs.md)

### `is_ray_tune_available`

Occurrences: 2

Context: ... -> dict[str, Any]:     from .integrations import is_ray_tune_available      assert is_ray_tune_available(), "This functi...

[View in documentation](trainer_utils.py_docs.md)

### `is_regex`

Occurrences: 4

Context: ...gex).     """     target_module_found = False     is_regex = False      if isinstance(optim_target_modules, ...

[View in documentation](trainer_utils.py_docs.md)

### `is_torch_available`

Occurrences: 6

Context: ..._torch_load_is_safe,     is_psutil_available,     is_torch_available,     is_torch_cuda_available,     is_torch_hpu_av...

[View in documentation](trainer_utils.py_docs.md)

### `is_torch_cuda_available`

Occurrences: 2

Context: ... is_psutil_available,     is_torch_available,     is_torch_cuda_available,     is_torch_hpu_available,     is_torch_mlu_ava...

[View in documentation](trainer_utils.py_docs.md)

### `is_torch_hpu_available`

Occurrences: 7

Context: ...torch_available,     is_torch_cuda_available,     is_torch_hpu_available,     is_torch_mlu_available,     is_torch_mps_ava...

[View in documentation](trainer_utils.py_docs.md)

### `is_torch_mlu_available`

Occurrences: 7

Context: ...h_cuda_available,     is_torch_hpu_available,     is_torch_mlu_available,     is_torch_mps_available,     is_torch_musa_av...

[View in documentation](trainer_utils.py_docs.md)

### `is_torch_mps_available`

Occurrences: 6

Context: ...ch_hpu_available,     is_torch_mlu_available,     is_torch_mps_available,     is_torch_musa_available,     is_torch_npu_av...

[View in documentation](trainer_utils.py_docs.md)

### `is_torch_musa_available`

Occurrences: 7

Context: ...ch_mlu_available,     is_torch_mps_available,     is_torch_musa_available,     is_torch_npu_available,     is_torch_xla_ava...

[View in documentation](trainer_utils.py_docs.md)

### `is_torch_npu_available`

Occurrences: 7

Context: ...h_mps_available,     is_torch_musa_available,     is_torch_npu_available,     is_torch_xla_available,     is_torch_xpu_ava...

[View in documentation](trainer_utils.py_docs.md)

### `is_torch_xla_available`

Occurrences: 3

Context: ...h_musa_available,     is_torch_npu_available,     is_torch_xla_available,     is_torch_xpu_available,     requires_backend...

[View in documentation](trainer_utils.py_docs.md)

### `is_torch_xpu_available`

Occurrences: 7

Context: ...ch_npu_available,     is_torch_xla_available,     is_torch_xpu_available,     requires_backends, )   if is_torch_available...

[View in documentation](trainer_utils.py_docs.md)

### `is_wandb_available`

Occurrences: 2

Context: ... -> dict[str, Any]:     from .integrations import is_wandb_available      if not is_wandb_available():         raise I...

[View in documentation](trainer_utils.py_docs.md)

### `json`

Occurrences: 2

Context: ... import functools import gc import inspect import json import os import random import re import threadin...

[View in documentation](trainer_utils.py_docs.md)

### `label_ids`

Occurrences: 7

Context: ...(`np.ndarray`): Predictions of the model.         label_ids (`np.ndarray`): Targets to be matched.         in...

[View in documentation](trainer_utils.py_docs.md)

### `learning_rate`

Occurrences: 4

Context: ...lled: `pip install optuna`"     return {         "learning_rate": trial.suggest_float("learning_rate", 1e-6, 1e-4...

[View in documentation](trainer_utils.py_docs.md)

### `load_file`

Occurrences: 1

Context: ...   import torch     from safetensors.torch import load_file as safe_load_file   def seed_worker(worker_id: in...

[View in documentation](trainer_utils.py_docs.md)

### `load_index`

Occurrences: 2

Context: ...resent and (prefer_safe or not index_present)     load_index = safe_index_file if load_safe else index_file   ...

[View in documentation](trainer_utils.py_docs.md)

### `load_safe`

Occurrences: 3

Context: ...ex ({' or '.join(filenames)}) in {folder}.")      load_safe = safe_index_present and (prefer_safe or not inde...

[View in documentation](trainer_utils.py_docs.md)

### `load_sharded_checkpoint`

Occurrences: 1

Context: ...d, is_regex      return target_module_found   def load_sharded_checkpoint(model, folder, strict=True, prefer_safe=True):   ...

[View in documentation](trainer_utils.py_docs.md)

### `load_state_dict`

Occurrences: 5

Context: ..."""     This is the same as     [`torch.nn.Module.load_state_dict`](https://pytorch.org/docs/stable/generated/torch...

[View in documentation](trainer_utils.py_docs.md)

### `loaded_keys`

Occurrences: 3

Context: ...map with the config.dynamic_weight_conversion     loaded_keys = index["weight_map"].keys()     model_keys = mod...

[View in documentation](trainer_utils.py_docs.md)

### `local_rank`

Occurrences: 5

Context: ...= "ray"     WANDB = "wandb"   def is_main_process(local_rank):     """     Whether or not the current process ...

[View in documentation](trainer_utils.py_docs.md)

### `log_metrics`

Occurrences: 1

Context: ...acies please read the documentation of [`~Trainer.log_metrics`].     """      # map trainer methods to metrics ...

[View in documentation](trainer_utils.py_docs.md)

### `lr_scheduler_type`

Occurrences: 1

Context: ...):     """     Scheduler names for the parameter `lr_scheduler_type` in [`TrainingArguments`].     By default, it use...

[View in documentation](trainer_utils.py_docs.md)

### `mag_norm`

Occurrences: 3

Context: ...h.tensor(output.size(1) * output.size(2))         mag_norm = module.neftune_noise_alpha / torch.sqrt(dims)  ...

[View in documentation](trainer_utils.py_docs.md)

### `manual_seed`

Occurrences: 1

Context: ...(seed)     if is_torch_available():         torch.manual_seed(seed)         torch.cuda.manual_seed_all(seed)   ...

[View in documentation](trainer_utils.py_docs.md)

### `manual_seed_all`

Occurrences: 6

Context: ...       torch.manual_seed(seed)         torch.cuda.manual_seed_all(seed)         # ^^ safe to call this function eve...

[View in documentation](trainer_utils.py_docs.md)

### `map_location`

Occurrences: 1

Context: ...ad_is_safe()         loader = partial(torch.load, map_location="cpu", weights_only=True)      for shard_file in ...

[View in documentation](trainer_utils.py_docs.md)

### `max_memory_allocated`

Occurrences: 7

Context: ...         self.gpu_mem_used_peak = self.torch.cuda.max_memory_allocated()             elif is_torch_mlu_available():     ...

[View in documentation](trainer_utils.py_docs.md)

### `memory_allocated`

Occurrences: 12

Context: ...     self.gpu_mem_used_at_start = self.torch.cuda.memory_allocated()             elif is_torch_mlu_available():     ...

[View in documentation](trainer_utils.py_docs.md)

### `memory_info`

Occurrences: 1

Context: ...he current process"""         return self.process.memory_info().rss      def peak_monitor_func(self):         s...

[View in documentation](trainer_utils.py_docs.md)

### `message_logged`

Occurrences: 3

Context: ...        self.model_name = model_name         self.message_logged = False      def _remove_columns(self, feature: d...

[View in documentation](trainer_utils.py_docs.md)

### `missing_keys`

Occurrences: 7

Context: ...eturns:         `NamedTuple`: A named tuple with `missing_keys` and `unexpected_keys` fields             - `miss...

[View in documentation](trainer_utils.py_docs.md)

### `model_keys`

Occurrences: 3

Context: ...     loaded_keys = index["weight_map"].keys()     model_keys = model.state_dict().keys()     missing_keys = [k...

[View in documentation](trainer_utils.py_docs.md)

### `model_name`

Occurrences: 6

Context: ...  signature_columns,         logger=None,         model_name: Optional[str] = None,         description: Optio...

[View in documentation](trainer_utils.py_docs.md)

### `neftune_noise_alpha`

Occurrences: 3

Context: ... ```python     model = ...     model.embed_tokens.neftune_noise_alpha = 0.1     model.embed_tokens.register_forward_hoo...

[View in documentation](trainer_utils.py_docs.md)

### `neftune_post_forward_hook`

Occurrences: 2

Context: ...():         torch.xpu.manual_seed_all(seed)   def neftune_post_forward_hook(module, input, output):     """     Implements th...

[View in documentation](trainer_utils.py_docs.md)

### `no_shard`

Occurrences: 1

Context: ...  SHARD_GRAD_OP = "shard_grad_op"     NO_SHARD = "no_shard"     HYBRID_SHARD = "hybrid_shard"     HYBRID_SHA...

[View in documentation](trainer_utils.py_docs.md)

### `num_samples`

Occurrences: 5

Context: ...ay]]]     metrics: Optional[dict[str, float]]     num_samples: Optional[int]   class PredictionOutput(NamedTupl...

[View in documentation](trainer_utils.py_docs.md)

### `num_steps`

Occurrences: 4

Context: ...peed_metrics(split, start_time, num_samples=None, num_steps=None, num_tokens=None):     """     Measure and r...

[View in documentation](trainer_utils.py_docs.md)

### `num_tokens`

Occurrences: 4

Context: ...it, start_time, num_samples=None, num_steps=None, num_tokens=None):     """     Measure and return speed perfo...

[View in documentation](trainer_utils.py_docs.md)

### `num_train_epochs`

Occurrences: 4

Context: ...("learning_rate", 1e-6, 1e-4, log=True),         "num_train_epochs": trial.suggest_int("num_train_epochs", 1, 5),   ...

[View in documentation](trainer_utils.py_docs.md)

### `num_workers`

Occurrences: 2

Context: ... safe_load_file   def seed_worker(worker_id: int, num_workers: int, rank: int):     """     Helper function to ...

[View in documentation](trainer_utils.py_docs.md)

### `number_of_arguments`

Occurrences: 1

Context: ...   return metrics.item()     return metrics   def number_of_arguments(func):     """     Return the number of arguments...

[View in documentation](trainer_utils.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...g import Any, NamedTuple, Optional, Union  import numpy as np  from .utils import (     SAFE_WEIGHTS_INDE...

[View in documentation](trainer_utils.py_docs.md)

### `optim_target_module`

Occurrences: 2

Context: ...odule_found = True     elif any(bool(re.fullmatch(optim_target_module, key)) for optim_target_module in optim_target_mo...

[View in documentation](trainer_utils.py_docs.md)

### `optim_target_modules`

Occurrences: 11

Context: ...llator(features)   def check_target_module_exists(optim_target_modules, key: str, return_is_regex: bool = False):     ""...

[View in documentation](trainer_utils.py_docs.md)

### `partial`

Occurrences: 6

Context: ...ections.abc import Callable from functools import partial from typing import Any, NamedTuple, Optional, Uni...

[View in documentation](trainer_utils.py_docs.md)

### `peak_monitor_func`

Occurrences: 3

Context: ...   return self.process.memory_info().rss      def peak_monitor_func(self):         self.cpu_mem_used_peak = -1       ...

[View in documentation](trainer_utils.py_docs.md)

### `peak_monitor_thread`

Occurrences: 3

Context: ...ed()          self.peak_monitoring = True         peak_monitor_thread = threading.Thread(target=self.peak_monitor_func)...

[View in documentation](trainer_utils.py_docs.md)

### `peak_monitoring`

Occurrences: 3

Context: ...ime.sleep(0.001) # 1msec              if not self.peak_monitoring:                 break      def start(self):     ...

[View in documentation](trainer_utils.py_docs.md)

### `peaked_delta`

Occurrences: 1

Context: ... memory between the end and the start         # - peaked_delta: the difference between the peak memory and the c...

[View in documentation](trainer_utils.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 4

Context: ...seed": trial.suggest_int("seed", 1, 40),         "per_device_train_batch_size": trial.suggest_categorical("per_device_train_bat...

[View in documentation](trainer_utils.py_docs.md)

### `prefer_safe`

Occurrences: 4

Context: ...ad_sharded_checkpoint(model, folder, strict=True, prefer_safe=True):     """     This is the same as     [`torc...

[View in documentation](trainer_utils.py_docs.md)

### `psutil`

Occurrences: 5

Context: ...emory.      This class will silently skip unless `psutil` is available. Install with `pip install psutil`....

[View in documentation](trainer_utils.py_docs.md)

### `random`

Occurrences: 5

Context: ...rt gc import inspect import json import os import random import re import threading import time from colle...

[View in documentation](trainer_utils.py_docs.md)

### `reduce_lr_on_plateau`

Occurrences: 2

Context: ...e_sqrt" = [`get_inverse_sqrt_schedule`]        - "reduce_lr_on_plateau" = [`get_reduce_on_plateau_schedule`]        - "c...

[View in documentation](trainer_utils.py_docs.md)

### `register_forward_hook`

Occurrences: 1

Context: ....neftune_noise_alpha = 0.1     model.embed_tokens.register_forward_hook(neftune_post_forward_hook)     ```     Args:     ...

[View in documentation](trainer_utils.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ch_xla_available,     is_torch_xpu_available,     requires_backends, )   if is_torch_available():     import torch   ...

[View in documentation](trainer_utils.py_docs.md)

### `reset_peak_memory_stats`

Occurrences: 6

Context: ...a.is_available():                 self.torch.cuda.reset_peak_memory_stats()                 self.torch.cuda.empty_cache()  ...

[View in documentation](trainer_utils.py_docs.md)

### `return_is_regex`

Occurrences: 3

Context: ...get_module_exists(optim_target_modules, key: str, return_is_regex: bool = False):     """A helper method to check i...

[View in documentation](trainer_utils.py_docs.md)

### `run_id`

Occurrences: 3

Context: ...yperparameter_search`]).      Parameters:         run_id (`str`):             The id of the best run (if m...

[View in documentation](trainer_utils.py_docs.md)

### `run_summary`

Occurrences: 2

Context: ...e hyperparameters picked to get this run.         run_summary (`Optional[Any]`):             A summary of tunin...

[View in documentation](trainer_utils.py_docs.md)

### `safe_index_file`

Occurrences: 3

Context: ...le = os.path.join(folder, WEIGHTS_INDEX_NAME)     safe_index_file = os.path.join(folder, SAFE_WEIGHTS_INDEX_NAME)  ...

[View in documentation](trainer_utils.py_docs.md)

### `safe_index_present`

Occurrences: 3

Context: ...   index_present = os.path.isfile(index_file)     safe_index_present = os.path.isfile(safe_index_file)      if not ind...

[View in documentation](trainer_utils.py_docs.md)

### `safe_load_file`

Occurrences: 2

Context: ...ch     from safetensors.torch import load_file as safe_load_file   def seed_worker(worker_id: int, num_workers: in...

[View in documentation](trainer_utils.py_docs.md)

### `safetensors.torch`

Occurrences: 1

Context: ...f is_torch_available():     import torch     from safetensors.torch import load_file as safe_load_file   def seed_wor...

[View in documentation](trainer_utils.py_docs.md)

### `samples_per_second`

Occurrences: 2

Context: ...rn result     if num_samples is not None:         samples_per_second = num_samples / runtime         result[f"{split}_...

[View in documentation](trainer_utils.py_docs.md)

### `seed_worker`

Occurrences: 1

Context: ...rs.torch import load_file as safe_load_file   def seed_worker(worker_id: int, num_workers: int, rank: int):    ...

[View in documentation](trainer_utils.py_docs.md)

### `set_seed`

Occurrences: 3

Context: ... worker_seed = num_workers * rank + init_seed     set_seed(worker_seed)   def enable_full_determinism(seed: ...

[View in documentation](trainer_utils.py_docs.md)

### `shard_file`

Occurrences: 2

Context: ..., map_location="cpu", weights_only=True)      for shard_file in shard_files:         state_dict = loader(os.pa...

[View in documentation](trainer_utils.py_docs.md)

### `shard_files`

Occurrences: 2

Context: ...="utf-8") as f:         index = json.load(f)      shard_files = list(set(index["weight_map"].values()))      # ...

[View in documentation](trainer_utils.py_docs.md)

### `shard_grad_op`

Occurrences: 1

Context: ...   FULL_SHARD = "full_shard"     SHARD_GRAD_OP = "shard_grad_op"     NO_SHARD = "no_shard"     HYBRID_SHARD = "hy...

[View in documentation](trainer_utils.py_docs.md)

### `signature_columns`

Occurrences: 5

Context: ...t__(         self,         data_collator,         signature_columns,         logger=None,         model_name: Optiona...

[View in documentation](trainer_utils.py_docs.md)

### `skip_memory_metrics`

Occurrences: 9

Context: ...._memory_tracker = TrainerMemoryTracker(self.args.skip_memory_metrics)     self._memory_tracker.start()     # code ... ...

[View in documentation](trainer_utils.py_docs.md)

### `speed_metrics`

Occurrences: 3

Context: ...pop("epoch", None)     # Remove speed metrics     speed_metrics = [m for m in metrics if m.endswith("_runtime") o...

[View in documentation](trainer_utils.py_docs.md)

### `start`

Occurrences: 6

Context: ...train, eval, test...)     - start_time: operation start time     - num_samples: number of samples process...

[View in documentation](trainer_utils.py_docs.md)

### `start_time`

Occurrences: 4

Context: ...ld_size()     return 1   def speed_metrics(split, start_time, num_samples=None, num_steps=None, num_tokens=Non...

[View in documentation](trainer_utils.py_docs.md)

### `starting_batch_size`

Occurrences: 7

Context: ...ch_size(     function: Optional[Callable] = None, starting_batch_size: int = 128, auto_find_batch_size: bool = False ):...

[View in documentation](trainer_utils.py_docs.md)

### `state_dict`

Occurrences: 5

Context: ...index["weight_map"].keys()     model_keys = model.state_dict().keys()     missing_keys = [key for key in model...

[View in documentation](trainer_utils.py_docs.md)

### `steps_per_second`

Occurrences: 2

Context: ..._second, 3)     if num_steps is not None:         steps_per_second = num_steps / runtime         result[f"{split}_st...

[View in documentation](trainer_utils.py_docs.md)

### `stop`

Occurrences: 4

Context: ...True         peak_monitor_thread.start()      def stop(self, stage):         """stop tracking for the pa...

[View in documentation](trainer_utils.py_docs.md)

### `stop_and_update_metrics`

Occurrences: 2

Context: ... {"train_runtime": 10.5}     self._memory_tracker.stop_and_update_metrics(metrics)     ```      To understand this class' i...

[View in documentation](trainer_utils.py_docs.md)

### `str_missing_keys`

Occurrences: 2

Context: ..._}"         if len(missing_keys) > 0:             str_missing_keys = ",".join([f'"{k}"' for k in missing_keys])     ...

[View in documentation](trainer_utils.py_docs.md)

### `str_unexpected_keys`

Occurrences: 2

Context: ...         if len(unexpected_keys) > 0:             str_unexpected_keys = ",".join([f'"{k}"' for k in unexpected_keys])  ...

[View in documentation](trainer_utils.py_docs.md)

### `suggest_categorical`

Occurrences: 1

Context: ...40),         "per_device_train_batch_size": trial.suggest_categorical("per_device_train_batch_size", [4, 8, 16, 32, 64]...

[View in documentation](trainer_utils.py_docs.md)

### `suggest_float`

Occurrences: 1

Context: ...una`"     return {         "learning_rate": trial.suggest_float("learning_rate", 1e-6, 1e-4, log=True),         "...

[View in documentation](trainer_utils.py_docs.md)

### `suggest_int`

Occurrences: 2

Context: ...e-4, log=True),         "num_train_epochs": trial.suggest_int("num_train_epochs", 1, 5),         "seed": trial....

[View in documentation](trainer_utils.py_docs.md)

### `target_key`

Occurrences: 2

Context: ...s         target_module_found = True     elif any(target_key in key for target_key in optim_target_modules):  ...

[View in documentation](trainer_utils.py_docs.md)

### `target_module_found`

Occurrences: 9

Context: ...r         for extra modules being found (only if `target_module_found=True` for an array of regex).     """     target_...

[View in documentation](trainer_utils.py_docs.md)

### `target_modules`

Occurrences: 1

Context: ...tr         # this module is specified directly in target_modules         target_module_found = True     elif any(t...

[View in documentation](trainer_utils.py_docs.md)

### `that`

Occurrences: 7

Context: ...is slightly adapted from the original source code that can be found here:     https://github.com/neelsja...

[View in documentation](trainer_utils.py_docs.md)

### `threading`

Occurrences: 2

Context: ...ort json import os import random import re import threading import time from collections.abc import Callable ...

[View in documentation](trainer_utils.py_docs.md)

### `time`

Occurrences: 6

Context: ...s import random import re import threading import time from collections.abc import Callable from functoo...

[View in documentation](trainer_utils.py_docs.md)

### `tokens_per_second`

Occurrences: 2

Context: ...second, 3)     if num_tokens is not None:         tokens_per_second = num_tokens / runtime         result[f"{split}_t...

[View in documentation](trainer_utils.py_docs.md)

### `torch`

Occurrences: 101

Context: ...backends, )   if is_torch_available():     import torch     from safetensors.torch import load_file as sa...

[View in documentation](trainer_utils.py_docs.md)

### `torch_xla`

Occurrences: 2

Context: ..."     if is_torch_xla_available():         import torch_xla.runtime as xr          return xr.global_ordinal()...

[View in documentation](trainer_utils.py_docs.md)

### `torch_xla.runtime`

Occurrences: 2

Context: ..."     if is_torch_xla_available():         import torch_xla.runtime as xr          return xr.global_ordinal() == 0   ...

[View in documentation](trainer_utils.py_docs.md)

### `total_args`

Occurrences: 2

Context: ...  if isinstance(func, functools.partial):         total_args = len(inspect.signature(func.func).parameters)   ...

[View in documentation](trainer_utils.py_docs.md)

### `total_processes_number`

Occurrences: 1

Context: ...nal() == 0     return local_rank in [-1, 0]   def total_processes_number(local_rank):     """     Return the number of pro...

[View in documentation](trainer_utils.py_docs.md)

### `train_runtime`

Occurrences: 1

Context: ...ry_tracker.start()     # code ...     metrics = {"train_runtime": 10.5}     self._memory_tracker.stop_and_update_...

[View in documentation](trainer_utils.py_docs.md)

### `training_loss`

Occurrences: 1

Context: ...TrainOutput(NamedTuple):     global_step: int     training_loss: float     metrics: dict[str, float]   PREFIX_CHE...

[View in documentation](trainer_utils.py_docs.md)

### `tune`

Occurrences: 7

Context: ...            A summary of tuning experiments. `ray.tune.ExperimentAnalysis` object for Ray backend.     "...

[View in documentation](trainer_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport Callable from functools import partial from typing import Any, NamedTuple, Optional, Union  import n...

[View in documentation](trainer_utils.py_docs.md)

### `unexpected_keys`

Occurrences: 7

Context: ...medTuple`: A named tuple with `missing_keys` and `unexpected_keys` fields             - `missing_keys` is a list of...

[View in documentation](trainer_utils.py_docs.md)

### `update_metrics`

Occurrences: 2

Context: ...e finished         self.cur_stage = None      def update_metrics(self, stage, metrics):         """updates the met...

[View in documentation](trainer_utils.py_docs.md)

### `use_deterministic_algorithms`

Occurrences: 2

Context: ...ASH_ATTENTION_DETERMINISTIC"] = "1"         torch.use_deterministic_algorithms(True, warn_only=warn_only)          # Enable CUDN...

[View in documentation](trainer_utils.py_docs.md)

### `warmup_stable_decay`

Occurrences: 2

Context: ...h_min_lr_schedule_with_warmup_lr_rate`]        - "warmup_stable_decay" = [`get_wsd_schedule`]     """      LINEAR = "li...

[View in documentation](trainer_utils.py_docs.md)

### `warn_only`

Occurrences: 3

Context: ...er_seed)   def enable_full_determinism(seed: int, warn_only: bool = False):     """     Helper function for r...

[View in documentation](trainer_utils.py_docs.md)

### `weight_map`

Occurrences: 2

Context: ...= json.load(f)      shard_files = list(set(index["weight_map"].values()))      # If strict=True, error before ...

[View in documentation](trainer_utils.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ... loader = partial(torch.load, map_location="cpu", weights_only=True)      for shard_file in shard_files:        ...

[View in documentation](trainer_utils.py_docs.md)

### `will`

Occurrences: 7

Context: ...f models were saved, the corresponding checkpoint will be in the folder ending             with run-{run...

[View in documentation](trainer_utils.py_docs.md)

### `worker_id`

Occurrences: 1

Context: ...ort load_file as safe_load_file   def seed_worker(worker_id: int, num_workers: int, rank: int):     """     H...

[View in documentation](trainer_utils.py_docs.md)

### `worker_seed`

Occurrences: 2

Context: ...     init_seed = torch.initial_seed() % 2**32     worker_seed = num_workers * rank + init_seed     set_seed(wor...

[View in documentation](trainer_utils.py_docs.md)

### `world_size`

Occurrences: 1

Context: ...import torch_xla.runtime as xr          return xr.world_size()     elif local_rank != -1 and is_torch_availabl...

[View in documentation](trainer_utils.py_docs.md)

### `zeros_like`

Occurrences: 1

Context: ... torch.sqrt(dims)         output = output + torch.zeros_like(output).uniform_(-mag_norm, mag_norm)     return ...

[View in documentation](trainer_utils.py_docs.md)

