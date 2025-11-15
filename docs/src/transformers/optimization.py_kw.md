# Keywords: optimization.py

**File**: `src/transformers/optimization.py`
**Keywords extracted**: 116

---

## Keyword Index

### `AdaFactor`

Occurrences: 1

Context: ...,     )   class Adafactor(Optimizer):     """     AdaFactor pytorch implementation can be used as a drop in r...

[View in documentation](optimization.py_docs.md)

### `Adafactor`

Occurrences: 13

Context: ...       **scheduler_specific_kwargs,     )   class Adafactor(Optimizer):     """     AdaFactor pytorch impleme...

[View in documentation](optimization.py_docs.md)

### `AdafactorSchedule`

Occurrences: 5

Context: ... you will most likely need to use [`~optimization.AdafactorSchedule`]     scheduler as following:      ```python     ...

[View in documentation](optimization.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... 2018 The Google AI Language Team Authors and The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](optimization.py_docs.md)

### `LambdaLR`

Occurrences: 24

Context: ...rt Optimizer from torch.optim.lr_scheduler import LambdaLR, ReduceLROnPlateau  from .trainer_pt_utils import...

[View in documentation](optimization.py_docs.md)

### `LayerWiseDummyOptimizer`

Occurrences: 3

Context: ... ReduceLROnPlateau  from .trainer_pt_utils import LayerWiseDummyOptimizer, LayerWiseDummyScheduler from .trainer_utils impo...

[View in documentation](optimization.py_docs.md)

### `LayerWiseDummyScheduler`

Occurrences: 2

Context: ....trainer_pt_utils import LayerWiseDummyOptimizer, LayerWiseDummyScheduler from .trainer_utils import SchedulerType from .ut...

[View in documentation](optimization.py_docs.md)

### `Optimizer`

Occurrences: 25

Context: ...onal, Union  import torch from torch.optim import Optimizer from torch.optim.lr_scheduler import LambdaLR, Re...

[View in documentation](optimization.py_docs.md)

### `Optional`

Occurrences: 14

Context: ... from functools import partial from typing import Optional, Union  import torch from torch.optim import Opti...

[View in documentation](optimization.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...rmissions and # limitations under the License. """PyTorch optimization for BERT model."""  import math impo...

[View in documentation](optimization.py_docs.md)

### `RuntimeError`

Occurrences: 1

Context: ...     if grad.is_sparse:                     raise RuntimeError("Adafactor does not support sparse gradients.")  ...

[View in documentation](optimization.py_docs.md)

### `SchedulerType`

Occurrences: 20

Context: ...ayerWiseDummyScheduler from .trainer_utils import SchedulerType from .utils import logging   logger = logging.get...

[View in documentation](optimization.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...ters will cause the scheduler function to raise a TypeError.     """     name = SchedulerType(name)     sched...

[View in documentation](optimization.py_docs.md)

### `ValueError`

Occurrences: 12

Context: ...lr"]     if not (lr_init > lr_end):         raise ValueError(f"lr_end ({lr_end}) must be smaller than initial ...

[View in documentation](optimization.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...     warmup_init=False,     )     ```"""      def __init__(         self,         params,         lr=None,  ...

[View in documentation](optimization.py_docs.md)

### `_approx_sq_grad`

Occurrences: 2

Context: ...tensor.numel() ** 0.5)      @staticmethod     def _approx_sq_grad(exp_avg_sq_row, exp_avg_sq_col):         # copy f...

[View in documentation](optimization.py_docs.md)

### `_get_constant_lambda`

Occurrences: 2

Context: ...ing   logger = logging.get_logger(__name__)   def _get_constant_lambda(_=None):     return 1   def get_constant_schedule...

[View in documentation](optimization.py_docs.md)

### `_get_constant_schedule_with_warmup_lr_lambda`

Occurrences: 2

Context: ...turn ReduceLROnPlateau(optimizer, **kwargs)   def _get_constant_schedule_with_warmup_lr_lambda(current_step: int, *, num_warmup_steps: int):    ...

[View in documentation](optimization.py_docs.md)

### `_get_cosine_schedule_with_warmup_lr_lambda`

Occurrences: 4

Context: ... LambdaLR(optimizer, lr_lambda, last_epoch)   def _get_cosine_schedule_with_warmup_lr_lambda(     current_step: int, *, num_warmup_steps: int,...

[View in documentation](optimization.py_docs.md)

### `_get_cosine_with_hard_restarts_schedule_with_warmup_lr_lambda`

Occurrences: 2

Context: ... LambdaLR(optimizer, lr_lambda, last_epoch)   def _get_cosine_with_hard_restarts_schedule_with_warmup_lr_lambda(     current_step: int, *, num_warmup_steps: int,...

[View in documentation](optimization.py_docs.md)

### `_get_cosine_with_min_lr_schedule_with_warmup_lr_rate_lambda`

Occurrences: 2

Context: ... LambdaLR(optimizer, lr_lambda, last_epoch)   def _get_cosine_with_min_lr_schedule_with_warmup_lr_rate_lambda(     current_step: int,     *,     num_warmup_ste...

[View in documentation](optimization.py_docs.md)

### `_get_inverse_sqrt_schedule_lr_lambda`

Occurrences: 2

Context: ... LambdaLR(optimizer, lr_lambda, last_epoch)   def _get_inverse_sqrt_schedule_lr_lambda(current_step: int, *, num_warmup_steps: int, time...

[View in documentation](optimization.py_docs.md)

### `_get_linear_schedule_with_warmup_lr_lambda`

Occurrences: 2

Context: ...ptimizer, lr_lambda, last_epoch=last_epoch)   def _get_linear_schedule_with_warmup_lr_lambda(current_step: int, *, num_warmup_steps: int, num_...

[View in documentation](optimization.py_docs.md)

### `_get_lr`

Occurrences: 3

Context: ...it__(params, defaults)      @staticmethod     def _get_lr(param_group, param_state):         rel_step_sz = ...

[View in documentation](optimization.py_docs.md)

### `_get_options`

Occurrences: 2

Context: ...am_scale * rel_step_sz      @staticmethod     def _get_options(param_group, param_shape):         factored = len...

[View in documentation](optimization.py_docs.md)

### `_get_polynomial_decay_schedule_with_warmup_lr_lambda`

Occurrences: 2

Context: ... LambdaLR(optimizer, lr_lambda, last_epoch)   def _get_polynomial_decay_schedule_with_warmup_lr_lambda(     current_step: int,     *,     num_warmup_ste...

[View in documentation](optimization.py_docs.md)

### `_get_wsd_scheduler_lambda`

Occurrences: 2

Context: ... LambdaLR(optimizer, lr_lambda, last_epoch)   def _get_wsd_scheduler_lambda(     current_step: int,     *,     num_warmup_ste...

[View in documentation](optimization.py_docs.md)

### `_rms`

Occurrences: 3

Context: ...ored, use_first_moment      @staticmethod     def _rms(tensor):         return tensor.norm(2) / (tensor....

[View in documentation](optimization.py_docs.md)

### `base_lrs`

Occurrences: 1

Context: ...         if len(lrs) == 0:             lrs = self.base_lrs  # if called before stepping         return lrs  ...

[View in documentation](optimization.py_docs.md)

### `big_vision`

Occurrences: 2

Context: ...ted from     # https://github.com/google-research/big_vision/blob/f071ce68852d56099437004fd70057597a95f6ef/big...

[View in documentation](optimization.py_docs.md)

### `c_factor`

Occurrences: 2

Context: ...-1, keepdim=True)).rsqrt_().unsqueeze(-1)         c_factor = exp_avg_sq_col.unsqueeze(-2).rsqrt()         re...

[View in documentation](optimization.py_docs.md)

### `clip_threshold`

Occurrences: 8

Context: ...gradient and parameter scale respectively         clip_threshold (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](optimization.py_docs.md)

### `creates`

Occurrences: 1

Context: ...n a scheduler (e.g.,     for logging), this class creates a proxy object that retrieves the current lr valu...

[View in documentation](optimization.py_docs.md)

### `current_step`

Occurrences: 41

Context: ... def _get_constant_schedule_with_warmup_lr_lambda(current_step: int, *, num_warmup_steps: int):     if current_s...

[View in documentation](optimization.py_docs.md)

### `decay_rate`

Occurrences: 6

Context: ...root mean square of final gradient update         decay_rate (`float`, *optional*, defaults to -0.8):         ...

[View in documentation](optimization.py_docs.md)

### `decay_steps`

Occurrences: 2

Context: ...else:         lr_range = lr_init - lr_end         decay_steps = num_training_steps - num_warmup_steps         p...

[View in documentation](optimization.py_docs.md)

### `decay_type`

Occurrences: 11

Context: ...  num_decay_steps: int,     warmup_type: str,     decay_type: str,     min_lr_ratio: float,     num_cycles: fl...

[View in documentation](optimization.py_docs.md)

### `exp_avg`

Occurrences: 7

Context: ...of gradient values                         state["exp_avg"] = torch.zeros_like(grad)                     if...

[View in documentation](optimization.py_docs.md)

### `exp_avg_sq`

Occurrences: 7

Context: ...             else:                         state["exp_avg_sq"] = torch.zeros_like(grad)                      s...

[View in documentation](optimization.py_docs.md)

### `exp_avg_sq_col`

Occurrences: 9

Context: ...ticmethod     def _approx_sq_grad(exp_avg_sq_row, exp_avg_sq_col):         # copy from fairseq's adafactor impleme...

[View in documentation](optimization.py_docs.md)

### `exp_avg_sq_row`

Occurrences: 10

Context: ...* 0.5)      @staticmethod     def _approx_sq_grad(exp_avg_sq_row, exp_avg_sq_col):         # copy from fairseq's a...

[View in documentation](optimization.py_docs.md)

### `fairseq`

Occurrences: 5

Context: ...ing.      Note: *power* defaults to 1.0 as in the fairseq implementation, which in turn is based on the ori...

[View in documentation](optimization.py_docs.md)

### `functools`

Occurrences: 1

Context: ... BERT model."""  import math import warnings from functools import partial from typing import Optional, Union...

