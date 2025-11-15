# Keywords: deepspeed.py

**File**: `src/transformers/integrations/deepspeed.py`
**Keywords extracted**: 145

---

## Keyword Index

### `APIs`

Occurrences: 1

Context: ...bject to allow us to get to Deepspeed config from APIs     # that don't have an easy way to get to the D...

[View in documentation](deepspeed.py_docs.md)

### `DeepSpeed`

Occurrences: 14

Context: ...pSpeedConfig):     """     This object contains a DeepSpeed configuration dictionary and can be quickly queri...

[View in documentation](deepspeed.py_docs.md)

### `DeepSpeedConfig`

Occurrences: 3

Context: ...erate.utils.deepspeed import HfDeepSpeedConfig as DeepSpeedConfig else:     # Inherits from a dummy `object` if acc...

[View in documentation](deepspeed.py_docs.md)

### `DeepSpeedEngine`

Occurrences: 1

Context: ...th to a checkpoint if to resume from after normal DeepSpeedEngine load         inference: launch in inference mode ...

[View in documentation](deepspeed.py_docs.md)

### `DummyOptim`

Occurrences: 3

Context: ...uration.     """     from accelerate.utils import DummyOptim, DummyScheduler      config = hf_deepspeed_config...

[View in documentation](deepspeed.py_docs.md)

### `DummyScheduler`

Occurrences: 3

Context: ... """     from accelerate.utils import DummyOptim, DummyScheduler      config = hf_deepspeed_config.config      # M...

[View in documentation](deepspeed.py_docs.md)

### `GatheredParameters`

Occurrences: 1

Context: ...ns them again                 with deepspeed.zero.GatheredParameters(params_to_gather, modifier_rank=0):              ...

[View in documentation](deepspeed.py_docs.md)

### `HfDeepSpeedConfig`

Occurrences: 4

Context: ...ble():     from accelerate.utils.deepspeed import HfDeepSpeedConfig as DeepSpeedConfig else:     # Inherits from a du...

[View in documentation](deepspeed.py_docs.md)

### `HfTrainerDeepSpeedConfig`

Occurrences: 3

Context: ...gram is still running.      [`Trainer`] uses the `HfTrainerDeepSpeedConfig` subclass instead. That subclass has logic to syn...

[View in documentation](deepspeed.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](deepspeed.py_docs.md)

### `OneBitAdam`

Occurrences: 1

Context: ...LAMB)"             )          # ds supports Adam, OneBitAdam, and Lamb optimizers and can import other optimiz...

[View in documentation](deepspeed.py_docs.md)

### `PackageNotFoundError`

Occurrences: 1

Context: ...    return True         except importlib_metadata.PackageNotFoundError:             return False   if is_accelerate_avai...

[View in documentation](deepspeed.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ...or parallelism API.      Nearly identical code to PyTorch's `_load_from_state_dict`     """     # copy stat...

[View in documentation](deepspeed.py_docs.md)

### `TrainingArguments`

Occurrences: 8

