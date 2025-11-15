# Keywords: benchmark_config.py

**File**: `benchmark_v2/framework/benchmark_config.py`
**Keywords extracted**: 51

---

## Keyword Index

### `BenchmarkConfig`

Occurrences: 17

Context: ...ass  logger = logging.getLogger(__name__)   class BenchmarkConfig:     """Configuration for a single benchmark scen...

[View in documentation](benchmark_config.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...: F401      KERNELIZATION_AVAILABLE = True except ImportError:     pass  logger = logging.getLogger(__name__)  ...

[View in documentation](benchmark_config.py_docs.md)

### `Mode`

Occurrences: 1

Context: ...ON_AVAILABLE = False try:     from kernels import Mode, kernelize  # noqa: F401      KERNELIZATION_AVAIL...

[View in documentation](benchmark_config.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...autotune", "max-autotune-no-cudagraphs"]      def __init__(         self,         warmup_iterations: int = 5...

[View in documentation](benchmark_config.py_docs.md)

### `adapt_configs`

Occurrences: 1

Context: ...lidity_check=skip_validity_check,         )   def adapt_configs(     configs: list[BenchmarkConfig],     warmup_i...

[View in documentation](benchmark_config.py_docs.md)

### `adapted_configs`

Occurrences: 3

Context: ...   iterator = itertools.product(*parameters)      adapted_configs = []     for warmup_iters, measurement_iters, bs,...

[View in documentation](benchmark_config.py_docs.md)

### `all_attn_implementations`

Occurrences: 2

Context: ...guration for a single benchmark scenario."""      all_attn_implementations = [         ("flash_attention_2", None),         ...

[View in documentation](benchmark_config.py_docs.md)

### `all_compiled_modes`

Occurrences: 2

Context: ...n"),         ("flex_attention", None),     ]      all_compiled_modes = [None, "default", "reduce-overhead", "max-autot...

[View in documentation](benchmark_config.py_docs.md)

### `attn_code`

Occurrences: 5

Context: ...ngth}_n{self.num_tokens_to_generate}"             attn_code = self.attn_implementation             attn_code ...

[View in documentation](benchmark_config.py_docs.md)

### `attn_implementation`

Occurrences: 29

Context: ...       num_tokens_to_generate: int = 128,         attn_implementation: str = "eager",         sdpa_backend: str | None ...

[View in documentation](benchmark_config.py_docs.md)

### `batch_size`

Occurrences: 12

Context: ...       continuous_batching: bool = False,         batch_size: int = 1,         sequence_length: int = 128,    ...

[View in documentation](benchmark_config.py_docs.md)

### `cb_on`

Occurrences: 2

Context: ...KERNELIZATION_AVAILABLE}:                     for cb_on in [False, True]:                         configs...

[View in documentation](benchmark_config.py_docs.md)

### `check_validity`

Occurrences: 2

Context: ...oat16"         self.device = "cuda"          self.check_validity(skip_validity_check)         self.name = name if ...

[View in documentation](benchmark_config.py_docs.md)

### `compile_mode`

Occurrences: 16

Context: ...         sdpa_backend: str | None = None,         compile_mode: str | None = None,         compile_options: dict...

[View in documentation](benchmark_config.py_docs.md)

### `compile_modes`

Occurrences: 2

Context: ...er modes, but we allow it for level 4             compile_modes = BenchmarkConfig.all_compiled_modes if level >= ...

[View in documentation](benchmark_config.py_docs.md)

### `compile_options`

Occurrences: 8

Context: ...         compile_mode: str | None = None,         compile_options: dict[str, Any] | None = None,         kernelize:...

[View in documentation](benchmark_config.py_docs.md)

### `compile_str`

Occurrences: 3

Context: ...attn_implementation == "sdpa" else ""             compile_str = f"compiled_{self.compile_mode}" if self.compile...

[View in documentation](benchmark_config.py_docs.md)

### `continuous_batching`

Occurrences: 14

Context: ...could heavily slow down benchmarks on AMD         continuous_batching: bool = False,         batch_size: int = 1,      ...

[View in documentation](benchmark_config.py_docs.md)

### `continuous_batching_str`

Occurrences: 3

Context: ...if self.kernelize else "unkernelized"             continuous_batching_str = "cb" if self.continuous_batching else "generate...

[View in documentation](benchmark_config.py_docs.md)

### `default_backend`

Occurrences: 3

Context: ..."sdpa" and self.sdpa_backend is None:             default_backend = "flash_attention"  # FIXME: torch has a _cur_sd...

[View in documentation](benchmark_config.py_docs.md)

### `dimensions_str`

Occurrences: 3

Context: ...elf.gpu_monitoring else "unmonitored"             dimensions_str = f"b{self.batch_size}_s{self.sequence_length}_n{...

[View in documentation](benchmark_config.py_docs.md)

### `flash_attention`

Occurrences: 4

Context: ...one),         ("sdpa", "math"),         ("sdpa", "flash_attention"),         ("flex_attention", None),     ]      a...

[View in documentation](benchmark_config.py_docs.md)

### `flex_attention`

Occurrences: 4

Context: ...),         ("sdpa", "flash_attention"),         ("flex_attention", None),     ]      all_compiled_modes = [None, "...

[View in documentation](benchmark_config.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ...lf.kernelize,         }      @classmethod     def from_dict(cls, data: dict[str, Any], skip_validity_check: b...

[View in documentation](benchmark_config.py_docs.md)

### `get_config_by_level`

Occurrences: 1

Context: ...om_dict(config))     return adapted_configs   def get_config_by_level(level: int) -> list[BenchmarkConfig]:     configs...

[View in documentation](benchmark_config.py_docs.md)

### `gpu_monitor_str`

Occurrences: 3

Context: ...ions}_i{self.measurement_iterations}"             gpu_monitor_str = "monitored" if self.gpu_monitoring else "unmoni...