[View in documentation](optimization.py_docs.md)

### `get_adafactor_schedule`

Occurrences: 1

Context: ...f called before stepping         return lrs   def get_adafactor_schedule(optimizer, initial_lr=0.0):     """     Get a pro...

[View in documentation](optimization.py_docs.md)

### `get_constant_schedule`

Occurrences: 2

Context: ... _get_constant_lambda(_=None):     return 1   def get_constant_schedule(optimizer: Optimizer, last_epoch: int = -1):     ...

[View in documentation](optimization.py_docs.md)

### `get_constant_schedule_with_warmup`

Occurrences: 2

Context: ...(max(1.0, num_warmup_steps))     return 1.0   def get_constant_schedule_with_warmup(optimizer: Optimizer, num_warmup_steps: int, last...

[View in documentation](optimization.py_docs.md)

### `get_cosine_schedule_with_warmup`

Occurrences: 2

Context: ....pi * float(num_cycles) * 2.0 * progress)))   def get_cosine_schedule_with_warmup(     optimizer: Optimizer, num_warmup_steps: int,...

[View in documentation](optimization.py_docs.md)

### `get_cosine_with_hard_restarts_schedule_with_warmup`

Occurrences: 2

Context: ...* ((float(num_cycles) * progress) % 1.0))))   def get_cosine_with_hard_restarts_schedule_with_warmup(     optimizer: Optimizer, num_warmup_steps: int,...

[View in documentation](optimization.py_docs.md)

### `get_cosine_with_min_lr_schedule_with_warmup`

Occurrences: 2

Context: ...te) + min_lr_rate     return max(0, factor)   def get_cosine_with_min_lr_schedule_with_warmup(     optimizer: Optimizer,     num_warmup_steps: ...

[View in documentation](optimization.py_docs.md)

### `get_cosine_with_min_lr_schedule_with_warmup_lr_rate`

Occurrences: 2

Context: ...te) + min_lr_rate     return max(0, factor)   def get_cosine_with_min_lr_schedule_with_warmup_lr_rate(     optimizer: Optimizer,     num_warmup_steps: ...

[View in documentation](optimization.py_docs.md)

### `get_inverse_sqrt_schedule`

Occurrences: 2

Context: ...step + shift) / timescale)     return decay   def get_inverse_sqrt_schedule(     optimizer: Optimizer, num_warmup_steps: int,...

[View in documentation](optimization.py_docs.md)

### `get_linear_schedule_with_warmup`

Occurrences: 2

Context: ...1, num_training_steps - num_warmup_steps)))   def get_linear_schedule_with_warmup(optimizer, num_warmup_steps, num_training_steps, ...

[View in documentation](optimization.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ype from .utils import logging   logger = logging.get_logger(__name__)   def _get_constant_lambda(_=None):    ...

[View in documentation](optimization.py_docs.md)

### `get_lr`

Occurrences: 1

Context: ...ups:             del group["initial_lr"]      def get_lr(self):         opt = self.optimizer         lrs =...

[View in documentation](optimization.py_docs.md)

### `get_polynomial_decay_schedule_with_warmup`

Occurrences: 2

Context: ...r_init  # as LambdaLR multiplies by lr_init   def get_polynomial_decay_schedule_with_warmup(     optimizer, num_warmup_steps, num_training_st...

[View in documentation](optimization.py_docs.md)

### `get_reduce_on_plateau_schedule`

Occurrences: 2

Context: ...get_constant_lambda, last_epoch=last_epoch)   def get_reduce_on_plateau_schedule(optimizer: Optimizer, **kwargs):     """     Crea...