Context: ...ic to sync the configuration     with values of [`TrainingArguments`] by replacing special placeholder values: `"auto...

[View in documentation](deepspeed.py_docs.md)

### `ValueError`

Occurrences: 6

Context: ...        if self._dtype is None:             raise ValueError("trainer_config_process() wasn't called yet to te...

[View in documentation](deepspeed.py_docs.md)

### `__init__`

Occurrences: 4

Context: ... DeepSpeed config file or dict.      """      def __init__(self, config_file_or_dict):         # set global ...

[View in documentation](deepspeed.py_docs.md)

### `_load_state_dict_into_zero3_model`

Occurrences: 2

Context: ..._ref().config     else:         return None   def _load_state_dict_into_zero3_model(model_to_load, state_dict):     """     Loads sta...

[View in documentation](deepspeed.py_docs.md)

### `_lr_scheduler_callable`

Occurrences: 3

Context: ...instance(optimizer, DummyOptim):              def _lr_scheduler_callable(optimizer):                 # create a shallow co...

[View in documentation](deepspeed.py_docs.md)

### `accelerate.utils`

Occurrences: 2

Context: ...vailable() and is_deepspeed_available():     from accelerate.utils.deepspeed import HfDeepSpeedConfig as DeepSpeedCo...

[View in documentation](deepspeed.py_docs.md)

### `accelerate.utils.deepspeed`

Occurrences: 1

Context: ...vailable() and is_deepspeed_available():     from accelerate.utils.deepspeed import HfDeepSpeedConfig as DeepSpeedConfig else:...

[View in documentation](deepspeed.py_docs.md)

### `adam_epsilon`

Occurrences: 2

Context: ...     self.fill_match("optimizer.params.eps", args.adam_epsilon, "adam_epsilon")         self.fill_match("optimiz...

[View in documentation](deepspeed.py_docs.md)

### `after`

Occurrences: 4

Context: ...ing_steps):         """         This stage is run after we have the model and know num_training_steps.   ...

[View in documentation](deepspeed.py_docs.md)

### `areas`

Occurrences: 1

Context: ...le's globals to be able to access the config from areas where     things like the Trainer object is not a...

[View in documentation](deepspeed.py_docs.md)

### `assign_to_params_buffers`

Occurrences: 5

Context: ...ef load(module: nn.Module, state_dict, prefix="", assign_to_params_buffers=False):         local_metadata = {} if metadata i...

[View in documentation](deepspeed.py_docs.md)

### `auto_find_batch_size`

Occurrences: 4

Context: ...alse)      def trainer_config_process(self, args, auto_find_batch_size=False):         """         Adjust the config wit...

[View in documentation](deepspeed.py_docs.md)

### `autotp_size`

Occurrences: 1

Context: ...eed_config.config.get("tensor_parallel", {}).get("autotp_size", 1)         if deepspeed_tp_size > 1:           ...

[View in documentation](deepspeed.py_docs.md)

### `builtins`

Occurrences: 1

Context: ...as it checks if accelerate is available.     from builtins import object as DeepSpeedConfig   class HfDeepSp...

[View in documentation](deepspeed.py_docs.md)

### `checkpoint`

Occurrences: 11

Context: ...ave_on_each_node == True             self.config["checkpoint"] = self.config.get("checkpoint", {})            ...

[View in documentation](deepspeed.py_docs.md)

### `checkpoint_path`

Occurrences: 6

Context: ...  def deepspeed_load_checkpoint(deepspeed_engine, checkpoint_path, load_module_strict=True):     # it's possible th...

[View in documentation](deepspeed.py_docs.md)

### `config_file_or_dict`

Occurrences: 5

Context: ...on is not modified in any way.      Args:         config_file_or_dict (`Union[str, Dict]`): path to DeepSpeed config fi...

[View in documentation](deepspeed.py_docs.md)

### `copy`

Occurrences: 8

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](deepspeed.py_docs.md)

### `create_optimizer`

Occurrences: 1

Context: ...ses AdamW by default.         optimizer = trainer.create_optimizer()         # To use other optimizers requires void...

[View in documentation](deepspeed.py_docs.md)

### `create_scheduler`

Occurrences: 2

Context: ... None                 lr_scheduler = trainer_copy.create_scheduler(                     num_training_steps=num_train...

[View in documentation](deepspeed.py_docs.md)

### `deepspeed`

Occurrences: 15

Context: ...):     package_exists = importlib.util.find_spec("deepspeed") is not None      # Check we're not importing a ...

[View in documentation](deepspeed.py_docs.md)

### `deepspeed.utils`

Occurrences: 1

Context: ...epspeedai/DeepSpeed/issues/1612      """     from deepspeed.utils import logger as ds_logger      model = trainer.m...

[View in documentation](deepspeed.py_docs.md)

### `deepspeed_checkpoint_dirs`

Occurrences: 2

Context: ... like a deepspeed checkpoint     import glob      deepspeed_checkpoint_dirs = sorted(glob.glob(f"{checkpoint_path}/global_ste...

[View in documentation](deepspeed.py_docs.md)

### `deepspeed_config`

Occurrences: 1

Context: ...).is_zero3()     else:         return False   def deepspeed_config():     if _hf_deepspeed_config_weak_ref is not No...

[View in documentation](deepspeed.py_docs.md)

### `deepspeed_engine`

Occurrences: 2

Context: ...zer, lr_scheduler   def deepspeed_load_checkpoint(deepspeed_engine, checkpoint_path, load_module_strict=True):     #...

[View in documentation](deepspeed.py_docs.md)

### `deepspeed_init`

Occurrences: 3

Context: ...imizer)      return optimizer, lr_scheduler   def deepspeed_init(trainer, num_training_steps, inference=False):   ...

[View in documentation](deepspeed.py_docs.md)

### `deepspeed_load_checkpoint`

Occurrences: 1

Context: ...config)      return optimizer, lr_scheduler   def deepspeed_load_checkpoint(deepspeed_engine, checkpoint_path, load_module_st...

[View in documentation](deepspeed.py_docs.md)

### `deepspeed_optim_sched`

Occurrences: 2

Context: ...arams_buffers=False)      return error_msgs   def deepspeed_optim_sched(trainer, hf_deepspeed_config, args, num_training_...

[View in documentation](deepspeed.py_docs.md)

### `deepspeed_plugin`

Occurrences: 1

Context: ...  hf_deepspeed_config = trainer.accelerator.state.deepspeed_plugin.hf_ds_config      # resume config update - some b...

[View in documentation](deepspeed.py_docs.md)

### `deepspeed_tp_size`

Occurrences: 3

Context: ...or when deepspeed_init is used as re-init         deepspeed_tp_size = hf_deepspeed_config.config.get("tensor_parallel...

[View in documentation](deepspeed.py_docs.md)

### `del_config_sub_tree`

Occurrences: 2

Context: ...re-used for inference         hf_deepspeed_config.del_config_sub_tree("optimizer")         hf_deepspeed_config.del_conf...

[View in documentation](deepspeed.py_docs.md)

### `dep_version_check`

Occurrences: 3

Context: ...almethod  from ..dependency_versions_check import dep_version_check from ..utils import is_accelerate_available, is_t...

[View in documentation](deepspeed.py_docs.md)

### `dependency_versions_check`

Occurrences: 1

Context: ...akref from functools import partialmethod  from ..dependency_versions_check import dep_version_check from ..utils import is_a...

[View in documentation](deepspeed.py_docs.md)

### `ds_key`

Occurrences: 4

Context: ... or more mismatches.          """         config, ds_key = self.find_config_node(ds_key_long)         if c...

[View in documentation](deepspeed.py_docs.md)

### `ds_key_long`

Occurrences: 5

Context: ...        return self._dtype      def is_auto(self, ds_key_long):         val = self.get_value(ds_key_long)      ...

[View in documentation](deepspeed.py_docs.md)

### `ds_logger`

Occurrences: 2

Context: ...    """     from deepspeed.utils import logger as ds_logger      model = trainer.model     args = trainer.arg...

[View in documentation](deepspeed.py_docs.md)

### `ds_val`

Occurrences: 4

Context: ...   if not must_match:             return          ds_val = config.get(ds_key)         if ds_val is not Non...

[View in documentation](deepspeed.py_docs.md)

### `dtype`

Occurrences: 4

Context: ...type = None         self.mismatches = []      def dtype(self):         if self._dtype is None:           ...

[View in documentation](deepspeed.py_docs.md)

### `error_msgs`

Occurrences: 3

Context: ...one:         state_dict._metadata = metadata      error_msgs = []      # PyTorch's `_load_from_state_dict` doe...

[View in documentation](deepspeed.py_docs.md)

### `fill_match`

Occurrences: 15

Context: ...  else:             return val == "auto"      def fill_match(self, ds_key_long, hf_val, hf_key=None, must_matc...

[View in documentation](deepspeed.py_docs.md)

### `fill_only`

Occurrences: 5

Context: ...key_long}={ds_val} vs hf {hf_key}={hf_val}")      fill_only = partialmethod(fill_match, must_match=False)    ...

[View in documentation](deepspeed.py_docs.md)

### `find_config_node`

Occurrences: 1

Context: ...tches.          """         config, ds_key = self.find_config_node(ds_key_long)         if config is None:          ...

[View in documentation](deepspeed.py_docs.md)

### `find_spec`

Occurrences: 1

Context: ..._available():     package_exists = importlib.util.find_spec("deepspeed") is not None      # Check we're not i...

[View in documentation](deepspeed.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...s like the Trainer object is not available (e.g. `from_pretrained` and `_get_resized_embeddings`). Therefore     it...

[View in documentation](deepspeed.py_docs.md)

### `functools`

Occurrences: 1

Context: ...etadata import importlib.util import weakref from functools import partialmethod  from ..dependency_versions_...

[View in documentation](deepspeed.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...torch     from torch import nn   logger = logging.get_logger(__name__)   def is_deepspeed_available():     pac...

[View in documentation](deepspeed.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...tent with the Trainer     ds_logger.setLevel(args.get_process_log_level())      if inference:         # only Z3 makes sen...

[View in documentation](deepspeed.py_docs.md)

### `get_rank`

Occurrences: 1

Context: ...rank=0):                     if torch.distributed.get_rank() == 0:                         module._load_from...

[View in documentation](deepspeed.py_docs.md)

### `get_value`

Occurrences: 1

Context: ...ef is_auto(self, ds_key_long):         val = self.get_value(ds_key_long)         if val is None:             ...

[View in documentation](deepspeed.py_docs.md)

### `get_warmup_steps`

Occurrences: 1

Context: ...eduler.params.warmup_num_steps",             args.get_warmup_steps(num_training_steps),             "warmup_steps", ...

[View in documentation](deepspeed.py_docs.md)

### `glob`

Occurrences: 3

Context: ...what looks like a deepspeed checkpoint     import glob      deepspeed_checkpoint_dirs = sorted(glob.glob...

[View in documentation](deepspeed.py_docs.md)

### `global_step`

Occurrences: 1

Context: ...point_dirs = sorted(glob.glob(f"{checkpoint_path}/global_step*"))      if len(deepspeed_checkpoint_dirs) > 0:  ...

[View in documentation](deepspeed.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 5

Context: ...e = world_size * train_micro_batch_size_per_gpu * gradient_accumulation_steps         train_batch_size = args.world_size * args...

[View in documentation](deepspeed.py_docs.md)

### `gradient_clipping`

Occurrences: 1

Context: ...nd_batch_size,         )         self.fill_match("gradient_clipping", args.max_grad_norm, "max_grad_norm")          s...

[View in documentation](deepspeed.py_docs.md)

### `hf_deepspeed_config`

Occurrences: 12

Context: ...n error_msgs   def deepspeed_optim_sched(trainer, hf_deepspeed_config, args, num_training_steps, model_parameters):    ...

[View in documentation](deepspeed.py_docs.md)

### `hf_deepspeed_config_obj`

Occurrences: 2

Context: ...fig_weak_ref = None   def set_hf_deepspeed_config(hf_deepspeed_config_obj):     # this is a special weakref global object t...

[View in documentation](deepspeed.py_docs.md)

### `hf_ds_config`

Occurrences: 1

Context: ...nfig = trainer.accelerator.state.deepspeed_plugin.hf_ds_config      # resume config update - some bits like `mod...

