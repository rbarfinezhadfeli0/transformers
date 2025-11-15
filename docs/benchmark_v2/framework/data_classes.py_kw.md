# Keywords: data_classes.py

**File**: `benchmark_v2/framework/data_classes.py`
**Keywords extracted**: 45

---

## Keyword Index

### `BenchmarkMetadata`

Occurrences: 1

Context: ...bs_str}{padded_key}: {value}")   @dataclass class BenchmarkMetadata:     """Metadata collected for each benchmark run...

[View in documentation](data_classes.py_docs.md)

### `BenchmarkResult`

Occurrences: 2

Context: ...: self.hardware_info.to_dict(),         }   class BenchmarkResult:     """Result from a series of benchmark runs.""...

[View in documentation](data_classes.py_docs.md)

### `GPURawMetrics`

Occurrences: 3

Context: ...import numpy as np  from .hardware_metrics import GPURawMetrics, HardwareInfo   def compute_basic_statistics(meas...

[View in documentation](data_classes.py_docs.md)

### `HardwareInfo`

Occurrences: 3

Context: ... np  from .hardware_metrics import GPURawMetrics, HardwareInfo   def compute_basic_statistics(measurements: list...

[View in documentation](data_classes.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...age: str     hardware_info: HardwareInfo      def __init__(self, model_id: str, commit_id: str, branch_name:...

[View in documentation](data_classes.py_docs.md)

### `accumulate`

Occurrences: 3

Context: ...tputs = []         self.gpu_metrics = []      def accumulate(         self,         e2e_latency: float,       ...

[View in documentation](data_classes.py_docs.md)

### `add_unit_to_duration`

Occurrences: 4

Context: ...95": np.percentile(measurements, 95),     }   def add_unit_to_duration(stats: dict[str, float]) -> dict[str, str]:     f...

[View in documentation](data_classes.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...atency in self.e2e_latency]      def pprint(self, batch_size: int = 0, num_generated_tokens: int = 0, tabs: in...

[View in documentation](data_classes.py_docs.md)

### `branch_name`

Occurrences: 6

Context: ...run."""      model_id: str     timestamp: str     branch_name: str     commit_id: str     commit_message: str  ...

[View in documentation](data_classes.py_docs.md)

### `class`

Occurrences: 2

Context: ...(f"{tabs_str}{padded_key}: {value}")   @dataclass class BenchmarkMetadata:     """Metadata collected for ...

[View in documentation](data_classes.py_docs.md)

### `commit_id`

Occurrences: 6

Context: ...: str     timestamp: str     branch_name: str     commit_id: str     commit_message: str     hardware_info: H...

[View in documentation](data_classes.py_docs.md)

### `commit_message`

Occurrences: 6

Context: ...: str     branch_name: str     commit_id: str     commit_message: str     hardware_info: HardwareInfo      def __i...

[View in documentation](data_classes.py_docs.md)

### `compute_basic_statistics`

Occurrences: 5

Context: ..._metrics import GPURawMetrics, HardwareInfo   def compute_basic_statistics(measurements: list[float]) -> dict[str, float]:  ...

[View in documentation](data_classes.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...from dataclasses import dataclass from datetime import datetime, timezone from typi...

[View in documentation](data_classes.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...from dataclasses import dataclass from datetime import datetime, t...

[View in documentation](data_classes.py_docs.md)

### `datetime`

Occurrences: 3

Context: ...from dataclasses import dataclass from datetime import datetime, timezone from typing import Any ...

[View in documentation](data_classes.py_docs.md)

### `dict_to_pprint`

Occurrences: 2

Context: ...r key, value in throughput_stats.items()}         dict_to_pprint = equalize_lengths_and_collate(measurements)     ...

[View in documentation](data_classes.py_docs.md)

### `equalize_lengths_and_collate`

Occurrences: 2

Context: ...= f"{(value * 1e9):.2f}ns"     return stats   def equalize_lengths_and_collate(stats: dict[str, dict[str, str]]) -> dict[str, st...

[View in documentation](data_classes.py_docs.md)

### `from`

Occurrences: 5

Context: ...from dataclasses import dataclass from datetime import...

[View in documentation](data_classes.py_docs.md)

### `from_dict`

Occurrences: 2

Context: ... gpu_metrics,         }      @classmethod     def from_dict(cls, data: dict[str, None | int | float]) -> "Ben...

[View in documentation](data_classes.py_docs.md)

### `get_measured_itl`

Occurrences: 2

Context: ...f.token_generation_times if len(dt) > 0]      def get_measured_itl(self) -> list[float]:         return [(dt[-1] - d...

[View in documentation](data_classes.py_docs.md)

### `get_measured_ttft`

Occurrences: 2

Context: ...           )         return new_instance      def get_measured_ttft(self) -> list[float]:         return [dt[0] for d...

[View in documentation](data_classes.py_docs.md)

### `get_throughput`

Occurrences: 2

Context: ...f.token_generation_times if len(dt) > 1]      def get_throughput(self, total_generated_tokens: int) -> list[float]...

[View in documentation](data_classes.py_docs.md)

### `gpu_metrics`

Occurrences: 16

Context: ... self.shape_and_decoded_outputs = []         self.gpu_metrics = []      def accumulate(         self,         e...

[View in documentation](data_classes.py_docs.md)

### `hardware_info`

Occurrences: 4

Context: ...tr     commit_id: str     commit_message: str     hardware_info: HardwareInfo      def __init__(self, model_id: s...

[View in documentation](data_classes.py_docs.md)

### `hardware_metrics`

Occurrences: 1

Context: ...from typing import Any  import numpy as np  from .hardware_metrics import GPURawMetrics, HardwareInfo   def compute_...

[View in documentation](data_classes.py_docs.md)

### `itl_values`

Occurrences: 3

Context: ...ics(self.get_measured_ttft())),         }         itl_values = self.get_measured_itl()         if len(itl_valu...

[View in documentation](data_classes.py_docs.md)

### `max_key_length`

Occurrences: 2

Context: ...data: dict[str, str], tabs: int = 0) -> None:     max_key_length = max([len(key) for key in data.keys()])     for ...

[View in documentation](data_classes.py_docs.md)

### `max_length`

Occurrences: 2

Context: ..."med", "max", "p95"]     for key in keys:         max_length = max(len(stat[key]) for stat in stats.values()) ...

[View in documentation](data_classes.py_docs.md)

### `model_id`

Occurrences: 6

Context: ...etadata collected for each benchmark run."""      model_id: str     timestamp: str     branch_name: str     ...