[View in documentation](optimization.py_docs.md)

### `get_scheduler`

Occurrences: 3

Context: ...pe.WARMUP_STABLE_DECAY: get_wsd_schedule, }   def get_scheduler(     name: Union[str, SchedulerType],     optimiz...

[View in documentation](optimization.py_docs.md)

### `get_wsd_schedule`

Occurrences: 2

Context: ...rn max(0.0, factor)     return min_lr_ratio   def get_wsd_schedule(     optimizer: Optimizer,     num_warmup_steps: ...

[View in documentation](optimization.py_docs.md)

### `grad_shape`

Occurrences: 5

Context: ...            state = self.state[p]                 grad_shape = grad.shape                  factored, use_first...

[View in documentation](optimization.py_docs.md)

### `initial_lr`

Occurrences: 9

Context: ...nt lr values from the optimizer.      It returns `initial_lr` during startup and the actual `lr` during steppi...

[View in documentation](optimization.py_docs.md)

### `is_sparse`

Occurrences: 1

Context: ...      grad = grad.float()                 if grad.is_sparse:                     raise RuntimeError("Adafacto...

[View in documentation](optimization.py_docs.md)

### `last_epoch`

Occurrences: 33

Context: ...  def get_constant_schedule(optimizer: Optimizer, last_epoch: int = -1):     """     Create a schedule with a ...

[View in documentation](optimization.py_docs.md)

### `logging`

Occurrences: 3

Context: ...ner_utils import SchedulerType from .utils import logging   logger = logging.get_logger(__name__)   def _ge...

[View in documentation](optimization.py_docs.md)

### `lr_end`

Occurrences: 12

Context: ...rmup_steps: int,     num_training_steps: int,     lr_end: float,     power: float,     lr_init: int, ):   ...

[View in documentation](optimization.py_docs.md)

### `lr_init`

Occurrences: 11

Context: ...ps: int,     lr_end: float,     power: float,     lr_init: int, ):     if current_step < num_warmup_steps: ...

[View in documentation](optimization.py_docs.md)

### `lr_lambda`

Occurrences: 20

Context: ...daLR` with the appropriate schedule.     """      lr_lambda = partial(_get_constant_schedule_with_warmup_lr_l...

[View in documentation](optimization.py_docs.md)

### `lr_range`

Occurrences: 2

Context: ... LambdaLR multiplies by lr_init     else:         lr_range = lr_init - lr_end         decay_steps = num_trai...

[View in documentation](optimization.py_docs.md)

### `lr_scheduler`

Occurrences: 15

Context: ...rom torch.optim import Optimizer from torch.optim.lr_scheduler import LambdaLR, ReduceLROnPlateau  from .trainer...

[View in documentation](optimization.py_docs.md)

### `lr_scheduler_kwargs`

Occurrences: 2

Context: ... min_lr or min_lr_rate should be set through the `lr_scheduler_kwargs`")      lr_lambda = partial(         _get_cosine_...

[View in documentation](optimization.py_docs.md)

### `math`

Occurrences: 18

Context: ...""PyTorch optimization for BERT model."""  import math import warnings from functools import partial fro...

[View in documentation](optimization.py_docs.md)

### `min_lr`

Occurrences: 18

Context: ...ycles: float = 0.5,     last_epoch: int = -1,     min_lr: Optional[float] = None,     min_lr_rate: Optiona...

[View in documentation](optimization.py_docs.md)

### `min_lr_rate`

Occurrences: 24

Context: ... int, num_training_steps: int, num_cycles: float, min_lr_rate: float = 0.0 ):     if current_step < num_warmup_...

[View in documentation](optimization.py_docs.md)

### `min_lr_ratio`

Occurrences: 12

Context: ...t,     warmup_type: str,     decay_type: str,     min_lr_ratio: float,     num_cycles: float, ):     if current_...

[View in documentation](optimization.py_docs.md)

### `min_step`

Occurrences: 2

Context: ...     if param_group["relative_step"]:             min_step = 1e-6 * param_state["step"] if param_group["warm...

[View in documentation](optimization.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ... return torch.mul(r_factor, c_factor)      @torch.no_grad()     def step(self, closure=None):         """  ...

[View in documentation](optimization.py_docs.md)

### `num_cycles`

Occurrences: 30

Context: ..., num_warmup_steps: int, num_training_steps: int, num_cycles: float ):     if current_step < num_warmup_steps:...

[View in documentation](optimization.py_docs.md)

### `num_decay_steps`

Occurrences: 10

Context: ...warmup_steps: int,     num_stable_steps: int,     num_decay_steps: int,     warmup_type: str,     decay_type: str, ...

[View in documentation](optimization.py_docs.md)

### `num_stable_steps`

Occurrences: 18

Context: ..._step: int,     *,     num_warmup_steps: int,     num_stable_steps: int,     num_decay_steps: int,     warmup_type: ...

[View in documentation](optimization.py_docs.md)

### `num_training_steps`

Occurrences: 61

Context: ...mbda(current_step: int, *, num_warmup_steps: int, num_training_steps: int):     if current_step < num_warmup_steps:   ...

[View in documentation](optimization.py_docs.md)

### `num_warmup_steps`

Occurrences: 102

Context: ...edule_with_warmup_lr_lambda(current_step: int, *, num_warmup_steps: int):     if current_step < num_warmup_steps:   ...

[View in documentation](optimization.py_docs.md)

### `optimizer_dict`

Occurrences: 7

Context: ...ance(optimizer, LayerWiseDummyOptimizer):         optimizer_dict = optimizer.optimizer_dict         scheduler_dict...

[View in documentation](optimization.py_docs.md)

### `param_group`

Occurrences: 8

Context: ...ams, defaults)      @staticmethod     def _get_lr(param_group, param_state):         rel_step_sz = param_group[...

[View in documentation](optimization.py_docs.md)

### `param_groups`

Occurrences: 4

Context: ...      loss = closure()          for group in self.param_groups:             for p in group["params"]:           ...

[View in documentation](optimization.py_docs.md)

### `param_scale`

Occurrences: 3

Context: ...ep, 1.0 / math.sqrt(param_state["step"]))         param_scale = 1.0         if param_group["scale_parameter"]: ...

[View in documentation](optimization.py_docs.md)

### `param_shape`

Occurrences: 2

Context: ...  @staticmethod     def _get_options(param_group, param_shape):         factored = len(param_shape) >= 2       ...

[View in documentation](optimization.py_docs.md)

### `param_state`

Occurrences: 4

Context: ...)      @staticmethod     def _get_lr(param_group, param_state):         rel_step_sz = param_group["lr"]        ...

[View in documentation](optimization.py_docs.md)

### `partial`

Occurrences: 10

Context: ...import math import warnings from functools import partial from typing import Optional, Union  import torch ...

[View in documentation](optimization.py_docs.md)

### `pct_remaining`

Occurrences: 2

Context: ...s = num_training_steps - num_warmup_steps         pct_remaining = 1 - (current_step - num_warmup_steps) / decay_s...

[View in documentation](optimization.py_docs.md)

### `r_factor`

Occurrences: 2

Context: ...52b/src/transformers/optimization.py#L505         r_factor = (exp_avg_sq_row / exp_avg_sq_row.mean(dim=-1, k...

[View in documentation](optimization.py_docs.md)

### `register_post_accumulate_grad_hook`

Occurrences: 1

Context: ...    if param.requires_grad:                 param.register_post_accumulate_grad_hook(scheduler_hook)          return LayerWiseDummySch...

[View in documentation](optimization.py_docs.md)

### `rel_step_sz`

Occurrences: 3

Context: ...   def _get_lr(param_group, param_state):         rel_step_sz = param_group["lr"]         if param_group["relat...

[View in documentation](optimization.py_docs.md)

### `relative_step`

Occurrences: 15

Context: ...earning rate depending on the `scale_parameter`, `relative_step` and     `warmup_init` options. To use a manual (...

[View in documentation](optimization.py_docs.md)

### `requires_grad`

Occurrences: 1

Context: ...for param in optimizer_dict:             if param.requires_grad:                 param.register_post_accumulate_g...

[View in documentation](optimization.py_docs.md)

### `scale_parameter`

Occurrences: 12

Context: ...nally adjusts the learning rate depending on the `scale_parameter`, `relative_step` and     `warmup_init` options. ...

[View in documentation](optimization.py_docs.md)

### `schedule_func`

Occurrences: 7

Context: ...Error.     """     name = SchedulerType(name)     schedule_func = TYPE_TO_SCHEDULER_FUNCTION[name]      # If a `L...

[View in documentation](optimization.py_docs.md)

### `scheduler_dict`

Occurrences: 3

Context: ...optimizer_dict = optimizer.optimizer_dict         scheduler_dict = {}          for param in optimizer_dict:       ...

[View in documentation](optimization.py_docs.md)

### `scheduler_hook`

Occurrences: 2

Context: ...duler_specific_kwargs,             )          def scheduler_hook(param):             # Since the optimizer hook ha...

[View in documentation](optimization.py_docs.md)

### `scheduler_specific_kwargs`

Occurrences: 9

Context: ...    num_training_steps: Optional[int] = None,     scheduler_specific_kwargs: Optional[dict] = None, ):     """     Unified AP...

[View in documentation](optimization.py_docs.md)

### `step`

Occurrences: 8

Context: ...een zeroed here             scheduler_dict[param].step()          for param in optimizer_dict:          ...

[View in documentation](optimization.py_docs.md)

### `torch`

Occurrences: 40

Context: ...artial from typing import Optional, Union  import torch from torch.optim import Optimizer from torch.opti...

[View in documentation](optimization.py_docs.md)

### `torch.optim`

Occurrences: 27

Context: ... typing import Optional, Union  import torch from torch.optim import Optimizer from torch.optim.lr_scheduler im...

[View in documentation](optimization.py_docs.md)

### `torch.optim.lr_scheduler`

Occurrences: 13

Context: ...port torch from torch.optim import Optimizer from torch.optim.lr_scheduler import LambdaLR, ReduceLROnPlateau  from .trainer...

[View in documentation](optimization.py_docs.md)

### `trainer_pt_utils`

Occurrences: 1

Context: ...heduler import LambdaLR, ReduceLROnPlateau  from .trainer_pt_utils import LayerWiseDummyOptimizer, LayerWiseDummySch...

[View in documentation](optimization.py_docs.md)

### `trainer_utils`

Occurrences: 1

Context: ...WiseDummyOptimizer, LayerWiseDummyScheduler from .trainer_utils import SchedulerType from .utils import logging  ...

[View in documentation](optimization.py_docs.md)

### `transformers.optimization`

Occurrences: 1

Context: ...  scheduler as following:      ```python     from transformers.optimization import Adafactor, AdafactorSchedule      optimize...

[View in documentation](optimization.py_docs.md)

### `typing`

Occurrences: 1

Context: ...mport warnings from functools import partial from typing import Optional, Union  import torch from torch.o...

[View in documentation](optimization.py_docs.md)

### `use_first_moment`

Occurrences: 6

Context: ...         factored = len(param_shape) >= 2         use_first_moment = param_group["beta1"] is not None         return...

[View in documentation](optimization.py_docs.md)

### `warmup_init`

Occurrences: 12

Context: ...n the `scale_parameter`, `relative_step` and     `warmup_init` options. To use a manual (external) learning rat...

[View in documentation](optimization.py_docs.md)

### `warmup_lr_rate`

Occurrences: 11

Context: ..._cycles: float,     min_lr_rate: float = 0.0,     warmup_lr_rate: Optional[float] = None, ):     current_step = fl...

[View in documentation](optimization.py_docs.md)

### `warmup_type`

Occurrences: 11

Context: ..._stable_steps: int,     num_decay_steps: int,     warmup_type: str,     decay_type: str,     min_lr_ratio: floa...

[View in documentation](optimization.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...timization for BERT model."""  import math import warnings from functools import partial from typing import ...

[View in documentation](optimization.py_docs.md)

### `weight_decay`

Occurrences: 7

Context: ...or computing running averages of gradient         weight_decay (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](optimization.py_docs.md)

### `zeros_like`

Occurrences: 2

Context: ...                         state["exp_avg"] = torch.zeros_like(grad)                     if factored:           ...

[View in documentation](optimization.py_docs.md)