[View in documentation](deepspeed.py_docs.md)

### `hf_key`

Occurrences: 2

Context: ...o"      def fill_match(self, ds_key_long, hf_val, hf_key=None, must_match=True):         """         A uti...

[View in documentation](deepspeed.py_docs.md)

### `hf_val`

Occurrences: 4

Context: ... == "auto"      def fill_match(self, ds_key_long, hf_val, hf_key=None, must_match=True):         """      ...

[View in documentation](deepspeed.py_docs.md)

### `hidden_size`

Occurrences: 17

Context: ...ig keys that use `auto` value and rely on model's hidden_size         hidden_size_based_keys = [             "z...

[View in documentation](deepspeed.py_docs.md)

### `hidden_size_auto_keys`

Occurrences: 3

Context: ...3_param_persistence_threshold",         ]         hidden_size_auto_keys = [x for x in hidden_size_based_keys if self.is_a...

[View in documentation](deepspeed.py_docs.md)

### `hidden_size_based_keys`

Occurrences: 2

Context: ...to` value and rely on model's hidden_size         hidden_size_based_keys = [             "zero_optimization.reduce_bucket_...

[View in documentation](deepspeed.py_docs.md)

### `hidden_sizes`

Occurrences: 5

Context: ..._size                 elif hasattr(model.config, "hidden_sizes"):                     # if there are many hidden...

[View in documentation](deepspeed.py_docs.md)

### `importlib.metadata`

Occurrences: 1

Context: ...ntegration with Deepspeed """  import copy import importlib.metadata as importlib_metadata import importlib.util impor...