[View in documentation](data_classes.py_docs.md)

### `new_instance`

Occurrences: 3

Context: ...te a new instance and accumulate the data         new_instance = cls()         for i in range(len(data["e2e_late...

[View in documentation](data_classes.py_docs.md)

### `num_generated_tokens`

Occurrences: 2

Context: ...tency]      def pprint(self, batch_size: int = 0, num_generated_tokens: int = 0, tabs: int = 0) -> None:         measure...

[View in documentation](data_classes.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...datetime, timezone from typing import Any  import numpy as np  from .hardware_metrics import GPURawMetric...

[View in documentation](data_classes.py_docs.md)

### `padded_key`

Occurrences: 2

Context: ...a.items():         tabs_str = "  " * tabs         padded_key = key.ljust(max_key_length + 1, ".")         prin...

[View in documentation](data_classes.py_docs.md)

### `pprint`

Occurrences: 1

Context: ...ncy for e2e_latency in self.e2e_latency]      def pprint(self, batch_size: int = 0, num_generated_tokens: ...

[View in documentation](data_classes.py_docs.md)

### `pretty_print_dict`

Occurrences: 2

Context: ... in keys]) for name, stat in stats.items()}   def pretty_print_dict(data: dict[str, str], tabs: int = 0) -> None:    ...

[View in documentation](data_classes.py_docs.md)

### `shape_and_decoded_output`

Occurrences: 3

Context: ...     token_generation_times: list[float],         shape_and_decoded_output: str,         gpu_metrics: GPURawMetrics | None, ...

[View in documentation](data_classes.py_docs.md)

### `shape_and_decoded_outputs`

Occurrences: 5

Context: ...relative to start of the generation)         self.shape_and_decoded_outputs = []         self.gpu_metrics = []      def accum...

[View in documentation](data_classes.py_docs.md)

### `tabs_str`

Occurrences: 2

Context: ...s()])     for key, value in data.items():         tabs_str = "  " * tabs         padded_key = key.ljust(max_...

[View in documentation](data_classes.py_docs.md)

### `throughput_stats`

Occurrences: 2

Context: ...l_values))         if batch_size > 0:             throughput_stats = compute_basic_statistics(self.get_throughput(ba...

[View in documentation](data_classes.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...     self.hardware_info = HardwareInfo()      def to_dict(self) -> dict[str, Any]:         return {        ...

[View in documentation](data_classes.py_docs.md)

### `token_generation_times`

Occurrences: 10

Context: ... None:         self.e2e_latency = []         self.token_generation_times = []  # time at which each token was generated (r...

[View in documentation](data_classes.py_docs.md)

### `total_generated_tokens`

Occurrences: 2

Context: ...mes if len(dt) > 1]      def get_throughput(self, total_generated_tokens: int) -> list[float]:         return [total_gener...

[View in documentation](data_classes.py_docs.md)

### `typing`

Occurrences: 1

Context: ...lass from datetime import datetime, timezone from typing import Any  import numpy as np  from .hardware_me...

[View in documentation](data_classes.py_docs.md)