[View in documentation](benchmark_config.py_docs.md)

### `gpu_monitoring`

Occurrences: 12

Context: ...        measurement_iterations: int = 20,         gpu_monitoring: bool = True,  # NOTE: you may want to disable th...

[View in documentation](benchmark_config.py_docs.md)

### `hash`

Occurrences: 1

Context: ...self.sdpa_backend = "math"      @property     def hash(self) -> str:         return hashlib.sha256(json....

[View in documentation](benchmark_config.py_docs.md)

### `hashlib`

Occurrences: 2

Context: ...import hashlib import itertools import json import logging from ...

[View in documentation](benchmark_config.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...g from typing import Any  from transformers.utils.import_utils import is_flash_attn_2_available   KERNELIZATION_...

[View in documentation](benchmark_config.py_docs.md)

### `infer_name`

Occurrences: 2

Context: ...   self.name = name if name is not None else self.infer_name()      def check_validity(self, skip_validity_che...

[View in documentation](benchmark_config.py_docs.md)

### `is_fa`

Occurrences: 3

Context: ...# FIXME: it would be better to support it         is_fa = self.attn_implementation == "flash_attention_2"...

[View in documentation](benchmark_config.py_docs.md)

### `is_flash_attn_2_available`

Occurrences: 2

Context: ... Any  from transformers.utils.import_utils import is_flash_attn_2_available   KERNELIZATION_AVAILABLE = False try:     from k...

[View in documentation](benchmark_config.py_docs.md)

### `iter_str`

Occurrences: 3

Context: ...ct or verbose."""         if compact:             iter_str = f"w{self.warmup_iterations}_i{self.measurement_...

[View in documentation](benchmark_config.py_docs.md)

### `itertools`

Occurrences: 2

Context: ...import hashlib import itertools import json import logging from typing import Any...

[View in documentation](benchmark_config.py_docs.md)

### `json`

Occurrences: 2

Context: ...import hashlib import itertools import json import logging from typing import Any  from trans...

[View in documentation](benchmark_config.py_docs.md)

### `kernelize_on`

Occurrences: 2

Context: ...     for cm in compile_modes:                 for kernelize_on in {False, KERNELIZATION_AVAILABLE}:             ...

[View in documentation](benchmark_config.py_docs.md)

### `kernelize_str`

Occurrences: 3

Context: ...le_mode is not None else "uncompiled"             kernelize_str = "kernelized" if self.kernelize else "unkerneliz...

[View in documentation](benchmark_config.py_docs.md)

### `kernels`

Occurrences: 1

Context: ...e   KERNELIZATION_AVAILABLE = False try:     from kernels import Mode, kernelize  # noqa: F401      KERNELI...

[View in documentation](benchmark_config.py_docs.md)

### `logging`

Occurrences: 2

Context: ...mport hashlib import itertools import json import logging from typing import Any  from transformers.utils.i...

[View in documentation](benchmark_config.py_docs.md)

### `measurement_iterations`

Occurrences: 12

Context: ...self,         warmup_iterations: int = 5,         measurement_iterations: int = 20,         gpu_monitoring: bool = True,  ...

[View in documentation](benchmark_config.py_docs.md)

### `measurement_iters`

Occurrences: 2

Context: ...)      adapted_configs = []     for warmup_iters, measurement_iters, bs, seqlen, ntok, monitor in iterator:         f...

[View in documentation](benchmark_config.py_docs.md)

### `num_tokens_to_generate`

Occurrences: 12

Context: ... = 1,         sequence_length: int = 128,         num_tokens_to_generate: int = 128,         attn_implementation: str = "e...

[View in documentation](benchmark_config.py_docs.md)

### `sdpa_backend`

Occurrences: 19

Context: ...      attn_implementation: str = "eager",         sdpa_backend: str | None = None,         compile_mode: str | N...

[View in documentation](benchmark_config.py_docs.md)

### `sequence_length`

Occurrences: 12

Context: ...ool = False,         batch_size: int = 1,         sequence_length: int = 128,         num_tokens_to_generate: int =...

[View in documentation](benchmark_config.py_docs.md)

### `skip_validity_check`

Occurrences: 7

Context: ...= False,         name: str | None = None,         skip_validity_check: bool = False,     ) -> None:         # Benchmark...

[View in documentation](benchmark_config.py_docs.md)

### `to_dict`

Occurrences: 3

Context: ...tr:         return hashlib.sha256(json.dumps(self.to_dict()).encode()).hexdigest()      def infer_name(self...

[View in documentation](benchmark_config.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 1

Context: ... json import logging from typing import Any  from transformers.utils.import_utils import is_flash_attn_2_available   KERNELIZATION_...

[View in documentation](benchmark_config.py_docs.md)

### `typing`

Occurrences: 1

Context: ... import itertools import json import logging from typing import Any  from transformers.utils.import_utils ...

[View in documentation](benchmark_config.py_docs.md)

### `warmup_iterations`

Occurrences: 12

Context: ...graphs"]      def __init__(         self,         warmup_iterations: int = 5,         measurement_iterations: int = 2...

[View in documentation](benchmark_config.py_docs.md)

### `warmup_iters`

Occurrences: 2

Context: ...ct(*parameters)      adapted_configs = []     for warmup_iters, measurement_iters, bs, seqlen, ntok, monitor in ...

[View in documentation](benchmark_config.py_docs.md)