[View in documentation](deepspeed.py_docs.md)

### `importlib.util`

Occurrences: 2

Context: ...t importlib.metadata as importlib_metadata import importlib.util import weakref from functools import partialmetho...

[View in documentation](deepspeed.py_docs.md)

### `importlib_metadata`

Occurrences: 3

Context: ...eed """  import copy import importlib.metadata as importlib_metadata import importlib.util import weakref from functoo...

[View in documentation](deepspeed.py_docs.md)

### `instead`

Occurrences: 1

Context: ...er`] uses the `HfTrainerDeepSpeedConfig` subclass instead. That subclass has logic to sync the configuratio...

[View in documentation](deepspeed.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...heck import dep_version_check from ..utils import is_accelerate_available, is_torch_available, logging   if is_torch_availa...

[View in documentation](deepspeed.py_docs.md)

### `is_auto`

Occurrences: 2

Context: ... tell dtype")         return self._dtype      def is_auto(self, ds_key_long):         val = self.get_value(...

[View in documentation](deepspeed.py_docs.md)

### `is_deepspeed_available`

Occurrences: 2

Context: ... nn   logger = logging.get_logger(__name__)   def is_deepspeed_available():     package_exists = importlib.util.find_spec(...

[View in documentation](deepspeed.py_docs.md)

### `is_deepspeed_zero3_enabled`

Occurrences: 2

Context: ...ef     _hf_deepspeed_config_weak_ref = None   def is_deepspeed_zero3_enabled():     if _hf_deepspeed_config_weak_ref is not No...

[View in documentation](deepspeed.py_docs.md)

### `is_offload`

Occurrences: 1

Context: ...ameters)     else:         if hf_deepspeed_config.is_offload():             logger.info(                 "Dete...

[View in documentation](deepspeed.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...heck from ..utils import is_accelerate_available, is_torch_available, logging   if is_torch_available():     import to...

[View in documentation](deepspeed.py_docs.md)

### `is_true`

Occurrences: 2

Context: ...is a config that says differently         if self.is_true("bf16.enabled"):             self._dtype = torch....

[View in documentation](deepspeed.py_docs.md)

### `learning_rate`

Occurrences: 4

Context: ...      self.fill_match("optimizer.params.lr", args.learning_rate, "learning_rate")         self.fill_match(       ...

[View in documentation](deepspeed.py_docs.md)

### `load`

Occurrences: 4

Context: ...e need to apply the function recursively.     def load(module: nn.Module, state_dict, prefix="", assign_...

[View in documentation](deepspeed.py_docs.md)

### `load_checkpoint`

Occurrences: 1

Context: ...scheduler         load_path, _ = deepspeed_engine.load_checkpoint(             checkpoint_path,             load_mo...

[View in documentation](deepspeed.py_docs.md)

### `load_lr_scheduler_states`

Occurrences: 1

Context: ...          load_optimizer_states=True,             load_lr_scheduler_states=True,         )         if load_path is None:    ...

[View in documentation](deepspeed.py_docs.md)

### `load_module_strict`

Occurrences: 3

Context: ...oad_checkpoint(deepspeed_engine, checkpoint_path, load_module_strict=True):     # it's possible that the user is tryin...

[View in documentation](deepspeed.py_docs.md)

### `load_optimizer_states`

Occurrences: 1

Context: ...oad_module_strict=load_module_strict,             load_optimizer_states=True,             load_lr_scheduler_states=True, ...

[View in documentation](deepspeed.py_docs.md)

### `load_path`

Occurrences: 2

Context: ...ates self.optimizer and self.lr_scheduler         load_path, _ = deepspeed_engine.load_checkpoint(           ...

[View in documentation](deepspeed.py_docs.md)

### `local_metadata`

Occurrences: 3

Context: ...efix="", assign_to_params_buffers=False):         local_metadata = {} if metadata is None else metadata.get(prefix...

[View in documentation](deepspeed.py_docs.md)

### `logger`

Occurrences: 4

Context: ...le():     import torch     from torch import nn   logger = logging.get_logger(__name__)   def is_deepspeed...

[View in documentation](deepspeed.py_docs.md)

### `lr_scheduler`

Occurrences: 15

Context: ...nfig["zero_allow_untested_optimizer"] = True      lr_scheduler = None     if "scheduler" in config:         lr_s...

[View in documentation](deepspeed.py_docs.md)

### `lr_scheduler_callable`

Occurrences: 1

Context: ...         lr_scheduler = DummyScheduler(optimizer, lr_scheduler_callable=_lr_scheduler_callable)         else:            ...

[View in documentation](deepspeed.py_docs.md)

### `max_grad_norm`

Occurrences: 2

Context: ...        self.fill_match("gradient_clipping", args.max_grad_norm, "max_grad_norm")          self.fill_match("optim...

[View in documentation](deepspeed.py_docs.md)

### `model_parameters`

Occurrences: 5

Context: ...r, hf_deepspeed_config, args, num_training_steps, model_parameters):     """     A convenience wrapper that deals wi...

