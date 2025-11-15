# Keywords: training_args.py

**File**: `src/transformers/training_args.py`
**Keywords extracted**: 418

---

## Keyword Index

### `.integrations`

Occurrences: 1

Context: ...."                 )             from transformers.integrations.deepspeed import HfTrainerDeepSpeedConfig        ...

[View in documentation](training_args.py_docs.md)

### `.utils`

Occurrences: 5

Context: ...AcceleratorState, PartialState     from accelerate.utils import DistributedType      from .trainer_pt_util...

[View in documentation](training_args.py_docs.md)

### `AcceleratorConfig`

Occurrences: 12

Context: ...istributedType      from .trainer_pt_utils import AcceleratorConfig  if is_accelerate_available("1.10.1"):     from a...

[View in documentation](training_args.py_docs.md)

### `AcceleratorState`

Occurrences: 4

Context: ...ate_available():     from accelerate.state import AcceleratorState, PartialState     from accelerate.utils import Di...

[View in documentation](training_args.py_docs.md)

### `AllGather`

Occurrences: 1

Context: ... `fsdp_config`. The former introduces a redundant AllGather"                 " operation in backward pass. Re...

[View in documentation](training_args.py_docs.md)

### `AssertionError`

Occurrences: 1

Context: ..., xbn.ProcessGroupXla):                     raise AssertionError("Failed to initialize torch.distributed process g...

[View in documentation](training_args.py_docs.md)

### `BertLayer`

Occurrences: 1

Context: ...layer class names (case-sensitive) to wrap, e.g, `BertLayer`, `GPTJBlock`,                     `T5Block` .......

[View in documentation](training_args.py_docs.md)

### `CodeCarbonCallback`

Occurrences: 1

Context: ...ing(                     "When using the Trainer, CodeCarbonCallback requires the `codecarbon` package, which is not c...

[View in documentation](training_args.py_docs.md)

### `DataLoader`

Occurrences: 2

Context: ...cast to each process. Will default to `True` for `DataLoader` whose                     underlying dataset is ...

[View in documentation](training_args.py_docs.md)

### `DataParallel`

Occurrences: 2

Context: ...e:                 # if n_gpu is > 1 we'll use nn.DataParallel.                 # If you only want to use a spec...

[View in documentation](training_args.py_docs.md)

### `DebugOption`

Occurrences: 4

Context: ...rt Any, Optional, Union  from .debug_utils import DebugOption from .trainer_utils import (     FSDPOption,     ...

[View in documentation](training_args.py_docs.md)

### `DeepSpeed`

Occurrences: 6

Context: ...   Use [Deepspeed](https://github.com/deepspeedai/DeepSpeed). This is an experimental feature and its API may...

[View in documentation](training_args.py_docs.md)

### `DeepSpeedPlugin`

Occurrences: 4

Context: ...d Plugin             from accelerate.utils import DeepSpeedPlugin              self.deepspeed_plugin = DeepSpeedPlu...

[View in documentation](training_args.py_docs.md)

### `DistributedDataParallel`

Occurrences: 7

Context: ...g `find_unused_parameters` passed to             `DistributedDataParallel`. Will default to `False` if gradient checkpointi...

[View in documentation](training_args.py_docs.md)

### `DistributedType`

Occurrences: 4

Context: ...te, PartialState     from accelerate.utils import DistributedType      from .trainer_pt_utils import AcceleratorCon...

[View in documentation](training_args.py_docs.md)

### `Enum`

Occurrences: 5

Context: ...s from datetime import timedelta from enum import Enum from functools import cached_property from typing...

[View in documentation](training_args.py_docs.md)

### `ExplicitEnum`

Occurrences: 2

Context: ...m .utils import (     ACCELERATE_MIN_VERSION,     ExplicitEnum,     is_accelerate_available,     is_sagemaker_dp...

[View in documentation](training_args.py_docs.md)

### `GaLore`

Occurrences: 6

Context: ...timizers such as AnyPrecisionAdamW, AdEMAMix, and GaLore.         group_by_length (`bool`, *optional*, def...

[View in documentation](training_args.py_docs.md)

### `HfArgumentParser`

Occurrences: 1

Context: ...e to the training loop     itself**.      Using [`HfArgumentParser`] we can turn this class into     [argparse](http...

[View in documentation](training_args.py_docs.md)

### `HfTrainerDeepSpeedConfig`

Occurrences: 2

Context: ...  from transformers.integrations.deepspeed import HfTrainerDeepSpeedConfig              # will be used later by the Trainer ...

[View in documentation](training_args.py_docs.md)

### `HubStrategy`

Occurrences: 7

Context: ... from .trainer_utils import (     FSDPOption,     HubStrategy,     IntervalStrategy,     SaveStrategy,     Sche...

[View in documentation](training_args.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](training_args.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ... is_accelerate_available():                 raise ImportError(                     f"Using the `Trainer` with `...

[View in documentation](training_args.py_docs.md)

### `IntervalStrategy`

Occurrences: 25

Context: ...ils import (     FSDPOption,     HubStrategy,     IntervalStrategy,     SaveStrategy,     SchedulerType, ) from .uti...

[View in documentation](training_args.py_docs.md)

### `IterableDataset`

Occurrences: 1

Context: ...ose                     underlying dataset is an `IterableDataset`, `False` otherwise.                 - even_batch...

[View in documentation](training_args.py_docs.md)

### `LayerNorm`

Occurrences: 3

Context: ...y (if not zero) to all layers except all bias and LayerNorm weights in [`AdamW`]             optimizer.      ...

[View in documentation](training_args.py_docs.md)

### `NeuronTrainer`

Occurrences: 2

Context: ...ure that you are performing the training with the NeuronTrainer from optimum[neuron], this "                 "wil...

[View in documentation](training_args.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...elerator_config, type):                     raise NotImplementedError(                         "Tried passing in a call...

[View in documentation](training_args.py_docs.md)

### `NotebookTrainingTracker`

Occurrences: 1

Context: ...le of metrics produced by             [`~notebook.NotebookTrainingTracker`] in Jupyter Notebooks. Will default to `True` if...

[View in documentation](training_args.py_docs.md)

### `OptimizerNames`

Occurrences: 8

Context: ...device])[0].split(":")[0]     return None   class OptimizerNames(ExplicitEnum):     """     Stores the acceptable ...

[View in documentation](training_args.py_docs.md)

### `ParallelMode`

Occurrences: 13

Context: ...d dist.is_initialized() and self.parallel_mode != ParallelMode.DISTRIBUTED:             logger.warning(         ...

[View in documentation](training_args.py_docs.md)

### `ParallelismConfig`

Occurrences: 4

Context: ..."):     from accelerate.parallelism_config import ParallelismConfig else:     ParallelismConfig = Any  if is_torch_xl...

[View in documentation](training_args.py_docs.md)

### `PartialState`

Occurrences: 11

Context: ...   from accelerate.state import AcceleratorState, PartialState     from accelerate.utils import DistributedType ...

[View in documentation](training_args.py_docs.md)

### `PeftModel`

Occurrences: 2

Context: ...nsformers `PreTrainedModel` and also             `PeftModel` from peft. The original paper used values in the...

[View in documentation](training_args.py_docs.md)

### `PreTrainedModel`

Occurrences: 2

Context: ...hub.com/neelsjain/NEFTune). Support transformers `PreTrainedModel` and also             `PeftModel` from peft. The ...

[View in documentation](training_args.py_docs.md)

### `ProcessGroupXla`

Occurrences: 2

Context: ...          if not isinstance(dist.group.WORLD, xbn.ProcessGroupXla):                 dist.init_process_group(backend...

[View in documentation](training_args.py_docs.md)

### `PyTorch`

Occurrences: 18

Context: ...ectures. The default value depends             on PyTorch's version default of `torch.backends.cuda.matmul....

[View in documentation](training_args.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ... DistributedType.DEEPSPEED:                 raise RuntimeError(                     "Tried to use an already con...

[View in documentation](training_args.py_docs.md)

### `SaveStrategy`

Occurrences: 8

Context: ...ption,     HubStrategy,     IntervalStrategy,     SaveStrategy,     SchedulerType, ) from .utils import (     AC...

[View in documentation](training_args.py_docs.md)

### `SchedulerType`

Occurrences: 12

Context: ...tegy,     IntervalStrategy,     SaveStrategy,     SchedulerType, ) from .utils import (     ACCELERATE_MIN_VERSIO...

[View in documentation](training_args.py_docs.md)

### `SeedableRandomSampler`

Occurrences: 1

Context: ...seedable random sampler ([`accelerate.data_loader.SeedableRandomSampler`]). Ensures                     training results ...

[View in documentation](training_args.py_docs.md)

### `TensorBoard`

Occurrences: 2

Context: ...2. Set env var `TENSORBOARD_LOGGING_DIR` instead. TensorBoard log directory."         },     )     logging_stra...

[View in documentation](training_args.py_docs.md)

### `TrainingArguments`

Occurrences: 30

Context: ... float(value)      return passed_value   # TODO: `TrainingArguments` users rely on it being fully mutable. In the fut...

[View in documentation](training_args.py_docs.md)

### `ValueError`

Occurrences: 28

Context: ...rch_empty_cache_steps > 0):                 raise ValueError(                     f"`torch_empty_cache_steps` ...

[View in documentation](training_args.py_docs.md)

### `XxxForQuestionAnswering`

Occurrences: 1

Context: ...          except if the model used is one of the `XxxForQuestionAnswering` in which case it will also include the          ...

[View in documentation](training_args.py_docs.md)

### `__post_init__`

Occurrences: 1

Context: ...ses `past_key_values`."         },     )      def __post_init__(self):         # Set default output_dir if not pr...

[View in documentation](training_args.py_docs.md)

### `__str__`

Occurrences: 2

Context: ...ARD_LOGGING_DIR` instead."             )      def __str__(self):         self_as_dict = asdict(self)       ...

[View in documentation](training_args.py_docs.md)

### `_convert_str_dict`

Occurrences: 3

Context: ...ayerwise"     STABLE_ADAMW = "stable_adamw"   def _convert_str_dict(passed_value: dict):     "Safely checks that a pa...

[View in documentation](training_args.py_docs.md)

### `_dict_dtype_to_str`

Occurrences: 3

Context: ...s)         )         return warmup_steps      def _dict_dtype_to_str(self, d: dict[str, Any]) -> None:         """    ...

[View in documentation](training_args.py_docs.md)

### `_no_sync_in_gradient_accumulation`

Occurrences: 1

Context: ... is_sagemaker_mp_enabled()      @property     def _no_sync_in_gradient_accumulation(self):         """         Whether or not to use ...

[View in documentation](training_args.py_docs.md)

### `_process_fsdp_args`

Occurrences: 2

Context: ... plugin here         self.fsdp_plugin_args = self._process_fsdp_args()          self.deepspeed_plugin = None         i...

[View in documentation](training_args.py_docs.md)

### `_setup_devices`

Occurrences: 3

Context: ...s=self.ddp_timeout)      @cached_property     def _setup_devices(self) -> "torch.device":         requires_backend...

[View in documentation](training_args.py_docs.md)

### `accelerate.parallelism_config`

Occurrences: 1

Context: ...g  if is_accelerate_available("1.10.1"):     from accelerate.parallelism_config import ParallelismConfig else:     ParallelismCon...

[View in documentation](training_args.py_docs.md)

### `accelerate.state`

Occurrences: 1

Context: ...d as dist  if is_accelerate_available():     from accelerate.state import AcceleratorState, PartialState     from ac...

[View in documentation](training_args.py_docs.md)

### `accelerate.utils`

Occurrences: 4

Context: ...te import AcceleratorState, PartialState     from accelerate.utils import DistributedType      from .trainer_pt_util...

[View in documentation](training_args.py_docs.md)

### `accelerate.utils.constants`

Occurrences: 1

Context: ...and not self.fsdp_config["xla"]:             from accelerate.utils.constants import (                 FSDP_AUTO_WRAP_POLICY,  ...

[View in documentation](training_args.py_docs.md)

### `accelerator_config`

Occurrences: 21

Context: ... will not be applied.             </Tip>          accelerator_config (`str`, `dict`, or `AcceleratorConfig`, *optional...

[View in documentation](training_args.py_docs.md)

### `accelerator_state_kwargs`

Occurrences: 15

Context: ... of `PartialState` to the end for clarity         accelerator_state_kwargs: dict[str, Any] = {"enabled": True, "use_configur...

[View in documentation](training_args.py_docs.md)

### `accumulation_steps`

Occurrences: 3

Context: ...: int = 500,         batch_size: int = 8,         accumulation_steps: Optional[int] = None,         delay: Optional[fl...

[View in documentation](training_args.py_docs.md)

### `activation_checkpointing`

Occurrences: 2

Context: ...     behaviour during training.                 - activation_checkpointing (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `adam_epsilon`

Occurrences: 3

Context: ...perparameter for the [`AdamW`] optimizer.         adam_epsilon (`float`, *optional*, defaults to 1e-8):         ...

[View in documentation](training_args.py_docs.md)

### `adamw_anyprecision`

Occurrences: 4

Context: ...ADAFACTOR = "adafactor"     ADAMW_ANYPRECISION = "adamw_anyprecision"     ADAMW_TORCH_4BIT = "adamw_torch_4bit"     AD...

[View in documentation](training_args.py_docs.md)

### `adamw_apex_fused`

Occurrences: 2

Context: ...= "adamw_torch_npu_fused"     ADAMW_APEX_FUSED = "adamw_apex_fused"     ADAFACTOR = "adafactor"     ADAMW_ANYPRECISI...

[View in documentation](training_args.py_docs.md)

### `adamw_torch`

Occurrences: 9

Context: ...fiers for optimizers.     """      ADAMW_TORCH = "adamw_torch"     ADAMW_TORCH_FUSED = "adamw_torch_fused"     ...

[View in documentation](training_args.py_docs.md)

### `adamw_torch_fused`

Occurrences: 5

Context: ...MW_TORCH = "adamw_torch"     ADAMW_TORCH_FUSED = "adamw_torch_fused"     ADAMW_TORCH_XLA = "adamw_torch_xla"     ADAM...

[View in documentation](training_args.py_docs.md)

### `adamw_torch_npu_fused`

Occurrences: 1

Context: ... = "adamw_torch_xla"     ADAMW_TORCH_NPU_FUSED = "adamw_torch_npu_fused"     ADAMW_APEX_FUSED = "adamw_apex_fused"     AD...

[View in documentation](training_args.py_docs.md)

### `adamw_torch_xla`

Occurrences: 1

Context: ...USED = "adamw_torch_fused"     ADAMW_TORCH_XLA = "adamw_torch_xla"     ADAMW_TORCH_NPU_FUSED = "adamw_torch_npu_fus...

[View in documentation](training_args.py_docs.md)

### `all_checkpoints`

Occurrences: 2

Context: ...m_checkpoint="last-checkpoint")`.             - `"all_checkpoints"`: like `"checkpoint"` but all checkpoints are pu...

[View in documentation](training_args.py_docs.md)

### `all_reduce`

Occurrences: 2

Context: ...erage tokens across devices. If enabled, will use all_reduce to synchronize             num_tokens_in_batch fo...

[View in documentation](training_args.py_docs.md)

### `always_push`

Occurrences: 3

Context: ...     private_repo: Optional[bool] = None,         always_push: bool = False,         revision: Optional[str] = ...

[View in documentation](training_args.py_docs.md)

### `apollo_adamw`

Occurrences: 2

Context: ...REE_SGD = "schedule_free_sgd"     APOLLO_ADAMW = "apollo_adamw"     APOLLO_ADAMW_LAYERWISE = "apollo_adamw_layer...

[View in documentation](training_args.py_docs.md)

### `apollo_adamw_layerwise`

Occurrences: 1

Context: ...MW = "apollo_adamw"     APOLLO_ADAMW_LAYERWISE = "apollo_adamw_layerwise"     STABLE_ADAMW = "stable_adamw"   def _convert...

[View in documentation](training_args.py_docs.md)

### `asdict`

Occurrences: 2

Context: ...import os import warnings from dataclasses import asdict, dataclass, field, fields from datetime import ti...

[View in documentation](training_args.py_docs.md)

### `attrs_as_str`

Occurrences: 2

Context: ...else v for k, v in self_as_dict.items()}          attrs_as_str = [f"{k}={v},\n" for k, v in sorted(self_as_dict....

[View in documentation](training_args.py_docs.md)

### `auto_find_batch_size`

Occurrences: 6

Context: ... as lists, with each batch kept separate.         auto_find_batch_size (`bool`, *optional*, defaults to `False`)        ...

[View in documentation](training_args.py_docs.md)

### `auto_wrap`

Occurrences: 3

Context: ...              `"shard_grad_op"`).             - `"auto_wrap"`: Automatically recursively wrap layers with FSD...

[View in documentation](training_args.py_docs.md)

### `auto_wrap_policy`

Occurrences: 2

Context: ....AUTO_WRAP:                     fsdp_plugin_args["auto_wrap_policy"] = FSDP_AUTO_WRAP_POLICY[0]                     ...

[View in documentation](training_args.py_docs.md)

### `average_tokens_across_devices`

Occurrences: 2

Context: ..., use the default kernel configurations.          average_tokens_across_devices (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](training_args.py_docs.md)

### `azure_ml`

Occurrences: 2

Context: ...he results and logs to. Supported platforms are `"azure_ml"`,             `"clearml"`, `"codecarbon"`, `"com...

[View in documentation](training_args.py_docs.md)

### `backward_post`

Occurrences: 1

Context: ...    gradient computation.                     - `"backward_post"` : This prefetches the next set of parameters af...

[View in documentation](training_args.py_docs.md)

### `backward_pre`

Occurrences: 1

Context: ...ons along the following:                      - `"backward_pre"` : Prefetches the next set of parameters before ...

[View in documentation](training_args.py_docs.md)

### `backward_prefetch`

Occurrences: 3

Context: ...ly when `fsdp` flag is passed).                 - backward_prefetch (`str`, *optional*)                     FSDP's ba...

[View in documentation](training_args.py_docs.md)

### `batch_eval_metrics`

Occurrences: 2

Context: ...et modules are `nn.Linear` modules only.          batch_eval_metrics (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `batch_size`

Occurrences: 11

Context: ...elf,         learning_rate: float = 5e-5,         batch_size: int = 8,         weight_decay: float = 0,       ...

[View in documentation](training_args.py_docs.md)

### `best_metric`

Occurrences: 1

Context: ...         - `"best"`: Save is done whenever a new `best_metric` is achieved.                  If `"epoch"` or `"...

[View in documentation](training_args.py_docs.md)

### `broadcast_buffers`

Occurrences: 2

Context: ...sing distributed training, the value of the flag `broadcast_buffers` passed to             `DistributedDataParallel`....

[View in documentation](training_args.py_docs.md)

### `bucket_cap_mb`

Occurrences: 2

Context: ...sing distributed training, the value of the flag `bucket_cap_mb` passed to `DistributedDataParallel`.         ddp...

[View in documentation](training_args.py_docs.md)

### `buffer_dtype`

Occurrences: 3

Context: ...fsdp_config["compute_dtype"])                 if "buffer_dtype" in self.xla_fsdp_config:                     sel...

[View in documentation](training_args.py_docs.md)

### `cached_property`

Occurrences: 2

Context: ...delta from enum import Enum from functools import cached_property from typing import Any, Optional, Union  from .de...

[View in documentation](training_args.py_docs.md)

### `check_device`

Occurrences: 1

Context: ...xla_model as xm  if is_torch_neuroncore_available(check_device=False):     # torchrun support     # https://gith...

[View in documentation](training_args.py_docs.md)

### `checkpoint.`

Occurrences: 1

Context: ...s `use_reentrant`. Will be passed to `torch.utils.checkpoint.checkpoint` through `model.gradient_checkpointing_...

[View in documentation](training_args.py_docs.md)

### `class`

Occurrences: 8

Context: ...ices([device])[0].split(":")[0]     return None   class OptimizerNames(ExplicitEnum):     """     Stores ...

[View in documentation](training_args.py_docs.md)

### `comet_ml`

Occurrences: 2

Context: ..._ml"`,             `"clearml"`, `"codecarbon"`, `"comet_ml"`, `"dagshub"`, `"dvclive"`, `"flyte"`, `"mlflow"...

[View in documentation](training_args.py_docs.md)

### `compute_dtype`

Occurrences: 3

Context: ...pe conversions for parameters                 if "compute_dtype" in self.xla_fsdp_config:                     sel...

[View in documentation](training_args.py_docs.md)

### `compute_metrics`

Occurrences: 4

Context: ...[]`):             Include additional data in the `compute_metrics` function if needed for metrics computation.     ...

[View in documentation](training_args.py_docs.md)

### `compute_result`

Occurrences: 1

Context: ...nction             that takes a boolean argument `compute_result`, which when passed `True`, will trigger the fina...

[View in documentation](training_args.py_docs.md)

### `contextlib`

Occurrences: 2

Context: ...ions and # limitations under the License.  import contextlib import json import math import os import warnings...

[View in documentation](training_args.py_docs.md)

### `cpu_offload`

Occurrences: 1

Context: ...on.OFFLOAD:                     fsdp_plugin_args["cpu_offload"] = True                 elif fsdp_option == FSDP...

[View in documentation](training_args.py_docs.md)

### `cpu_ram_efficient_loading`

Occurrences: 8

Context: ... all ranks after initialization                 - cpu_ram_efficient_loading (`bool`, *optional*, defaults to `False`)        ...

[View in documentation](training_args.py_docs.md)

### `cross_entropy`

Occurrences: 2

Context: ...typically             include: 'rope', 'swiglu', 'cross_entropy', 'fused_linear_cross_entropy', 'rms_norm', etc. ...

[View in documentation](training_args.py_docs.md)

### `data_loader`

Occurrences: 1

Context: ...use a fully seedable random sampler ([`accelerate.data_loader.SeedableRandomSampler`]). Ensures                ...

[View in documentation](training_args.py_docs.md)

### `data_seed`

Occurrences: 3

Context: ...has some randomly initialized parameters.         data_seed (`int`, *optional*):             Random seed to b...

[View in documentation](training_args.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...t json import math import os import warnings from dataclasses import asdict, dataclass, field, fields from date...

[View in documentation](training_args.py_docs.md)

### `dataloader_drop_last`

Occurrences: 3

Context: ..."`, `"mpi"`, `"ccl"`, `"gloo"`, `"hccl"`.         dataloader_drop_last (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `dataloader_num_workers`

Occurrences: 5

Context: ...rpreted as ratio of total training steps.         dataloader_num_workers (`int`, *optional*, defaults to 0):             N...

[View in documentation](training_args.py_docs.md)

### `dataloader_persistent_workers`

Occurrences: 3

Context: ...a loaders or not. Will default to `True`.         dataloader_persistent_workers (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `dataloader_pin_memory`

Occurrences: 4

Context: ... checkpointing is used, `True` otherwise.         dataloader_pin_memory (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](training_args.py_docs.md)

### `dataloader_prefetch_factor`

Occurrences: 5

Context: ...rease RAM usage. Will default to `False`.         dataloader_prefetch_factor (`int`, *optional*):             Number of batche...

[View in documentation](training_args.py_docs.md)

### `datetime`

Occurrences: 1

Context: ...sses import asdict, dataclass, field, fields from datetime import timedelta from enum import Enum from funct...

[View in documentation](training_args.py_docs.md)

### `ddp_backend`

Occurrences: 4

Context: ...      experimental API and it may change.         ddp_backend (`str`, *optional*):             The backend to u...

[View in documentation](training_args.py_docs.md)

### `ddp_broadcast_buffers`

Occurrences: 2

Context: ..._mb` passed to `DistributedDataParallel`.         ddp_broadcast_buffers (`bool`, *optional*):             When using dist...

[View in documentation](training_args.py_docs.md)

### `ddp_bucket_cap_mb`

Occurrences: 2

Context: ... checkpointing is used, `True` otherwise.         ddp_bucket_cap_mb (`int`, *optional*):             When using distr...

[View in documentation](training_args.py_docs.md)

### `ddp_find_unused_parameters`

Occurrences: 2

Context: ...            is to create private Spaces."         ddp_find_unused_parameters (`bool`, *optional*):             When using dist...

[View in documentation](training_args.py_docs.md)

### `ddp_timeout`

Occurrences: 5

Context: ...erformance, so only use it for debugging.         ddp_timeout (`int`, *optional*, defaults to 1800):           ...

[View in documentation](training_args.py_docs.md)

### `ddp_timeout_delta`

Occurrences: 1

Context: ...    return eval_batch_size      @property     def ddp_timeout_delta(self) -> timedelta:         """         The actua...

[View in documentation](training_args.py_docs.md)

### `debug_utils`

Occurrences: 2

Context: ...ty from typing import Any, Optional, Union  from .debug_utils import DebugOption from .trainer_utils import (  ...

[View in documentation](training_args.py_docs.md)

### `deepspeed_plugin`

Occurrences: 5

Context: ...in_args = self._process_fsdp_args()          self.deepspeed_plugin = None         if self.deepspeed:             # -...

[View in documentation](training_args.py_docs.md)

### `default_auto_wrap_policy`

Occurrences: 1

Context: ...atically recursively wrap layers with FSDP using `default_auto_wrap_policy`.         fsdp_config (`str` or `dict`, *optional...

[View in documentation](training_args.py_docs.md)

### `default_factory`

Occurrences: 1

Context: ...  include_for_metrics: list[str] = field(         default_factory=list,         metadata={             "help": "Lis...

[View in documentation](training_args.py_docs.md)

### `default_optim`

Occurrences: 3

Context: ...ply (zero means no label smoothing)."}     )      default_optim = "adamw_torch"     if is_torch_available():     ...

[View in documentation](training_args.py_docs.md)

### `device`

Occurrences: 59

Context: ... val     return default   def get_xla_device_type(device: "torch.device") -> Optional[str]:     """     Re...

[View in documentation](training_args.py_docs.md)

### `device_count`

Occurrences: 1

Context: ...t value.                 self._n_gpu = torch.cuda.device_count()                 if device.type == "cuda":      ...

[View in documentation](training_args.py_docs.md)

### `device_str`

Occurrences: 2

Context: ...d not self.fp16 or self.bf16:                     device_str = "MUSA" if is_torch_musa_available() else "CUDA"...

[View in documentation](training_args.py_docs.md)

### `disable_tqdm`

Occurrences: 4

Context: ...   [swanlab](https://swanlab.cn) logging.         disable_tqdm (`bool`, *optional*):             Whether or not ...

[View in documentation](training_args.py_docs.md)

### `dispatch_batches`

Occurrences: 1

Context: ...ied by the number of processes.                 - dispatch_batches (`bool`, *optional*):                     If set ...

[View in documentation](training_args.py_docs.md)

### `distributed_state`

Occurrences: 18

Context: ...re's issues here (which it will)             self.distributed_state = PartialState(cpu=self.use_cpu)             if s...

[View in documentation](training_args.py_docs.md)

### `distributed_type`

Occurrences: 3

Context: ...     if self.deepspeed and self.distributed_state.distributed_type != DistributedType.DEEPSPEED:                 rai...

[View in documentation](training_args.py_docs.md)

### `do_eval`

Occurrences: 6

Context: ...ers/tree/main/examples) for more details.         do_eval (`bool`, *optional*):             Whether to run ...

[View in documentation](training_args.py_docs.md)

### `do_predict`

Occurrences: 4

Context: ...ers/tree/main/examples) for more details.         do_predict (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `do_train`

Occurrences: 4

Context: ...dictions and checkpoints will be written.         do_train (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `dp_rank`

Occurrences: 1

Context: ...is_sagemaker_mp_enabled():             return smp.dp_rank() if not smp.state.cfg.prescaled_batch else smp.r...

[View in documentation](training_args.py_docs.md)

### `dp_size`

Occurrences: 1

Context: ...is_sagemaker_mp_enabled():             return smp.dp_size() if not smp.state.cfg.prescaled_batch else smp.r...

[View in documentation](training_args.py_docs.md)

### `drop_last`

Occurrences: 3

Context: ...nt = 8,         eval_batch_size: int = 8,         drop_last: bool = False,         num_workers: int = 0,     ...

[View in documentation](training_args.py_docs.md)

### `ds_config`

Occurrences: 2

Context: ...of DeepSpeed json config file (e.g.,             `ds_config.json`) or an already loaded json file as a `dict`...

[View in documentation](training_args.py_docs.md)

### `empty_cache`

Occurrences: 2

Context: ...r of steps to wait before calling `torch.<device>.empty_cache()`. If left unset or set to None, cache will not ...

[View in documentation](training_args.py_docs.md)

### `enable_full_determinism`

Occurrences: 2

Context: ...l*, defaults to `False`)             If `True`, [`enable_full_determinism`] is called instead of [`set_seed`] to ensure rep...

[View in documentation](training_args.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...lso include the             `["start_positions", "end_positions"]` keys.              You should only specify `la...

[View in documentation](training_args.py_docs.md)

### `enum`

Occurrences: 1

Context: ...field, fields from datetime import timedelta from enum import Enum from functools import cached_property...

[View in documentation](training_args.py_docs.md)

### `env_keys`

Occurrences: 3

Context: ...rch as smp      smp.init()   def get_int_from_env(env_keys, default):     """Returns the first positive env ...

[View in documentation](training_args.py_docs.md)

### `error_message`

Occurrences: 3

Context: ...  # added for tpu support                         error_message = "Your setup doesn't support bf16/gpu."         ...

[View in documentation](training_args.py_docs.md)

### `eval_accumulation_steps`

Occurrences: 3

Context: ...` training examples.              </Tip>          eval_accumulation_steps (`int`, *optional*):             Number of predic...

[View in documentation](training_args.py_docs.md)

### `eval_batch_size`

Occurrences: 8

Context: ...   return train_batch_size      @property     def eval_batch_size(self) -> int:         """         The actual batc...

[View in documentation](training_args.py_docs.md)

### `eval_delay`

Occurrences: 3

Context: ...er but             requires more memory).         eval_delay (`float`, *optional*):             Number of epoc...

[View in documentation](training_args.py_docs.md)

### `eval_do_concat_batches`

Occurrences: 2

Context: ...d for calculating loss dependent metrics.         eval_do_concat_batches (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](training_args.py_docs.md)

### `eval_on_start`

Occurrences: 2

Context: ...'ve accumulated over the evaluation set.          eval_on_start (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `eval_steps`

Occurrences: 27

Context: ...`"steps"`: Evaluation is done (and logged) every `eval_steps`.                 - `"epoch"`: Evaluation is done...

[View in documentation](training_args.py_docs.md)

### `eval_strategy`

Occurrences: 21

Context: ... validation set or not. Will be set to `True` if `eval_strategy` is             different from `"no"`. This argum...

[View in documentation](training_args.py_docs.md)

### `eval_use_gather_object`

Occurrences: 2

Context: ...re the validation steps works correctly.          eval_use_gather_object (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `even_batches`

Occurrences: 1

Context: ...bleDataset`, `False` otherwise.                 - even_batches (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](training_args.py_docs.md)

### `every_save`

Occurrences: 8

Context: ...er_utils.HubStrategy`], *optional*, defaults to `"every_save"`):             Defines the scope of what is push...

[View in documentation](training_args.py_docs.md)

### `find_unused_parameters`

Occurrences: 2

Context: ...sing distributed training, the value of the flag `find_unused_parameters` passed to             `DistributedDataParallel`....

[View in documentation](training_args.py_docs.md)

### `first_step`

Occurrences: 3

Context: ...= "none",         level: str = "passive",         first_step: bool = False,         nan_inf_filter: bool = Fal...

[View in documentation](training_args.py_docs.md)

### `forward_prefetch`

Occurrences: 3

Context: ...rameter's gradient computation.                 - forward_prefetch (`bool`, *optional*, defaults to `False`)        ...

[View in documentation](training_args.py_docs.md)

### `from_json_file`

Occurrences: 1

Context: ...      self.accelerator_config = AcceleratorConfig.from_json_file(self.accelerator_config)             if self.acce...

[View in documentation](training_args.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...e.             You can only load the model using `from_pretrained` with this option set to `True`.         restore_...

[View in documentation](training_args.py_docs.md)

### `fsdp_config`

Occurrences: 47

Context: ...th FSDP using `default_auto_wrap_policy`.         fsdp_config (`str` or `dict`, *optional*):             Config...

[View in documentation](training_args.py_docs.md)

### `fsdp_min_num_params`

Occurrences: 1

Context: ...g policy is specified through                     fsdp_min_num_params or fsdp_transformer_layer_cls_to_wrap.         de...

[View in documentation](training_args.py_docs.md)

### `fsdp_option`

Occurrences: 5

Context: ...            fsdp_plugin_args = {}             for fsdp_option in self.fsdp:                 if fsdp_option.uppe...

[View in documentation](training_args.py_docs.md)

### `fsdp_plugin_args`

Occurrences: 17

Context: ...s None:             self.debug = []          self.fsdp_plugin_args = None         # we can't save the plugin due to ...

[View in documentation](training_args.py_docs.md)

### `fsdp_transformer_layer_cls_to_wrap`

Occurrences: 1

Context: ...hrough                     fsdp_min_num_params or fsdp_transformer_layer_cls_to_wrap.         deepspeed (`str` or `dict`, *optional*):...

[View in documentation](training_args.py_docs.md)

### `fsdp_version`

Occurrences: 3

Context: ...List of config and its options:                 - fsdp_version (`int`, *optional*, defaults to `1`):            ...

[View in documentation](training_args.py_docs.md)

### `full_determinism`

Occurrences: 2

Context: ...o be installed (`pip install accelerate`)         full_determinism (`bool`, *optional*, defaults to `False`)        ...

[View in documentation](training_args.py_docs.md)

### `full_shard`

Occurrences: 10

Context: ... of options along the following:              - `"full_shard"`: Shard parameters, gradients and optimizer stat...

[View in documentation](training_args.py_docs.md)

### `functools`

Occurrences: 1

Context: ...etime import timedelta from enum import Enum from functools import cached_property from typing import Any, Op...

[View in documentation](training_args.py_docs.md)

### `fused_linear_cross_entropy`

Occurrences: 2

Context: ...     include: 'rope', 'swiglu', 'cross_entropy', 'fused_linear_cross_entropy', 'rms_norm', etc. If `None`, use the default ker...

[View in documentation](training_args.py_docs.md)

### `galore_adafactor`

Occurrences: 2

Context: ...BIT = "galore_adamw_8bit"     GALORE_ADAFACTOR = "galore_adafactor"     GALORE_ADAMW_LAYERWISE = "galore_adamw_layer...

[View in documentation](training_args.py_docs.md)

### `galore_adafactor_layerwise`

Occurrences: 1

Context: ...8bit_layerwise"     GALORE_ADAFACTOR_LAYERWISE = "galore_adafactor_layerwise"     LOMO = "lomo"     ADALOMO = "adalomo"     GR...

[View in documentation](training_args.py_docs.md)

### `galore_adamw`

Occurrences: 2

Context: ...P_32BIT = "rmsprop_bnb_32bit"     GALORE_ADAMW = "galore_adamw"     GALORE_ADAMW_8BIT = "galore_adamw_8bit"     ...

[View in documentation](training_args.py_docs.md)

### `galore_adamw_layerwise`

Occurrences: 1

Context: ... "galore_adafactor"     GALORE_ADAMW_LAYERWISE = "galore_adamw_layerwise"     GALORE_ADAMW_8BIT_LAYERWISE = "galore_adamw_...

[View in documentation](training_args.py_docs.md)

### `get_available_reporting_integrations`

Occurrences: 2

Context: ...lar import.             from .integrations import get_available_reporting_integrations              self.report_to = get_available_repor...

[View in documentation](training_args.py_docs.md)

### `get_int_from_env`

Occurrences: 1

Context: ....modelparallel.torch as smp      smp.init()   def get_int_from_env(env_keys, default):     """Returns the first posi...

[View in documentation](training_args.py_docs.md)

### `get_log_levels_dict`

Occurrences: 1

Context: ...logging.get_logger(__name__) log_levels = logging.get_log_levels_dict().copy() trainer_log_levels = dict(**log_levels, ...

[View in documentation](training_args.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt is_optimum_neuron_available   logger = logging.get_logger(__name__) log_levels = logging.get_log_levels_dic...

[View in documentation](training_args.py_docs.md)

### `get_process_log_level`

Occurrences: 1

Context: ...          return self.process_index == 0      def get_process_log_level(self):         """         Returns the log level ...

[View in documentation](training_args.py_docs.md)

### `get_verbosity`

Occurrences: 2

Context: ...l_replica]          log_level_main_node = logging.get_verbosity() if log_level == -1 else log_level         log_l...

[View in documentation](training_args.py_docs.md)

### `get_warmup_steps`

Occurrences: 1

Context: ...arrier()         else:             yield      def get_warmup_steps(self, num_training_steps: int):         """      ...

[View in documentation](training_args.py_docs.md)

### `get_xla_device_type`

Occurrences: 1

Context: ...:             return val     return default   def get_xla_device_type(device: "torch.device") -> Optional[str]:     """...

[View in documentation](training_args.py_docs.md)

### `global_step`

Occurrences: 3

Context: ...o `False`):             Whether to log the first `global_step` or not.         logging_steps (`int` or `float`,...

[View in documentation](training_args.py_docs.md)

### `gradient_accumulation_steps`

Occurrences: 8

Context: ...vice accelerator core/CPU for evaluation.         gradient_accumulation_steps (`int`, *optional*, defaults to 1):             N...

[View in documentation](training_args.py_docs.md)

### `gradient_checkpointing`

Occurrences: 8

Context: ...e a branch name, a tag, or a commit hash.         gradient_checkpointing (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `gradient_checkpointing_enable`

Occurrences: 2

Context: ...          Key word arguments to be passed to the `gradient_checkpointing_enable` method.         include_for_metrics (`list[str]`...

[View in documentation](training_args.py_docs.md)

### `gradient_checkpointing_kwargs`

Occurrences: 3

Context: ...y at the expense of slower backward pass.         gradient_checkpointing_kwargs (`dict`, *optional*, defaults to `None`):        ...

[View in documentation](training_args.py_docs.md)

### `greater_is_better`

Occurrences: 5

Context: ...ation loss).              If you set this value, `greater_is_better` will default to `True` unless the name ends with...

[View in documentation](training_args.py_docs.md)

### `group_by_length`

Occurrences: 3

Context: ... AnyPrecisionAdamW, AdEMAMix, and GaLore.         group_by_length (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `hf_deepspeed_config`

Occurrences: 3

Context: ...relies on it not to be modified)             self.hf_deepspeed_config = HfTrainerDeepSpeedConfig(self.deepspeed)       ...

[View in documentation](training_args.py_docs.md)

### `hf_ds_config`

Occurrences: 1

Context: ...          self.deepspeed_plugin = DeepSpeedPlugin(hf_ds_config=self.hf_deepspeed_config)         elif strtobool(...

[View in documentation](training_args.py_docs.md)

### `hpu_backend`

Occurrences: 1

Context: ...():                 self.torch_compile_backend = "hpu_backend"             else:                 self.torch_com...

[View in documentation](training_args.py_docs.md)

### `hub_always_push`

Occurrences: 3

Context: ... determines whether the Space is private.         hub_always_push (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `hub_model_id`

Occurrences: 5

Context: ...it directory synced with the repo (determined by `hub_model_id`) and the content             will be pushed each...

[View in documentation](training_args.py_docs.md)

### `hub_private_repo`

Occurrences: 5

Context: ...te that this Space will be public unless you set `hub_private_repo=True` or your organization's default             ...

[View in documentation](training_args.py_docs.md)

### `hub_revision`

Occurrences: 3

Context: ...t when the previous push is not finished.         hub_revision (`str`, *optional*):             The revision to ...

[View in documentation](training_args.py_docs.md)

### `hub_strategy`

Occurrences: 5

Context: ...Will default to the name of `output_dir`.         hub_strategy (`str` or [`~trainer_utils.HubStrategy`], *option...

[View in documentation](training_args.py_docs.md)

### `hub_token`

Occurrences: 3

Context: ...der per folder in your final repository)          hub_token (`str`, *optional*):             The token to use...

[View in documentation](training_args.py_docs.md)

### `hybrid_shard`

Occurrences: 1

Context: ...d optimizer states and gradients.             - `"hybrid_shard"`: Apply `FULL_SHARD` within a node, and replicat...

[View in documentation](training_args.py_docs.md)

### `ignore_data_skip`

Occurrences: 6

Context: ... or set to a value that ends in `"loss"`.         ignore_data_skip (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ... from .utils.generic import strtobool from .utils.import_utils import is_optimum_neuron_available   logger = log...

[View in documentation](training_args.py_docs.md)

### `include_for_metrics`

Occurrences: 3

Context: ...e `gradient_checkpointing_enable` method.         include_for_metrics (`list[str]`, *optional*, defaults to `[]`):     ...

[View in documentation](training_args.py_docs.md)

### `include_num_input_tokens_seen`

Occurrences: 5

Context: ...and subject to change in future releases.         include_num_input_tokens_seen (`Optional[Union[str, bool]]`, *optional*, defaul...

[View in documentation](training_args.py_docs.md)

### `init_process_group`

Occurrences: 4

Context: ...WORLD, xbn.ProcessGroupXla):                 dist.init_process_group(backend="xla")                 if not isinstance(...

[View in documentation](training_args.py_docs.md)

### `instantiator`

Occurrences: 1

Context: ...     # Check that a user didn't pass in the class instantiator                 # such as `accelerator_config = A...

[View in documentation](training_args.py_docs.md)

### `into`

Occurrences: 8

Context: ...Using [`HfArgumentParser`] we can turn this class into     [argparse](https://docs.python.org/3/library/...

[View in documentation](training_args.py_docs.md)

### `is_accelerate_available`

Occurrences: 8

Context: ...    ACCELERATE_MIN_VERSION,     ExplicitEnum,     is_accelerate_available,     is_sagemaker_dp_enabled,     is_sagemaker_mp...

[View in documentation](training_args.py_docs.md)

### `is_available`

Occurrences: 2

Context: ...e = self.distributed_state.device         if dist.is_available() and dist.is_initialized() and self.parallel_mod...

[View in documentation](training_args.py_docs.md)

### `is_initialized`

Occurrences: 1

Context: ...te.device         if dist.is_available() and dist.is_initialized() and self.parallel_mode != ParallelMode.DISTRIBU...

[View in documentation](training_args.py_docs.md)

### `is_local_main_process`

Occurrences: 1

Context: ...ss = (                     self.distributed_state.is_local_main_process if local else self.distributed_state.is_main_proc...

[View in documentation](training_args.py_docs.md)

### `is_main_process`

Occurrences: 5

Context: ...lf.distributed_state is not None:                 is_main_process = (                     self.distributed_state.is...

[View in documentation](training_args.py_docs.md)

### `is_optimum_neuron_available`

Occurrences: 2

Context: ... import strtobool from .utils.import_utils import is_optimum_neuron_available   logger = logging.get_logger(__name__) log_level...

[View in documentation](training_args.py_docs.md)

### `is_sagemaker_dp_enabled`

Occurrences: 5

Context: ...   ExplicitEnum,     is_accelerate_available,     is_sagemaker_dp_enabled,     is_sagemaker_mp_enabled,     is_torch_availa...

[View in documentation](training_args.py_docs.md)

### `is_sagemaker_mp_enabled`

Occurrences: 15

Context: ...erate_available,     is_sagemaker_dp_enabled,     is_sagemaker_mp_enabled,     is_torch_available,     is_torch_bf16_gpu_av...

[View in documentation](training_args.py_docs.md)

### `is_torch_available`

Occurrences: 10

Context: ...aker_dp_enabled,     is_sagemaker_mp_enabled,     is_torch_available,     is_torch_bf16_gpu_available,     is_torch_cu...

[View in documentation](training_args.py_docs.md)

### `is_torch_cuda_available`

Occurrences: 2

Context: ...h_available,     is_torch_bf16_gpu_available,     is_torch_cuda_available,     is_torch_hpu_available,     is_torch_mlu_ava...

[View in documentation](training_args.py_docs.md)

### `is_torch_greater_or_equal_than_2_8`

Occurrences: 2

Context: ...h_available():         from .pytorch_utils import is_torch_greater_or_equal_than_2_8          if is_torch_greater_or_equal_than_2_8:  ...

[View in documentation](training_args.py_docs.md)

### `is_torch_hpu_available`

Occurrences: 3

Context: ...6_gpu_available,     is_torch_cuda_available,     is_torch_hpu_available,     is_torch_mlu_available,     is_torch_mps_ava...

[View in documentation](training_args.py_docs.md)

### `is_torch_mlu_available`

Occurrences: 2

Context: ...h_cuda_available,     is_torch_hpu_available,     is_torch_mlu_available,     is_torch_mps_available,     is_torch_musa_av...

[View in documentation](training_args.py_docs.md)

### `is_torch_mps_available`

Occurrences: 2

Context: ...ch_hpu_available,     is_torch_mlu_available,     is_torch_mps_available,     is_torch_musa_available,     is_torch_neuron...

[View in documentation](training_args.py_docs.md)

### `is_torch_musa_available`

Occurrences: 6

Context: ...ch_mlu_available,     is_torch_mps_available,     is_torch_musa_available,     is_torch_neuroncore_available,     is_torch_...

[View in documentation](training_args.py_docs.md)

### `is_torch_neuroncore_available`

Occurrences: 3

Context: ...h_mps_available,     is_torch_musa_available,     is_torch_neuroncore_available,     is_torch_npu_available,     is_torch_tf32_av...

[View in documentation](training_args.py_docs.md)

### `is_torch_npu_available`

Occurrences: 2

Context: ...available,     is_torch_neuroncore_available,     is_torch_npu_available,     is_torch_tf32_available,     is_torch_xla_av...

[View in documentation](training_args.py_docs.md)

### `is_torch_xla_available`

Occurrences: 9

Context: ...h_npu_available,     is_torch_tf32_available,     is_torch_xla_available,     is_torch_xpu_available,     logging,     req...

[View in documentation](training_args.py_docs.md)

### `is_torch_xpu_available`

Occurrences: 2

Context: ...h_tf32_available,     is_torch_xla_available,     is_torch_xpu_available,     logging,     requires_backends, ) from .util...

[View in documentation](training_args.py_docs.md)

### `json`

Occurrences: 23

Context: ...ions under the License.  import contextlib import json import math import os import warnings from datacl...

[View in documentation](training_args.py_docs.md)

### `label_names`

Occurrences: 3

Context: ...lumns unused by the model forward method.         label_names (`list[str]`, *optional*):             The list o...

[View in documentation](training_args.py_docs.md)

### `label_smoothing_factor`

Occurrences: 5

Context: ...raining run. Requires Accelerate `1.10.1`         label_smoothing_factor (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](training_args.py_docs.md)

### `learning_rate`

Occurrences: 16

Context: ...rmers/issues/31372).              </Tip>          learning_rate (`float`, *optional*, defaults to 5e-5):         ...

[View in documentation](training_args.py_docs.md)

### `length_column_name`

Occurrences: 2

Context: ... Only useful if applying dynamic padding.         length_column_name (`str`, *optional*, defaults to `"length"`):     ...

[View in documentation](training_args.py_docs.md)

### `liger_kernel_config`

Occurrences: 2

Context: ...lama, mistral, mixtral and gemma models.          liger_kernel_config (`Optional[dict]`, *optional*):             Confi...

[View in documentation](training_args.py_docs.md)

### `limit_all_gathers`

Occurrences: 2

Context: ...                  forward pass.                 - limit_all_gathers (`bool`, *optional*, defaults to `False`)        ...

[View in documentation](training_args.py_docs.md)

### `load_best_model_at_end`

Occurrences: 18

Context: ...er checkpoints in             `output_dir`. When `load_best_model_at_end` is enabled, the "best" checkpoint according to  ...

[View in documentation](training_args.py_docs.md)

### `loaded_dict`

Occurrences: 4

Context: ...and passed_value.startswith("{"):                 loaded_dict = json.loads(passed_value)                 # Conv...

[View in documentation](training_args.py_docs.md)

### `local_process_index`

Occurrences: 5

Context: ...To get the local rank, prefer using the property `local_process_index`"         },     )     ddp_backend: Optional[str]...

[View in documentation](training_args.py_docs.md)

### `local_rank`

Occurrences: 4

Context: ...t may change."             )         },     )     local_rank: int = field(         default=-1,         metadat...

[View in documentation](training_args.py_docs.md)

### `log_level`

Occurrences: 13

Context: ... linear warmup from 0 to `learning_rate`.         log_level (`str`, *optional*, defaults to `passive`):      ...

[View in documentation](training_args.py_docs.md)

### `log_level_main_node`

Occurrences: 2

Context: ...ainer_log_levels[self.log_level_replica]          log_level_main_node = logging.get_verbosity() if log_level == -1 else...

[View in documentation](training_args.py_docs.md)

### `log_level_replica`

Occurrences: 8

Context: ...y (which will be `"warning"` by default).         log_level_replica (`str`, *optional*, defaults to `"warning"`):    ...

[View in documentation](training_args.py_docs.md)

### `log_level_replica_node`

Occurrences: 2

Context: ...osity() if log_level == -1 else log_level         log_level_replica_node = logging.get_verbosity() if log_level_replica ==...

[View in documentation](training_args.py_docs.md)

### `log_levels`

Occurrences: 2

Context: ...available   logger = logging.get_logger(__name__) log_levels = logging.get_log_levels_dict().copy() trainer_lo...

[View in documentation](training_args.py_docs.md)

### `log_on_each_node`

Occurrences: 4

Context: ...on replicas. Same choices as `log_level`"         log_on_each_node (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](training_args.py_docs.md)

### `logging_dir`

Occurrences: 3

Context: ...      " node."             )         },     )     logging_dir: Optional[str] = field(         default=None,    ...

[View in documentation](training_args.py_docs.md)

### `logging_first_step`

Occurrences: 3

Context: ...: Logging is done every `logging_steps`.          logging_first_step (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `logging_nan_inf_filter`

Occurrences: 4

Context: ...rpreted as ratio of total training steps.         logging_nan_inf_filter (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](training_args.py_docs.md)

### `logging_steps`

Occurrences: 23

Context: ...              - `"steps"`: Logging is done every `logging_steps`.          logging_first_step (`bool`, *optional*...

[View in documentation](training_args.py_docs.md)

### `logging_strategy`

Occurrences: 11

Context: ...de, or only on the main             node.         logging_strategy (`str` or [`~trainer_utils.IntervalStrategy`], *o...

[View in documentation](training_args.py_docs.md)

### `loss_only`

Occurrences: 6

Context: ...e,         delay: Optional[float] = None,         loss_only: bool = False,     ):         """         A metho...

[View in documentation](training_args.py_docs.md)

### `lr_scheduler`

Occurrences: 2

Context: ... `None`):             The extra arguments for the lr_scheduler. See the documentation of each scheduler for poss...

[View in documentation](training_args.py_docs.md)

### `lr_scheduler_kwargs`

Occurrences: 3

Context: ...`SchedulerType`] for all possible values.         lr_scheduler_kwargs (`dict` or `str`, *optional*, defaults to `None`)...

[View in documentation](training_args.py_docs.md)

### `lr_scheduler_type`

Occurrences: 10

Context: ...until             `max_steps` is reached.         lr_scheduler_type (`str` or [`SchedulerType`], *optional*, defaults...

[View in documentation](training_args.py_docs.md)

### `main_classes`

Occurrences: 2

Context: ..._limit`](https://huggingface.co/docs/transformers/main_classes/trainer#transformers.TrainingArguments.save_total...

[View in documentation](training_args.py_docs.md)

### `main_process_desc`

Occurrences: 3

Context: ..._available() and self.world_size > 1:             main_process_desc = "main local process" if local else "main proces...

[View in documentation](training_args.py_docs.md)

### `main_process_first`

Occurrences: 1

Context: ...        )      @contextlib.contextmanager     def main_process_first(self, local=True, desc="work"):         """      ...

[View in documentation](training_args.py_docs.md)

### `math`

Occurrences: 2

Context: ...he License.  import contextlib import json import math import os import warnings from dataclasses import...

[View in documentation](training_args.py_docs.md)

### `max_grad_norm`

Occurrences: 2

Context: ...perparameter for the [`AdamW`] optimizer.         max_grad_norm (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](training_args.py_docs.md)

### `max_steps`

Occurrences: 13

Context: ...the last epoch before stopping training).         max_steps (`int`, *optional*, defaults to -1):             ...

[View in documentation](training_args.py_docs.md)

### `metric_for_best_model`

Occurrences: 12

Context: ..., the "best" checkpoint according to             `metric_for_best_model` will always be retained in addition to the most ...

[View in documentation](training_args.py_docs.md)

### `min_num_params`

Occurrences: 10

Context: ... of FSDP to use. Defaults to 1.                 - min_num_params (`int`, *optional*, defaults to `0`):            ...

[View in documentation](training_args.py_docs.md)

### `mixed_precision`

Occurrences: 4

Context: ... deepspeed mixed precison afterwards         self.mixed_precision = os.environ.get("ACCELERATE_MIXED_PRECISION", "n...

[View in documentation](training_args.py_docs.md)

### `model_id`

Occurrences: 4

Context: ...f      def set_push_to_hub(         self,         model_id: str,         strategy: Union[str, HubStrategy] =...

[View in documentation](training_args.py_docs.md)

### `model_init`

Occurrences: 2

Context: ...ility across runs, use the             [`~Trainer.model_init`] function to instantiate the model if it has som...

[View in documentation](training_args.py_docs.md)

### `model_init_kwargs`

Occurrences: 1

Context: ...uantization_config if passed             if k == "model_init_kwargs" and isinstance(v, dict) and "quantization_config...

[View in documentation](training_args.py_docs.md)

### `n_gpu`

Occurrences: 5

Context: ... = self.per_device_train_batch_size * max(1, self.n_gpu)         return train_batch_size      @property  ...

[View in documentation](training_args.py_docs.md)

### `names`

Occurrences: 6

Context: ...the files will be saved with             the same names for each node.         save_only_model (`bool`, *...

[View in documentation](training_args.py_docs.md)

### `nan_inf_filter`

Occurrences: 4

Context: ...ssive",         first_step: bool = False,         nan_inf_filter: bool = False,         on_each_node: bool = False...

[View in documentation](training_args.py_docs.md)

### `neftune_noise_alpha`

Occurrences: 2

Context: ...ing as gather operations must be called.          neftune_noise_alpha (`Optional[float]`):             If not `None`, t...

[View in documentation](training_args.py_docs.md)

### `no_shard`

Occurrences: 1

Context: ...ption should be `full_shard`, `shard_grad_op` or `no_shard` and you can add"                 " CPU-offload t...

[View in documentation](training_args.py_docs.md)

### `no_sync`

Occurrences: 1

Context: ...(self):         """         Whether or not to use no_sync for the gradients when doing gradient accumulatio...

[View in documentation](training_args.py_docs.md)

### `non_padding`

Occurrences: 2

Context: ...ber of input tokens seen. Must be one of ["all", "non_padding", "no"] or a boolean value which map to "all" or ...

[View in documentation](training_args.py_docs.md)

### `not_distributed`

Occurrences: 1

Context: ..._PARALLEL = "not_parallel"     NOT_DISTRIBUTED = "not_distributed"     DISTRIBUTED = "distributed"     SAGEMAKER_MO...

[View in documentation](training_args.py_docs.md)

### `not_parallel`

Occurrences: 1

Context: ...s   class ParallelMode(Enum):     NOT_PARALLEL = "not_parallel"     NOT_DISTRIBUTED = "not_distributed"     DIST...

[View in documentation](training_args.py_docs.md)

### `num_cycles`

Occurrences: 1

Context: ... "Extra parameters for the lr_scheduler such as {'num_cycles': 1} for the cosine with hard restarts."         ...

[View in documentation](training_args.py_docs.md)

### `num_epochs`

Occurrences: 5

Context: ...int = 8,         weight_decay: float = 0,         num_epochs: float = 3,         max_steps: int = -1,         ...

[View in documentation](training_args.py_docs.md)

### `num_labels`

Occurrences: 2

Context: ...changed from 0s and 1s to `label_smoothing_factor/num_labels` and `1 - label_smoothing_factor +             la...

[View in documentation](training_args.py_docs.md)

### `num_processes`

Occurrences: 2

Context: ...t be a                     round multiple of the `num_processes` you are using. If `False`, actual batch size use...

[View in documentation](training_args.py_docs.md)

### `num_tokens_in_batch`

Occurrences: 2

Context: ...d, will use all_reduce to synchronize             num_tokens_in_batch for precise loss calculation. Reference:         ...

[View in documentation](training_args.py_docs.md)

### `num_train_epochs`

Occurrences: 9

Context: ...um gradient norm (for gradient clipping).         num_train_epochs(`float`, *optional*, defaults to 3.0):           ...

[View in documentation](training_args.py_docs.md)

### `num_training_steps`

Occurrences: 2

Context: ...            yield      def get_warmup_steps(self, num_training_steps: int):         """         Get number of steps us...

[View in documentation](training_args.py_docs.md)

### `num_workers`

Occurrences: 6

Context: ...             2 means there will be a total of 2 * num_workers batches prefetched across all workers.         sk...

[View in documentation](training_args.py_docs.md)

### `number_of_devices`

Occurrences: 1

Context: ...ed as:             `per_device_train_batch_size * number_of_devices` in multi-GPU or distributed setups.         per_...

[View in documentation](training_args.py_docs.md)

### `on_each_node`

Occurrences: 6

Context: ...       total_limit: Optional[int] = None,         on_each_node: bool = False,     ):         """         A metho...

[View in documentation](training_args.py_docs.md)

### `optim_args`

Occurrences: 3

Context: ...           for a full list of optimizers.         optim_args (`str`, *optional*):             Optional argumen...

[View in documentation](training_args.py_docs.md)

### `optim_target_modules`

Occurrences: 2

Context: ...per used values in the range [5.0, 15.0].         optim_target_modules (`Union[str, list[str]]`, *optional*):           ...

[View in documentation](training_args.py_docs.md)

### `optimum`

Occurrences: 3

Context: ...rforming the training with the NeuronTrainer from optimum[neuron], this "                 "will fail otherw...

[View in documentation](training_args.py_docs.md)

### `organization_name`

Occurrences: 2

Context: ...ganization you are a member of with             `"organization_name/model"`. Will default to `user_name/output_dir_na...

[View in documentation](training_args.py_docs.md)

### `output_dir`

Occurrences: 20

Context: ...on the     command line.      Parameters:         output_dir (`str`, *optional*, defaults to `"trainer_output"...

[View in documentation](training_args.py_docs.md)

### `output_dir_name`

Occurrences: 2

Context: ...nization_name/model"`. Will default to `user_name/output_dir_name` with *output_dir_name* being the             nam...

[View in documentation](training_args.py_docs.md)

### `parallel_mode`

Occurrences: 3

Context: ...is_available() and dist.is_initialized() and self.parallel_mode != ParallelMode.DISTRIBUTED:             logger.w...

[View in documentation](training_args.py_docs.md)

### `parallelism_config`

Occurrences: 4

Context: ...celerate_available("1.10.1"):     from accelerate.parallelism_config import ParallelismConfig else:     ParallelismCon...

[View in documentation](training_args.py_docs.md)

### `passed_value`

Occurrences: 11

Context: ...LE_ADAMW = "stable_adamw"   def _convert_str_dict(passed_value: dict):     "Safely checks that a passed value is...

[View in documentation](training_args.py_docs.md)

### `past_key_values`

Occurrences: 2

Context: ...ot needed apart from some PEFT methods that uses `past_key_values`.      """      # Sometimes users will pass in a ...

[View in documentation](training_args.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 7

Context: ...ices` in multi-GPU or distributed setups.         per_device_eval_batch_size (`int`, *optional*, defaults to 8):             T...

[View in documentation](training_args.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 8

Context: ...ating predictions, only returns the loss.         per_device_train_batch_size (`int`, *optional*, defaults to 8):             T...

[View in documentation](training_args.py_docs.md)

### `perf_train_gpu_one`

Occurrences: 1

Context: ...e [TF32](https://huggingface.co/docs/transformers/perf_train_gpu_one#tf32) documentation. This is an             exper...

[View in documentation](training_args.py_docs.md)

### `persistent_workers`

Occurrences: 3

Context: ...int = 0,         pin_memory: bool = True,         persistent_workers: bool = False,         prefetch_factor: Optional[...

[View in documentation](training_args.py_docs.md)

### `pin_memory`

Occurrences: 3

Context: ...ol = False,         num_workers: int = 0,         pin_memory: bool = True,         persistent_workers: bool = ...

[View in documentation](training_args.py_docs.md)

### `place_model_on_device`

Occurrences: 1

Context: ...lse log_level_replica_node      @property     def place_model_on_device(self):         """         Can be subclassed and ...

[View in documentation](training_args.py_docs.md)

### `prediction_loss_only`

Occurrences: 4

Context: ...uation is done at the end of each epoch.          prediction_loss_only (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `prefetch_factor`

Occurrences: 3

Context: ...        persistent_workers: bool = False,         prefetch_factor: Optional[int] = None,         auto_find_batch_si...

[View in documentation](training_args.py_docs.md)

### `prefetch_policy`

Occurrences: 2

Context: ...lf.fsdp_config.get("fsdp_version", 1)             prefetch_policy = self.fsdp_config.get("backward_prefetch", "NO_P...

[View in documentation](training_args.py_docs.md)

### `prescaled_batch`

Occurrences: 2

Context: ...        return smp.dp_size() if not smp.state.cfg.prescaled_batch else smp.rdp_size()         return 1      @proper...

[View in documentation](training_args.py_docs.md)

### `private_repo`

Occurrences: 3

Context: ...ve",         token: Optional[str] = None,         private_repo: Optional[bool] = None,         always_push: bool...

[View in documentation](training_args.py_docs.md)

### `process_index`

Occurrences: 6

Context: ...dp_size()         return 1      @property     def process_index(self):         """         The index of the curre...

[View in documentation](training_args.py_docs.md)

### `processing_class`

Occurrences: 2

Context: ...- `"end"`: push the model, its configuration, the processing_class e.g. tokenizer (if passed along to the [`Trainer`...

[View in documentation](training_args.py_docs.md)

### `push_to_hub`

Occurrences: 5

Context: ...  down the training and evaluation speed.         push_to_hub (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `pytorch_utils`

Occurrences: 1

Context: ...torch"     if is_torch_available():         from .pytorch_utils import is_torch_greater_or_equal_than_2_8        ...

[View in documentation](training_args.py_docs.md)

### `quantization_config`

Occurrences: 8

Context: ...      d[k] = v.to_dict()             # Handle the quantization_config if passed             if k == "model_init_kwargs"...

[View in documentation](training_args.py_docs.md)

### `rank`

Occurrences: 8

Context: ...d FSDP unit will broadcast module parameters from rank 0 to                     ensure they are the same...

[View in documentation](training_args.py_docs.md)

### `rdp_rank`

Occurrences: 1

Context: ...k() if not smp.state.cfg.prescaled_batch else smp.rdp_rank()         return 0      @property     def local_p...

[View in documentation](training_args.py_docs.md)

### `rdp_size`

Occurrences: 1

Context: ...e() if not smp.state.cfg.prescaled_batch else smp.rdp_size()         return 1      @property     def process...

[View in documentation](training_args.py_docs.md)

### `reduce_lr_on_plateau`

Occurrences: 2

Context: ...              raise ValueError("lr_scheduler_type reduce_lr_on_plateau requires an eval strategy")             if not is...

[View in documentation](training_args.py_docs.md)

### `remove_unused_columns`

Occurrences: 2

Context: ...rn or lower (default), `False` otherwise.         remove_unused_columns (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](training_args.py_docs.md)

### `replica_level`

Occurrences: 3

Context: ...alse,         on_each_node: bool = False,         replica_level: str = "passive",     ):         """         A me...

[View in documentation](training_args.py_docs.md)

### `report_to`

Occurrences: 18

Context: ... is an             instance of `Dataset`.         report_to (`str` or `list[str]`, *optional*, defaults to `"...

[View in documentation](training_args.py_docs.md)

### `requires_backends`

Occurrences: 8

Context: ...ble,     is_torch_xpu_available,     logging,     requires_backends, ) from .utils.generic import strtobool from .uti...

[View in documentation](training_args.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...                 If `"True"`, allows non-uniform `requires_grad` during init, which means support for intersperse...

[View in documentation](training_args.py_docs.md)

### `reset_partial_state`

Occurrences: 1

Context: ...  else:             AcceleratorState._reset_state(reset_partial_state=True)             self.distributed_state = None  ...

[View in documentation](training_args.py_docs.md)

### `restore_callback_states_from_checkpoint`

Occurrences: 2

Context: ...etrained` with this option set to `True`.         restore_callback_states_from_checkpoint (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `resume_from_checkpoint`

Occurrences: 4

Context: ...             pushed.              </Tip>          resume_from_checkpoint (`str`, *optional*):             The path to a fo...

[View in documentation](training_args.py_docs.md)

### `rms_norm`

Occurrences: 2

Context: ..., 'cross_entropy', 'fused_linear_cross_entropy', 'rms_norm', etc. If `None`, use the default kernel configur...

[View in documentation](training_args.py_docs.md)

### `rmsprop_bnb`

Occurrences: 1

Context: ..._8bit"     RMSPROP = "rmsprop"     RMSPROP_BNB = "rmsprop_bnb"     RMSPROP_8BIT = "rmsprop_bnb_8bit"     RMSPRO...

[View in documentation](training_args.py_docs.md)

### `run_name`

Occurrences: 2

Context: ...e loaded in the             main process.         run_name (`str`, *optional*):             A descriptor for...

[View in documentation](training_args.py_docs.md)

### `sagemaker_data_parallel`

Occurrences: 1

Context: ...er_model_parallel"     SAGEMAKER_DATA_PARALLEL = "sagemaker_data_parallel"     TPU = "tpu" ...

[View in documentation](training_args.py_docs.md)

### `sagemaker_model_parallel`

Occurrences: 1

Context: ...D = "distributed"     SAGEMAKER_MODEL_PARALLEL = "sagemaker_model_parallel"     SAGEMAKER_DATA_PARALLEL = "sagemaker_data_pa...

[View in documentation](training_args.py_docs.md)

### `sampler_seed`

Occurrences: 3

Context: ...,         ignore_data_skip: bool = False,         sampler_seed: Optional[int] = None,     ):         """        ...

[View in documentation](training_args.py_docs.md)

### `save_model`

Occurrences: 4

Context: ... `save_strategy`). Calling             [`~Trainer.save_model`] will also trigger a push.              <Tip war...

[View in documentation](training_args.py_docs.md)

### `save_on_each_node`

Occurrences: 4

Context: ...   default `torch.load` and `torch.save`.         save_on_each_node (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `save_only_model`

Occurrences: 2

Context: ...            the same names for each node.         save_only_model (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `save_safetensors`

Occurrences: 5

Context: ...and the best one (if they are different).         save_safetensors (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](training_args.py_docs.md)

### `save_steps`

Occurrences: 22

Context: ...                 - `"steps"`: Save is done every `save_steps`.                 - `"best"`: Save is done whenev...

[View in documentation](training_args.py_docs.md)

### `save_strategy`

Occurrences: 14

Context: ...pplied to the model.              </Tip>          save_strategy (`str` or [`~trainer_utils.SaveStrategy`], *optio...

[View in documentation](training_args.py_docs.md)

### `save_total_limit`

Occurrences: 10

Context: ...rpreted as ratio of total training steps.         save_total_limit (`int`, *optional*):             If a value is pa...

[View in documentation](training_args.py_docs.md)

### `schedule_free_adamw`

Occurrences: 1

Context: ... "schedule_free_radam"     SCHEDULE_FREE_ADAMW = "schedule_free_adamw"     SCHEDULE_FREE_SGD = "schedule_free_sgd"     ...

[View in documentation](training_args.py_docs.md)

### `schedule_free_radam`

Occurrences: 1

Context: ...ROKADAMW = "grokadamw"     SCHEDULE_FREE_RADAM = "schedule_free_radam"     SCHEDULE_FREE_ADAMW = "schedule_free_adamw" ...

[View in documentation](training_args.py_docs.md)

### `schedule_free_sgd`

Occurrences: 1

Context: ... = "schedule_free_adamw"     SCHEDULE_FREE_SGD = "schedule_free_sgd"     APOLLO_ADAMW = "apollo_adamw"     APOLLO_ADA...

[View in documentation](training_args.py_docs.md)

### `self_as_dict`

Occurrences: 4

Context: ...d."             )      def __str__(self):         self_as_dict = asdict(self)          self_as_dict = {k: f"<{k....

[View in documentation](training_args.py_docs.md)

### `set_dataloader`

Occurrences: 2

Context: ...steps = warmup_steps         return self      def set_dataloader(         self,         train_batch_size: int = 8,...

[View in documentation](training_args.py_docs.md)

### `set_deepspeed_weakref`

Occurrences: 1

Context: ...ixed_precision)             self.deepspeed_plugin.set_deepspeed_weakref()          if self.use_cpu:             self.data...

[View in documentation](training_args.py_docs.md)

### `set_device`

Occurrences: 8

Context: ...("cuda", smp.local_rank())             torch.cuda.set_device(device)         elif is_sagemaker_dp_enabled():  ...

[View in documentation](training_args.py_docs.md)

### `set_evaluate`

Occurrences: 2

Context: ...adient_checkpointing         return self      def set_evaluate(         self,         strategy: Union[str, Inter...

[View in documentation](training_args.py_docs.md)

### `set_logging`

Occurrences: 2

Context: ..._node = on_each_node         return self      def set_logging(         self,         strategy: Union[str, Inter...

[View in documentation](training_args.py_docs.md)

### `set_lr_scheduler`

Occurrences: 2

Context: ...lf.optim_args = args         return self      def set_lr_scheduler(         self,         name: Union[str, Scheduler...

[View in documentation](training_args.py_docs.md)

### `set_mixed_precision`

Occurrences: 1

Context: ...epSpeedPlugin()             self.deepspeed_plugin.set_mixed_precision(self.mixed_precision)             self.deepspeed_...

[View in documentation](training_args.py_docs.md)

### `set_optimizer`

Occurrences: 2

Context: ..._revision = revision         return self      def set_optimizer(         self,         name: Union[str, Optimizer...

[View in documentation](training_args.py_docs.md)

### `set_push_to_hub`

Occurrences: 2

Context: ...lica = replica_level         return self      def set_push_to_hub(         self,         model_id: str,         str...

[View in documentation](training_args.py_docs.md)

### `set_save`

Occurrences: 2

Context: ...oss_only = loss_only         return self      def set_save(         self,         strategy: Union[str, Inter...

[View in documentation](training_args.py_docs.md)

### `set_seed`

Occurrences: 3

Context: ...uld                     also be ran with [`~utils.set_seed`] for the best results.                 - use_con...

[View in documentation](training_args.py_docs.md)

### `set_testing`

Occurrences: 2

Context: ...oss_only = loss_only         return self      def set_testing(         self,         batch_size: int = 8,      ...

[View in documentation](training_args.py_docs.md)

### `set_training`

Occurrences: 2

Context: ... the instantiation of `TrainingArguments`     def set_training(         self,         learning_rate: float = 5e-...

[View in documentation](training_args.py_docs.md)

### `shard_grad_op`

Occurrences: 9

Context: ..., gradients and optimizer states.             - `"shard_grad_op"`: Shard optimizer states and gradients.         ...

[View in documentation](training_args.py_docs.md)

### `sharding_strategy`

Occurrences: 1

Context: ...G_STRATEGY:                     fsdp_plugin_args["sharding_strategy"] = fsdp_option                 elif fsdp_option ...

[View in documentation](training_args.py_docs.md)

### `should_log`

Occurrences: 3

Context: ...al_rank()         return 0      @property     def should_log(self):         """         Whether or not the cur...

[View in documentation](training_args.py_docs.md)

### `should_save`

Occurrences: 1

Context: ...rn self.process_index == 0      @property     def should_save(self):         """         Whether or not the cur...

[View in documentation](training_args.py_docs.md)

### `skip_memory_metrics`

Occurrences: 2

Context: ...rs batches prefetched across all workers.         skip_memory_metrics (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](training_args.py_docs.md)

### `smdistributed.modelparallel.torch`

Occurrences: 1

Context: ...end.")   if is_sagemaker_mp_enabled():     import smdistributed.modelparallel.torch as smp      smp.init()   def get_int_from_env(env...

[View in documentation](training_args.py_docs.md)

### `some`

Occurrences: 6

Context: ...nit`] function to instantiate the model if it has some randomly initialized parameters.         data_see...

[View in documentation](training_args.py_docs.md)

### `split_batches`

Occurrences: 4

Context: ...list of config and its options:                 - split_batches (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `stable_adamw`

Occurrences: 1

Context: ...SE = "apollo_adamw_layerwise"     STABLE_ADAMW = "stable_adamw"   def _convert_str_dict(passed_value: dict):    ...

[View in documentation](training_args.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...hich case it will also include the             `["start_positions", "end_positions"]` keys.              You should...

[View in documentation](training_args.py_docs.md)

### `strtobool`

Occurrences: 3

Context: ...  requires_backends, ) from .utils.generic import strtobool from .utils.import_utils import is_optimum_neuron...

[View in documentation](training_args.py_docs.md)

### `sync_module_states`

Occurrences: 8

Context: ...fsdp-from-first-principles/1019                 - sync_module_states (`bool`, *optional*, defaults to `True`)         ...

[View in documentation](training_args.py_docs.md)

### `timedelta`

Occurrences: 6

Context: ...ct, dataclass, field, fields from datetime import timedelta from enum import Enum from functools import cache...

[View in documentation](training_args.py_docs.md)

### `to_dict`

Occurrences: 5

Context: ...          self._dict_dtype_to_str(value)      def to_dict(self):         """         Serializes this instan...

[View in documentation](training_args.py_docs.md)

### `to_json`

Occurrences: 1

Context: ...nfig" and v is not None:                 d[k] = v.to_json()          self._dict_dtype_to_str(d)          re...

[View in documentation](training_args.py_docs.md)

### `to_json_string`

Occurrences: 1

Context: ...._dict_dtype_to_str(d)          return d      def to_json_string(self):         """         Serializes this instan...

[View in documentation](training_args.py_docs.md)

### `to_sanitized_dict`

Occurrences: 1

Context: ...urn json.dumps(self.to_dict(), indent=2)      def to_sanitized_dict(self) -> dict[str, Any]:         """         Sani...

[View in documentation](training_args.py_docs.md)

### `torch`

Occurrences: 83

Context: ... passive=-1)  if is_torch_available():     import torch     import torch.distributed as dist  if is_accel...

[View in documentation](training_args.py_docs.md)

### `torch.distributed`

Occurrences: 8

Context: ...is_torch_available():     import torch     import torch.distributed as dist  if is_accelerate_available():     from a...

[View in documentation](training_args.py_docs.md)

### `torch_compile`

Occurrences: 9

Context: ..._group) for more             information.         torch_compile (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `torch_compile_backend`

Occurrences: 8

Context: ...You can customize the defaults with the argument `torch_compile_backend` and `torch_compile_mode` but we             don'...

[View in documentation](training_args.py_docs.md)

### `torch_compile_mode`

Occurrences: 6

Context: ...ts with the argument `torch_compile_backend` and `torch_compile_mode` but we             don't guarantee any of them w...

[View in documentation](training_args.py_docs.md)

### `torch_empty_cache_steps`

Occurrences: 7

Context: ...pending on the             eval_strategy.         torch_empty_cache_steps (`int`, *optional*):             Number of steps ...

[View in documentation](training_args.py_docs.md)

### `torch_xla`

Occurrences: 3

Context: ...ig = Any  if is_torch_xla_available():     import torch_xla.core.xla_model as xm  if is_torch_neuroncore_avai...

[View in documentation](training_args.py_docs.md)

### `torch_xla.core.xla_model`

Occurrences: 1

Context: ...ig = Any  if is_torch_xla_available():     import torch_xla.core.xla_model as xm  if is_torch_neuroncore_available(check_dev...

[View in documentation](training_args.py_docs.md)

### `torch_xla.distributed.xla_backend`

Occurrences: 1

Context: .../optimum-neuron"             )             import torch_xla.distributed.xla_backend as xbn              if not isinstance(dist.group....

[View in documentation](training_args.py_docs.md)

### `total_limit`

Occurrences: 3

Context: ...egy] = "steps",         steps: int = 500,         total_limit: Optional[int] = None,         on_each_node: bool...

[View in documentation](training_args.py_docs.md)

### `tpu_metrics_debug`

Occurrences: 2

Context: ...at led to               the event             - `"tpu_metrics_debug"`: print debug metrics on TPU              The op...

[View in documentation](training_args.py_docs.md)

### `trackio_space_id`

Occurrences: 2

Context: ...logging. Currently, only used by Trackio.         trackio_space_id (`str` or `None`, *optional*, defaults to `"track...

[View in documentation](training_args.py_docs.md)

### `train_batch_size`

Occurrences: 8

Context: ...)"      __repr__ = __str__      @property     def train_batch_size(self) -> int:         """         The actual batc...

[View in documentation](training_args.py_docs.md)

### `trainer_config_process`

Occurrences: 1

Context: ...f.deepspeed)             self.hf_deepspeed_config.trainer_config_process(self)              # Accelerate DeepSpeed Plugin ...

[View in documentation](training_args.py_docs.md)

### `trainer_log_levels`

Occurrences: 5

Context: ...log_levels = logging.get_log_levels_dict().copy() trainer_log_levels = dict(**log_levels, passive=-1)  if is_torch_ava...

[View in documentation](training_args.py_docs.md)

### `trainer_output`

Occurrences: 4

Context: ...     output_dir (`str`, *optional*, defaults to `"trainer_output"`):             The output directory where the mo...

[View in documentation](training_args.py_docs.md)

### `trainer_pt_utils`

Occurrences: 2

Context: ...ccelerate.utils import DistributedType      from .trainer_pt_utils import AcceleratorConfig  if is_accelerate_availa...

[View in documentation](training_args.py_docs.md)

### `trainer_utils`

Occurrences: 10

Context: ...Union  from .debug_utils import DebugOption from .trainer_utils import (     FSDPOption,     HubStrategy,     Int...

[View in documentation](training_args.py_docs.md)

### `training_args`

Occurrences: 4

Context: ...parated by whitespaces.         optim (`str` or [`training_args.OptimizerNames`], *optional*, defaults to `"adamw...

[View in documentation](training_args.py_docs.md)

### `transformer_cls_names_to_wrap`

Occurrences: 1

Context: ...t None:                         fsdp_plugin_args["transformer_cls_names_to_wrap"] = ",".join(                             self.fs...

[View in documentation](training_args.py_docs.md)

### `transformer_layer_cls_to_wrap`

Occurrences: 11

Context: ...is                     passed).                 - transformer_layer_cls_to_wrap (`list[str]`, *optional*):                     Li...

[View in documentation](training_args.py_docs.md)

### `transformers`

Occurrences: 31

Context: ...his to a few keys: https://github.com/huggingface/transformers/pull/25903 @dataclass class TrainingArguments:   ...

[View in documentation](training_args.py_docs.md)

### `transformers.integrations.deepspeed`

Occurrences: 1

Context: ...N_VERSION}'`."                 )             from transformers.integrations.deepspeed import HfTrainerDeepSpeedConfig              # wi...

[View in documentation](training_args.py_docs.md)

### `typing`

Occurrences: 1

Context: ...t Enum from functools import cached_property from typing import Any, Optional, Union  from .debug_utils im...

[View in documentation](training_args.py_docs.md)

### `underflow_overflow`

Occurrences: 2

Context: ...           Possible options are:              - `"underflow_overflow"`: detects overflow in model's input/outputs and ...

[View in documentation](training_args.py_docs.md)

### `use_cache`

Occurrences: 2

Context: ...om/huggingface/transformers/issues/34242          use_cache (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `use_configured_state`

Occurrences: 8

Context: ...et_seed`] for the best results.                 - use_configured_state (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `use_cpu`

Occurrences: 11

Context: ...rainer` if they exist in the checkpoint."         use_cpu (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `use_deepspeed`

Occurrences: 5

Context: ....deepspeed:             accelerator_state_kwargs["use_deepspeed"] = True             accelerator_state_kwargs["ti...

[View in documentation](training_args.py_docs.md)

### `use_liger_kernel`

Occurrences: 4

Context: ...this is actively discouraged by PyTorch.          use_liger_kernel (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `use_orig_params`

Occurrences: 3

Context: ...                   all-gathers.                 - use_orig_params (`bool`, *optional*, defaults to `True`)         ...

[View in documentation](training_args.py_docs.md)

### `use_reentrant`

Occurrences: 1

Context: ...radient checkpointing key word arguments such as `use_reentrant`. Will be passed to `torch.utils.checkpoint.check...

[View in documentation](training_args.py_docs.md)

### `use_seedable_sampler`

Occurrences: 1

Context: ...                   all workers.                 - use_seedable_sampler (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](training_args.py_docs.md)

### `user_name`

Occurrences: 3

Context: ...whole repository name,             for instance `"user_name/model"`, which allows you to push to an organizat...

[View in documentation](training_args.py_docs.md)

### `valid_types`

Occurrences: 3

Context: ..."eval_batch_size": self.eval_batch_size}          valid_types = [bool, int, float, str]         if is_torch_ava...

[View in documentation](training_args.py_docs.md)

### `warmup_ratio`

Occurrences: 8

Context: ...ard restarts."             )         },     )     warmup_ratio: Optional[float] = field(         default=None,  ...

[View in documentation](training_args.py_docs.md)

### `warmup_steps`

Occurrences: 21

Context: ...on of each scheduler for possible values.         warmup_steps (`int` or `float`, *optional*, defaults to 0):   ...

[View in documentation](training_args.py_docs.md)

### `warnings`

Occurrences: 6

Context: ...ntextlib import json import math import os import warnings from dataclasses import asdict, dataclass, field,...

[View in documentation](training_args.py_docs.md)

### `weight_decay`

Occurrences: 10

Context: ...al learning rate for [`AdamW`] optimizer.         weight_decay (`float`, *optional*, defaults to 0):            ...

[View in documentation](training_args.py_docs.md)

### `working_dir`

Occurrences: 9

Context: ...gArguments          >>> args = TrainingArguments("working_dir")         >>> args = args.set_training(learning_r...

[View in documentation](training_args.py_docs.md)

### `world_size`

Occurrences: 2

Context: ... ParallelMode.NOT_PARALLEL      @property     def world_size(self):         """         The number of processe...

[View in documentation](training_args.py_docs.md)

### `xla_backend`

Occurrences: 1

Context: ...       )             import torch_xla.distributed.xla_backend as xbn              if not isinstance(dist.group....

[View in documentation](training_args.py_docs.md)

### `xla_fsdp_config`

Occurrences: 7

Context: ...used for JSON serialization)                 self.xla_fsdp_config = self.fsdp_config.get("xla_fsdp_settings", {}).c...

[View in documentation](training_args.py_docs.md)

### `xla_fsdp_grad_ckpt`

Occurrences: 5

Context: ...ully_sharded_data_parallel.py).                 - xla_fsdp_grad_ckpt (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](training_args.py_docs.md)

### `xla_fsdp_settings`

Occurrences: 2

Context: ...s API may evolve in the future.                 - xla_fsdp_settings (`dict`, *optional*)                     The valu...

[View in documentation](training_args.py_docs.md)

### `xla_fully_sharded_data_parallel`

Occurrences: 1

Context: ...ytorch/xla/blob/master/torch_xla/distributed/fsdp/xla_fully_sharded_data_parallel.py).                 - xla_fsdp_grad_ckpt (`bool`...

[View in documentation](training_args.py_docs.md)

### `xla_model`

Occurrences: 1

Context: ..._torch_xla_available():     import torch_xla.core.xla_model as xm  if is_torch_neuroncore_available(check_dev...

[View in documentation](training_args.py_docs.md)

### `xla_real_devices`

Occurrences: 1

Context: ..."cpu":             return "CPU"         return xm.xla_real_devices([device])[0].split(":")[0]     return None   clas...

[View in documentation](training_args.py_docs.md)

### `xxx_step`

Occurrences: 2

Context: ...be conducted every `gradient_accumulation_steps * xxx_step` training examples.              </Tip>          ...

[View in documentation](training_args.py_docs.md)

