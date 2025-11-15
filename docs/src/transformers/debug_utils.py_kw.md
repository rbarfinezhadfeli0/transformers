# Keywords: debug_utils.py

**File**: `src/transformers/debug_utils.py`
**Keywords extracted**: 47

---

## Keyword Index

### `DebugOption`

Occurrences: 1

Context: ...an():9.2e} ({ctx})")      return detected   class DebugOption(ExplicitEnum):     UNDERFLOW_OVERFLOW = "underflo...

[View in documentation](debug_utils.py_docs.md)

### `DebugUnderflowOverflow`

Occurrences: 7

Context: ...h   logger = logging.get_logger(__name__)   class DebugUnderflowOverflow:     """     This debug class helps detect and un...

[View in documentation](debug_utils.py_docs.md)

### `DenseReluDense`

Occurrences: 4

Context: .....]                       encoder.block.2.layer.1.DenseReluDense.wi_0 Linear     2.17e-07 4.50e+00 weight     1.79...

[View in documentation](debug_utils.py_docs.md)

### `ExplicitEnum`

Occurrences: 2

Context: ... License.  import collections  from .utils import ExplicitEnum, is_torch_available, logging   if is_torch_availa...

[View in documentation](debug_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](debug_utils.py_docs.md)

### `SelfAttention`

Occurrences: 1

Context: ...run time. e.g.:         # encoder.block.2.layer.0.SelfAttention.o         #         # for shared weights only the...

[View in documentation](debug_utils.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...s pointless to continue running             raise ValueError(                 "DebugUnderflowOverflow: inf/nan...

[View in documentation](debug_utils.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...ertain batch number has finished     """      def __init__(self, model, max_frames_to_save=21, trace_batch_n...

[View in documentation](debug_utils.py_docs.md)

### `_register_forward_hook`

Occurrences: 2

Context: ...forward_hook(self):         self.model.apply(self._register_forward_hook)      def _register_forward_hook(self, module):  ...

[View in documentation](debug_utils.py_docs.md)

### `abort_after_batch_num`

Occurrences: 9

Context: ...UnderflowOverflow(model, trace_batch_nums=[1, 3], abort_after_batch_num=3)     ```      This feature is mainly useful in ...

[View in documentation](debug_utils.py_docs.md)

### `abs_var`

Occurrences: 3

Context: ...           )   def get_abs_min_max(var, ctx):     abs_var = var.abs()     return f"{abs_var.min():8.2e} {ab...

[View in documentation](debug_utils.py_docs.md)

### `analyse_model`

Occurrences: 2

Context: ...  self.prefix = "                 "          self.analyse_model()          self.register_forward_hook()      def ...

[View in documentation](debug_utils.py_docs.md)

### `analyse_variable`

Occurrences: 7

Context: ...(v) for v in self.module_names.values())      def analyse_variable(self, var, ctx):         if torch.is_tensor(var):...

[View in documentation](debug_utils.py_docs.md)

### `batch_end_frame`

Occurrences: 2

Context: ...f"{'abs min':8} {'abs max':8} metadata")      def batch_end_frame(self):         self.expand_frame(f"{self.prefix} ...

[View in documentation](debug_utils.py_docs.md)

### `batch_number`

Occurrences: 10

Context: ... precision :      ```     Detected inf/nan during batch_number=0     Last 21 forward frames:     abs min  abs ma...

[View in documentation](debug_utils.py_docs.md)

### `batch_start_frame`

Occurrences: 3

Context: ...and_frame(f"{'not a tensor':>17} {ctx}")      def batch_start_frame(self):         self.expand_frame(f"\n\n{self.pref...

[View in documentation](debug_utils.py_docs.md)

### `collections`

Occurrences: 2

Context: ...ions and # limitations under the License.  import collections  from .utils import ExplicitEnum, is_torch_availa...

[View in documentation](debug_utils.py_docs.md)

### `create_frame`

Occurrences: 2

Context: ...number={self.batch_number - 1} ***\n\n")      def create_frame(self, module, input, output):         self.expand...

[View in documentation](debug_utils.py_docs.md)

### `debug_overflow`

Occurrences: 4

Context: ...ze the object with the model :      ```python     debug_overflow = DebugUnderflowOverflow(model)     ```      then...

[View in documentation](debug_utils.py_docs.md)

### `detect_overflow`

Occurrences: 2

Context: ...d_frame(get_abs_min_max(var, ctx))             if detect_overflow(var, ctx):                 self.detected_overflow...

[View in documentation](debug_utils.py_docs.md)

### `detected_overflow`

Occurrences: 3

Context: ...ber = 0         self.total_calls = 0         self.detected_overflow = False         self.prefix = "                 "...

[View in documentation](debug_utils.py_docs.md)

### `dump_saved_frames`

Occurrences: 2

Context: ...d_frames(self):         self.frames = []      def dump_saved_frames(self):         print(f"\nDetected inf/nan during ...

[View in documentation](debug_utils.py_docs.md)

### `expand_frame`

Occurrences: 9

Context: ...):         if frame is not None:             self.expand_frame(frame)         self.frames.append("\n".join(self....

[View in documentation](debug_utils.py_docs.md)

### `forward_hook`

Occurrences: 2

Context: ...odule):         module.register_forward_hook(self.forward_hook)      def forward_hook(self, module, input, outpu...

[View in documentation](debug_utils.py_docs.md)

### `get_abs_min_max`

Occurrences: 2

Context: ...rch.is_tensor(var):             self.expand_frame(get_abs_min_max(var, ctx))             if detect_overflow(var, ct...

[View in documentation](debug_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ..._available():     import torch   logger = logging.get_logger(__name__)   class DebugUnderflowOverflow:     """...

[View in documentation](debug_utils.py_docs.md)

### `helps`

Occurrences: 1

Context: ...ugUnderflowOverflow:     """     This debug class helps detect and understand where the model starts gett...

[View in documentation](debug_utils.py_docs.md)

### `is_tensor`

Occurrences: 1

Context: ...nalyse_variable(self, var, ctx):         if torch.is_tensor(var):             self.expand_frame(get_abs_min_m...

[View in documentation](debug_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ort collections  from .utils import ExplicitEnum, is_torch_available, logging   if is_torch_available():     import to...

[View in documentation](debug_utils.py_docs.md)

### `last_frame_of_batch`

Occurrences: 4

Context: ...or or a tuple of Tensors and non-Tensors          last_frame_of_batch = False          trace_mode = self.batch_number i...

[View in documentation](debug_utils.py_docs.md)

### `longest_module_name`

Occurrences: 1

Context: ..., m in self.model.named_modules()}         # self.longest_module_name = max(len(v) for v in self.module_names.values())...

[View in documentation](debug_utils.py_docs.md)

### `max_frames_to_save`

Occurrences: 5

Context: ...is module will throw an exception and will print `max_frames_to_save` frames that lead to this event,     each frame r...

[View in documentation](debug_utils.py_docs.md)

### `module_names`

Occurrences: 3

Context: ...hared module name will be registered         self.module_names = {m: name for name, m in self.model.named_module...

[View in documentation](debug_utils.py_docs.md)

### `name`

Occurrences: 7

Context: ...rame reporting      1. the fully qualified module name plus the class name whose `forward` was run     2...

[View in documentation](debug_utils.py_docs.md)

### `named_modules`

Occurrences: 1

Context: ...module_names = {m: name for name, m in self.model.named_modules()}         # self.longest_module_name = max(len(v...

[View in documentation](debug_utils.py_docs.md)

### `named_parameters`

Occurrences: 1

Context: ...)          # params         for name, p in module.named_parameters(recurse=False):             self.analyse_variable...

[View in documentation](debug_utils.py_docs.md)

### `register_forward_hook`

Occurrences: 3

Context: ...    "          self.analyse_model()          self.register_forward_hook()      def save_frame(self, frame=None):         ...

[View in documentation](debug_utils.py_docs.md)

### `reset_saved_frames`

Occurrences: 2

Context: ...n(self.frames))         self.frames = []      def reset_saved_frames(self):         self.frames = []      def dump_sav...

[View in documentation](debug_utils.py_docs.md)

### `save_frame`

Occurrences: 2

Context: ...()          self.register_forward_hook()      def save_frame(self, frame=None):         if frame is not None: ...

[View in documentation](debug_utils.py_docs.md)

### `torch`

Occurrences: 7

Context: ...le, logging   if is_torch_available():     import torch   logger = logging.get_logger(__name__)   class D...

[View in documentation](debug_utils.py_docs.md)

### `total_calls`

Occurrences: 3

Context: ...e = []         self.batch_number = 0         self.total_calls = 0         self.detected_overflow = False       ...

[View in documentation](debug_utils.py_docs.md)

### `tpu_metrics_debug`

Occurrences: 1

Context: ...W = "underflow_overflow"     TPU_METRICS_DEBUG = "tpu_metrics_debug" ...

[View in documentation](debug_utils.py_docs.md)

### `trace_batch_nums`

Occurrences: 7

Context: ...   debug_overflow = DebugUnderflowOverflow(model, trace_batch_nums=[1, 3])     ```      And now full batches 1 and 3...

[View in documentation](debug_utils.py_docs.md)

### `trace_frames`

Occurrences: 2

Context: ..., line):         self.frame.append(line)      def trace_frames(self):         print("\n".join(self.frames))     ...

[View in documentation](debug_utils.py_docs.md)

### `trace_mode`

Occurrences: 4

Context: ...ors          last_frame_of_batch = False          trace_mode = self.batch_number in self.trace_batch_nums     ...

[View in documentation](debug_utils.py_docs.md)

### `underflow_overflow`

Occurrences: 1

Context: ...ugOption(ExplicitEnum):     UNDERFLOW_OVERFLOW = "underflow_overflow"     TPU_METRICS_DEBUG = "tpu_metrics_debug" ...

[View in documentation](debug_utils.py_docs.md)