[View in documentation](deepspeed.py_docs.md)

### `model_path`

Occurrences: 1

Context: ...s possible that the user is trying to resume from model_path, which doesn't necessarily     # contain a deepsp...

[View in documentation](deepspeed.py_docs.md)

### `model_to_load`

Occurrences: 2

Context: ...turn None   def _load_state_dict_into_zero3_model(model_to_load, state_dict):     """     Loads state dict into a...

[View in documentation](deepspeed.py_docs.md)

### `modifier_rank`

Occurrences: 1

Context: ...epspeed.zero.GatheredParameters(params_to_gather, modifier_rank=0):                     if torch.distributed.get_...

[View in documentation](deepspeed.py_docs.md)

### `must_match`

Occurrences: 4

Context: ...ill_match(self, ds_key_long, hf_val, hf_key=None, must_match=True):         """         A utility method that ...

[View in documentation](deepspeed.py_docs.md)

### `named_parameters`

Occurrences: 4

Context: ...s that are in the current state_dict.             named_parameters = dict(module.named_parameters(prefix=prefix[:-1]...

[View in documentation](deepspeed.py_docs.md)

### `num_training_steps`

Occurrences: 15

Context: ...   def trainer_config_finalize(self, args, model, num_training_steps):         """         This stage is run after we ...

[View in documentation](deepspeed.py_docs.md)

### `object`

Occurrences: 14

Context: ...eepSpeedConfig else:     # Inherits from a dummy `object` if accelerate is not available, so that python s...

[View in documentation](deepspeed.py_docs.md)

### `other`

Occurrences: 2

Context: ...m, OneBitAdam, and Lamb optimizers and can import other optimizers from torch.         # But trainer uses...

[View in documentation](deepspeed.py_docs.md)

### `package_exists`

Occurrences: 2

Context: ...ger(__name__)   def is_deepspeed_available():     package_exists = importlib.util.find_spec("deepspeed") is not No...

[View in documentation](deepspeed.py_docs.md)

### `params_to_gather`

Occurrences: 3

Context: ...s(prefix=prefix[:-1], recurse=False))             params_to_gather = [named_parameters[k] for k in named_parameters ...

[View in documentation](deepspeed.py_docs.md)

### `partialmethod`

Occurrences: 2

Context: ...portlib.util import weakref from functools import partialmethod  from ..dependency_versions_check import dep_vers...

[View in documentation](deepspeed.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 3

Context: ...        train_batch_size = args.world_size * args.per_device_train_batch_size * args.gradient_accumulation_steps         self.f...

[View in documentation](deepspeed.py_docs.md)

### `pprint`

Occurrences: 3

Context: ...        )      # keep for quick debug:     # from pprint import pprint; pprint(config)      return optimiz...

[View in documentation](deepspeed.py_docs.md)

### `reduce_bucket_size`

Occurrences: 2

Context: ...ize_based_keys = [             "zero_optimization.reduce_bucket_size",             "zero_optimization.stage3_prefetch_...

[View in documentation](deepspeed.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...       model_parameters = list(filter(lambda p: p.requires_grad, model.parameters()))         optimizer, lr_sched...

[View in documentation](deepspeed.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 2

Context: ...ration with any relevant Trainer's args.      If `resume_from_checkpoint` was passed then an attempt to resume from a prev...

[View in documentation](deepspeed.py_docs.md)

### `save_on_each_node`

Occurrences: 3

Context: ...t set in trainer_config_finalize          if args.save_on_each_node:             # deepspeed uses shared storage by d...

[View in documentation](deepspeed.py_docs.md)

### `set_hf_deepspeed_config`

Occurrences: 2

Context: ...ict):         # set global weakref object         set_hf_deepspeed_config(self)         dep_version_check("accelerate")    ...

[View in documentation](deepspeed.py_docs.md)

### `state_dict`

Occurrences: 14

Context: ... _load_state_dict_into_zero3_model(model_to_load, state_dict):     """     Loads state dict into a model speci...

[View in documentation](deepspeed.py_docs.md)

### `tensor_parallel`

Occurrences: 1

Context: ...epspeed_tp_size = hf_deepspeed_config.config.get("tensor_parallel", {}).get("autotp_size", 1)         if deepspeed_...

[View in documentation](deepspeed.py_docs.md)

### `text_config`

Occurrences: 6

Context: ...izes)                 elif hasattr(model.config, "text_config") and hasattr(model.config.text_config, "hidden_s...

[View in documentation](deepspeed.py_docs.md)

### `this`

Occurrences: 11

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](deepspeed.py_docs.md)

### `torch`

Occurrences: 7

Context: ...le, logging   if is_torch_available():     import torch     from torch import nn   logger = logging.get_l...

[View in documentation](deepspeed.py_docs.md)

### `torch.`

Occurrences: 4

Context: ...s_true("bf16.enabled"):             self._dtype = torch.bfloat16         elif self.is_true("fp16.enabled")...

[View in documentation](deepspeed.py_docs.md)

### `total_num_steps`

Occurrences: 2

Context: ...", args.learning_rate, "learning_rate")         # total_num_steps - will get set in trainer_config_finalize        ...

[View in documentation](deepspeed.py_docs.md)

### `tp_model_init`

Occurrences: 1

Context: ...  import deepspeed              model = deepspeed.tp_model_init(                 model=model,                 tp_...

[View in documentation](deepspeed.py_docs.md)

### `tp_size`

Occurrences: 1

Context: ...nit(                 model=model,                 tp_size=deepspeed_tp_size,                 dtype=hf_deeps...

[View in documentation](deepspeed.py_docs.md)

### `train_batch_size`

Occurrences: 5

Context: ....         """         # DeepSpeed does:         # train_batch_size = world_size * train_micro_batch_size_per_gpu * g...

[View in documentation](deepspeed.py_docs.md)

### `train_micro_batch_size_per_gpu`

Occurrences: 3

Context: ...d does:         # train_batch_size = world_size * train_micro_batch_size_per_gpu * gradient_accumulation_steps         train_batch...

[View in documentation](deepspeed.py_docs.md)

### `trainer_config_finalize`

Occurrences: 4

Context: ...o `self.mismatched` - will assert during         `trainer_config_finalize` for one or more mismatches.          """        ...

[View in documentation](deepspeed.py_docs.md)

### `trainer_config_process`

Occurrences: 2

Context: ...elf._dtype is None:             raise ValueError("trainer_config_process() wasn't called yet to tell dtype")         retur...

[View in documentation](deepspeed.py_docs.md)

### `trainer_copy`

Occurrences: 3

Context: ...ns do not affect original trainer                 trainer_copy = copy.copy(trainer)                 # at the tim...

[View in documentation](deepspeed.py_docs.md)

### `unset_hf_deepspeed_config`

Occurrences: 1

Context: ..._ref = weakref.ref(hf_deepspeed_config_obj)   def unset_hf_deepspeed_config():     # useful for unit tests to ensure the glob...

[View in documentation](deepspeed.py_docs.md)

### `use_node_local_storage`

Occurrences: 1

Context: ...oint", {})             self.config["checkpoint"]["use_node_local_storage"] = args.save_on_each_node          # amp: simila...

[View in documentation](deepspeed.py_docs.md)

### `warmup_max_lr`

Occurrences: 1

Context: ...ner arg         self.fill_match("scheduler.params.warmup_max_lr", args.learning_rate, "learning_rate")         # ...

[View in documentation](deepspeed.py_docs.md)

### `warmup_min_lr`

Occurrences: 1

Context: ...decay")          self.fill_only("scheduler.params.warmup_min_lr", 0)  # not a trainer arg         self.fill_match...

[View in documentation](deepspeed.py_docs.md)

### `warmup_num_steps`

Occurrences: 1

Context: ...   self.fill_match(             "scheduler.params.warmup_num_steps",             args.get_warmup_steps(num_training_...

[View in documentation](deepspeed.py_docs.md)

### `warmup_steps`

Occurrences: 1

Context: ...et_warmup_steps(num_training_steps),             "warmup_steps",         )          if len(self.mismatches) > 0:...

[View in documentation](deepspeed.py_docs.md)

### `weakref`

Occurrences: 5

Context: ...s importlib_metadata import importlib.util import weakref from functools import partialmethod  from ..depen...

[View in documentation](deepspeed.py_docs.md)

### `weight_decay`

Occurrences: 3

Context: ...silon")         self.fill_match("optimizer.params.weight_decay", args.weight_decay, "weight_decay")          sel...

[View in documentation](deepspeed.py_docs.md)

### `world_size`

Occurrences: 2

Context: ...   # DeepSpeed does:         # train_batch_size = world_size * train_micro_batch_size_per_gpu * gradient_accum...

[View in documentation](deepspeed.py_docs.md)

### `zero_allow_untested_optimizer`

Occurrences: 2

Context: ...other optimizers requires voiding warranty with: `zero_allow_untested_optimizer`         config["zero_allow_untested_optimizer"] ...

[View in documentation](deepspeed.py_docs.md)

### `zero_optimization`

Occurrences: 6

Context: ...e         hidden_size_based_keys = [             "zero_optimization.reduce_bucket_size",             "zero_optimizati...

[View in documentation](deepspeed.py_docs.md)

