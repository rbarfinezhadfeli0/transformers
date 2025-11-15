# Keywords: test_optimization.py

**File**: `tests/optimization/test_optimization.py`
**Keywords extracted**: 63

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_optimization.py_docs.md)

### `LambdaScheduleWrapper`

Occurrences: 2

Context: ...ame__ != "get_constant_schedule":                 LambdaScheduleWrapper.wrap_scheduler(scheduler)  # wrap to test picklab...

[View in documentation](test_optimization.py_docs.md)

### `OptimizationTest`

Occurrences: 1

Context: ...state_dict)     return lrs   @require_torch class OptimizationTest(unittest.TestCase):     def assertListAlmostEqual...

[View in documentation](test_optimization.py_docs.md)

### `ScheduleInitTest`

Occurrences: 1

Context: ...0.4, 0.2, -0.5], tol=1e-2)   @require_torch class ScheduleInitTest(unittest.TestCase):     m = nn.Linear(50, 50) if ...

[View in documentation](test_optimization.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...step == num_steps // 2:             with tempfile.TemporaryDirectory() as tmpdirname:                 file_name = os.p...

[View in documentation](test_optimization.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...   @require_torch class OptimizationTest(unittest.TestCase):     def assertListAlmostEqual(self, list1, list...

[View in documentation](test_optimization.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...__init__(self, fn):         self.fn = fn      def __call__(self, *args, **kwargs):         return self.fn(*a...

[View in documentation](test_optimization.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...huggingface/transformers/issues/21689"""      def __init__(self, fn):         self.fn = fn      def __call__...

[View in documentation](test_optimization.py_docs.md)

### `assertListAlmostEqual`

Occurrences: 5

Context: ...lass OptimizationTest(unittest.TestCase):     def assertListAlmostEqual(self, list1, list2, tol):         self.assertEqua...

[View in documentation](test_optimization.py_docs.md)

### `clip_threshold`

Occurrences: 1

Context: ...=1e-2,             eps=(1e-30, 1e-3),             clip_threshold=1.0,             decay_rate=-0.8,             bet...

[View in documentation](test_optimization.py_docs.md)

### `common_kwargs`

Occurrences: 6

Context: ... msg=msg)      def test_schedulers(self):         common_kwargs = {"num_warmup_steps": 2, "num_training_steps": 1...

[View in documentation](test_optimization.py_docs.md)

### `decay_rate`

Occurrences: 1

Context: ...e-3),             clip_threshold=1.0,             decay_rate=-0.8,             beta1=None,             weight_...

[View in documentation](test_optimization.py_docs.md)

### `decay_type`

Occurrences: 3

Context: ...    "warmup_type": "linear",                     "decay_type": "linear",                 },             },    ...

[View in documentation](test_optimization.py_docs.md)

### `expected_learning_rates`

Occurrences: 3

Context: ...doct format         # function: (sched_args_dict, expected_learning_rates)         scheds = {             get_constant_sche...

[View in documentation](test_optimization.py_docs.md)

### `file_name`

Occurrences: 3

Context: ...mporaryDirectory() as tmpdirname:                 file_name = os.path.join(tmpdirname, "schedule.bin")       ...

[View in documentation](test_optimization.py_docs.md)

### `get_constant_schedule`

Occurrences: 3

Context: ... transformers import (         Adafactor,         get_constant_schedule,         get_constant_schedule_with_warmup,      ...

[View in documentation](test_optimization.py_docs.md)

### `get_constant_schedule_with_warmup`

Occurrences: 2

Context: ...Adafactor,         get_constant_schedule,         get_constant_schedule_with_warmup,         get_cosine_schedule_with_warmup,        ...

[View in documentation](test_optimization.py_docs.md)

### `get_cosine_schedule_with_warmup`

Occurrences: 2

Context: ...       get_constant_schedule_with_warmup,         get_cosine_schedule_with_warmup,         get_cosine_with_hard_restarts_schedule_w...

[View in documentation](test_optimization.py_docs.md)

### `get_cosine_with_hard_restarts_schedule_with_warmup`

Occurrences: 2

Context: ...         get_cosine_schedule_with_warmup,         get_cosine_with_hard_restarts_schedule_with_warmup,         get_inverse_sqrt_schedule,         get_l...

[View in documentation](test_optimization.py_docs.md)

### `get_inverse_sqrt_schedule`

Occurrences: 2

Context: ..._with_hard_restarts_schedule_with_warmup,         get_inverse_sqrt_schedule,         get_linear_schedule_with_warmup,        ...

[View in documentation](test_optimization.py_docs.md)

### `get_linear_schedule_with_warmup`

Occurrences: 2

Context: ...armup,         get_inverse_sqrt_schedule,         get_linear_schedule_with_warmup,         get_polynomial_decay_schedule_with_warmu...

[View in documentation](test_optimization.py_docs.md)

### `get_lr`

Occurrences: 3

Context: ...in range(num_steps):         lrs.append(scheduler.get_lr()[0])         scheduler.step()     return lrs   d...

[View in documentation](test_optimization.py_docs.md)

### `get_polynomial_decay_schedule_with_warmup`

Occurrences: 2

Context: ...         get_linear_schedule_with_warmup,         get_polynomial_decay_schedule_with_warmup,         get_scheduler,         get_wsd_schedule,...

[View in documentation](test_optimization.py_docs.md)

### `get_scheduler`

Occurrences: 3

Context: ...et_polynomial_decay_schedule_with_warmup,         get_scheduler,         get_wsd_schedule,     )   def unwrap_sch...

[View in documentation](test_optimization.py_docs.md)

### `get_wsd_schedule`

Occurrences: 2

Context: ...edule_with_warmup,         get_scheduler,         get_wsd_schedule,     )   def unwrap_schedule(scheduler, num_steps...

[View in documentation](test_optimization.py_docs.md)

### `is_torch_available`

Occurrences: 4

Context: ...empfile import unittest  from transformers import is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_optimization.py_docs.md)

### `load_state_dict`

Occurrences: 1

Context: ...me, weights_only=False)                 scheduler.load_state_dict(state_dict)     return lrs   @require_torch class...

[View in documentation](test_optimization.py_docs.md)

### `lr_end`

Occurrences: 1

Context: ...                 {**common_kwargs, "power": 2.0, "lr_end": 1e-7},                 [0.0, 5.0, 10.0, 7.656, ...

[View in documentation](test_optimization.py_docs.md)

### `lr_lambdas`

Occurrences: 2

Context: ...wrap_scheduler(cls, scheduler):         scheduler.lr_lambdas = list(map(cls, scheduler.lr_lambdas)) ...

[View in documentation](test_optimization.py_docs.md)

### `min_lr_ratio`

Occurrences: 1

Context: ...         {**common_kwargs, "num_decay_steps": 2, "min_lr_ratio": 0.0},                 [0.0, 5.0, 10.0, 10.0, 10...

[View in documentation](test_optimization.py_docs.md)

### `num_cycles`

Occurrences: 1

Context: ...with_warmup: (                 {**common_kwargs, "num_cycles": 2},                 [0.0, 5.0, 10.0, 8.53, 5.0,...

[View in documentation](test_optimization.py_docs.md)

### `num_decay_steps`

Occurrences: 4

Context: ...sd_schedule: (                 {**common_kwargs, "num_decay_steps": 2, "min_lr_ratio": 0.0},                 [0.0, ...

[View in documentation](test_optimization.py_docs.md)

### `num_steps`

Occurrences: 9

Context: ..._schedule,     )   def unwrap_schedule(scheduler, num_steps=10):     lrs = []     for _ in range(num_steps): ...

[View in documentation](test_optimization.py_docs.md)

### `num_training_steps`

Occurrences: 5

Context: ...         common_kwargs = {"num_warmup_steps": 2, "num_training_steps": 10}         # schedulers doct format         # ...

[View in documentation](test_optimization.py_docs.md)

### `num_warmup_steps`

Occurrences: 7

Context: ... test_schedulers(self):         common_kwargs = {"num_warmup_steps": 2, "num_training_steps": 10}         # schedule...

[View in documentation](test_optimization.py_docs.md)

### `relative_step`

Occurrences: 1

Context: ...1=None,             weight_decay=0.0,             relative_step=False,             scale_parameter=False,        ...

[View in documentation](test_optimization.py_docs.md)

### `require_torch`

Occurrences: 3

Context: ..._available from transformers.testing_utils import require_torch   if is_torch_available():     import torch     f...

[View in documentation](test_optimization.py_docs.md)

### `requires_grad`

Occurrences: 2

Context: ...elf):         w = torch.tensor([0.1, -0.2, -0.1], requires_grad=True)         target = torch.tensor([0.4, 0.2, -0...

[View in documentation](test_optimization.py_docs.md)

### `scale_parameter`

Occurrences: 1

Context: ...0.0,             relative_step=False,             scale_parameter=False,             warmup_init=False,         )  ...

[View in documentation](test_optimization.py_docs.md)

### `sched_args_dict`

Occurrences: 1

Context: ...    # schedulers doct format         # function: (sched_args_dict, expected_learning_rates)         scheds = {     ...

[View in documentation](test_optimization.py_docs.md)

### `scheduler_func`

Occurrences: 6

Context: ...10.0, 5.0],             ),         }          for scheduler_func, data in scheds.items():             kwargs, expe...

[View in documentation](test_optimization.py_docs.md)

### `scheduler_specific_kwargs`

Occurrences: 3

Context: ...       "num_training_steps": 10,                 "scheduler_specific_kwargs": {                     "num_decay_steps": 2,    ...

[View in documentation](test_optimization.py_docs.md)

### `state_dict`

Occurrences: 3

Context: ...hedule.bin")                 torch.save(scheduler.state_dict(), file_name)                  state_dict = torch...

[View in documentation](test_optimization.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...limitations under the License.   import os import tempfile import unittest  from transformers import is_torc...

[View in documentation](test_optimization.py_docs.md)

### `test_adafactor`

Occurrences: 1

Context: ...(w.tolist(), [0.4, 0.2, -0.5], tol=1e-2)      def test_adafactor(self):         w = torch.tensor([0.1, -0.2, -0.1]...

[View in documentation](test_optimization.py_docs.md)

### `test_adam_w`

Occurrences: 1

Context: ... self.assertAlmostEqual(a, b, delta=tol)      def test_adam_w(self):         w = torch.tensor([0.1, -0.2, -0.1]...

[View in documentation](test_optimization.py_docs.md)

### `test_get_scheduler`

Occurrences: 1

Context: ...or {scheduler_func} in save and reload")      def test_get_scheduler(self):         test_params = [             {     ...

[View in documentation](test_optimization.py_docs.md)

### `test_params`

Occurrences: 2

Context: ...load")      def test_get_scheduler(self):         test_params = [             {                 "name": "warmup...

[View in documentation](test_optimization.py_docs.md)

### `test_schedulers`

Occurrences: 1

Context: ...ertAlmostEqual(a, b, delta=tol, msg=msg)      def test_schedulers(self):         common_kwargs = {"num_warmup_steps...

[View in documentation](test_optimization.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import require_torch   if is_torch_available():  ...

[View in documentation](test_optimization.py_docs.md)

### `torch`

Occurrences: 10

Context: ...quire_torch   if is_torch_available():     import torch     from torch import nn      from transformers i...

[View in documentation](test_optimization.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...  import os import tempfile import unittest  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_optimization.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import require_torch   if is_torch_available():  ...

[View in documentation](test_optimization.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...r the License.   import os import tempfile import unittest  from transformers import is_torch_available from...

[View in documentation](test_optimization.py_docs.md)

### `unwrap_and_save_reload_schedule`

Occurrences: 2

Context: ...0])         scheduler.step()     return lrs   def unwrap_and_save_reload_schedule(scheduler, num_steps=10):     lrs = []     for st...

[View in documentation](test_optimization.py_docs.md)

### `unwrap_schedule`

Occurrences: 2

Context: ..._scheduler,         get_wsd_schedule,     )   def unwrap_schedule(scheduler, num_steps=10):     lrs = []     for _ ...

[View in documentation](test_optimization.py_docs.md)

### `warmup_init`

Occurrences: 1

Context: ...e,             scale_parameter=False,             warmup_init=False,         )         for _ in range(1000):   ...

[View in documentation](test_optimization.py_docs.md)

### `warmup_stable_decay`

Occurrences: 3

Context: ...params = [             {                 "name": "warmup_stable_decay",                 "optimizer": self.optimizer,   ...

[View in documentation](test_optimization.py_docs.md)

### `warmup_type`

Occurrences: 3

Context: ...       "num_decay_steps": 2,                     "warmup_type": "linear",                     "decay_type": "li...

[View in documentation](test_optimization.py_docs.md)

### `weight_decay`

Occurrences: 2

Context: ...ptimizer = torch.optim.AdamW(params=[w], lr=2e-1, weight_decay=0.0)         for _ in range(100):             los...

[View in documentation](test_optimization.py_docs.md)

### `weights_only`

Occurrences: 1

Context: ...               state_dict = torch.load(file_name, weights_only=False)                 scheduler.load_state_dict(...

[View in documentation](test_optimization.py_docs.md)

### `wrap_scheduler`

Occurrences: 2

Context: ..._schedule":                 LambdaScheduleWrapper.wrap_scheduler(scheduler)  # wrap to test picklability of the sc...

[View in documentation](test_optimization.py_docs.md)

### `zero_grad`

Occurrences: 2

Context: ...timizer.step()             w.grad.detach_()  # No zero_grad() function on simple tensors. we do it ourselves....

[View in documentation](test_optimization.py_docs.md)

