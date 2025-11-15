# Keywords: hardware_metrics.py

**File**: `benchmark_v2/framework/hardware_metrics.py`
**Keywords extracted**: 61

---

## Keyword Index

### `Enum`

Occurrences: 2

Context: ...rom dataclasses import dataclass from enum import Enum from logging import Logger  import gpustat import...

[View in documentation](hardware_metrics.py_docs.md)

### `GPUMonitor`

Occurrences: 1

Context: ... GPU utilization during benchmark execution class GPUMonitor:     """Monitor GPU utilization during benchmark ...

[View in documentation](hardware_metrics.py_docs.md)

### `GPUMonitoringStatus`

Occurrences: 4

Context: ...le data classes to hold the raw GPU metrics class GPUMonitoringStatus(Enum):     """Status of GPU monitoring."""      S...

[View in documentation](hardware_metrics.py_docs.md)

### `GPUStatsCollector`

Occurrences: 2

Context: ...float(gpu_stats["memory.used"]) / 1024**3   class GPUStatsCollector:     """A class to get statistics about the GPU. ...

[View in documentation](hardware_metrics.py_docs.md)

### `HardwareInfo`

Occurrences: 1

Context: ...  return device_name, device_memory_total   class HardwareInfo:     """A class to hold information about the har...

[View in documentation](hardware_metrics.py_docs.md)

### `Logger`

Occurrences: 2

Context: ...taclass from enum import Enum from logging import Logger  import gpustat import psutil import torch   # Da...

[View in documentation](hardware_metrics.py_docs.md)

### `NotImplementedError`

Occurrences: 1

Context: ...used of the GPU, both in percent"""         raise NotImplementedError("This method is meant to be monkey patched during...

[View in documentation](hardware_metrics.py_docs.md)

### `RuntimeError`

Occurrences: 2

Context: ..._nvidia_gpu_stats         else:             raise RuntimeError(f"Unsupported GPU: {self.device_name}")      def ...

[View in documentation](hardware_metrics.py_docs.md)

### `__init__`

Occurrences: 4

Context: ... hold information about the hardware."""      def __init__(self) -> None:         # Retrieve GPU stats      ...

[View in documentation](hardware_metrics.py_docs.md)

### `_monitor_loop`

Occurrences: 2

Context: ...       self.thread = threading.Thread(target=self._monitor_loop)         self.thread.start()         self.logger....

[View in documentation](hardware_metrics.py_docs.md)

### `card_id`

Occurrences: 2

Context: ...utput.decode("utf-8"))     gpu_stats = [         (card_id, stats["GPU use (%)"], stats["VRAM Total Used Mem...

[View in documentation](hardware_metrics.py_docs.md)

### `check_output`

Occurrences: 1

Context: ...th in percent"""     rocm_smi_output = subprocess.check_output(["rocm-smi", "--json", "--showuse", "--showmeminf...

[View in documentation](hardware_metrics.py_docs.md)

### `class`

Occurrences: 9

Context: ...mport gpustat import psutil import torch   # Data class to hold the hardware information def get_device_n...

[View in documentation](hardware_metrics.py_docs.md)

### `cpu_count`

Occurrences: 2

Context: ...etrieve general hardware information         self.cpu_count = psutil.cpu_count()         self.memory_total_mb...

[View in documentation](hardware_metrics.py_docs.md)

### `cuda_version`

Occurrences: 2

Context: ...) and torch.cuda.is_available():             self.cuda_version = torch.version.cuda         else:             se...

[View in documentation](hardware_metrics.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...ort threading import time from dataclasses import dataclass from enum import Enum from logging import Logger ...

[View in documentation](hardware_metrics.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...cess import sys import threading import time from dataclasses import dataclass from enum import Enum from loggi...

[View in documentation](hardware_metrics.py_docs.md)

### `device_count`

Occurrences: 2

Context: ...__)          self.num_available_gpus = torch.cuda.device_count()         if self.num_available_gpus == 0:       ...

[View in documentation](hardware_metrics.py_docs.md)

### `device_memory_total`

Occurrences: 3

Context: ...me = torch.cuda.get_device_properties(0).name     device_memory_total = torch.cuda.get_device_properties(0).total_memor...

[View in documentation](hardware_metrics.py_docs.md)

### `device_name`

Occurrences: 6

Context: ...eturns the name and memory total of GPU 0."""     device_name = torch.cuda.get_device_properties(0).name     de...

[View in documentation](hardware_metrics.py_docs.md)

### `enum`

Occurrences: 1

Context: ...mport time from dataclasses import dataclass from enum import Enum from logging import Logger  import gp...

[View in documentation](hardware_metrics.py_docs.md)

### `from`

Occurrences: 3

Context: ...ubprocess import sys import threading import time from dataclasses import dataclass from enum import Enu...

[View in documentation](hardware_metrics.py_docs.md)

### `get_amd_gpu_stats`

Occurrences: 2

Context: ... # Functions to get information about the GPU def get_amd_gpu_stats() -> tuple[int, float]:     """Returns the utiliz...

[View in documentation](hardware_metrics.py_docs.md)

### `get_device_name_and_memory_total`

Occurrences: 3

Context: ...# Data class to hold the hardware information def get_device_name_and_memory_total() -> tuple[str, float]:     """Returns the name a...

[View in documentation](hardware_metrics.py_docs.md)

### `get_device_properties`

Occurrences: 2

Context: ...y total of GPU 0."""     device_name = torch.cuda.get_device_properties(0).name     device_memory_total = torch.cuda.get_...

[View in documentation](hardware_metrics.py_docs.md)

### `get_measurements`

Occurrences: 1

Context: ...(f"Unsupported GPU: {self.device_name}")      def get_measurements(self) -> tuple[int, float]:         """Get the ut...

[View in documentation](hardware_metrics.py_docs.md)

### `get_nvidia_gpu_stats`

Occurrences: 2

Context: ...ts[0][1]), float(gpu_stats[0][2]) / 1024**3   def get_nvidia_gpu_stats() -> tuple[int, float]:     """Returns the utiliz...

[View in documentation](hardware_metrics.py_docs.md)

### `get_utilization_and_memory_used`

Occurrences: 4

Context: ...ame_and_memory_total()         # Monkey patch the get_utilization_and_memory_used method based on the GPU type         if "amd" in ...

[View in documentation](hardware_metrics.py_docs.md)

### `gpu_memory_total_gb`

Occurrences: 4

Context: ...tats         try:             self.gpu_name, self.gpu_memory_total_gb = get_device_name_and_memory_total()         exce...

[View in documentation](hardware_metrics.py_docs.md)

### `gpu_memory_used`

Occurrences: 3

Context: ...()         self.gpu_utilization = []         self.gpu_memory_used = []         self.timestamps = []         self.th...

[View in documentation](hardware_metrics.py_docs.md)

### `gpu_name`

Occurrences: 4

Context: ... Retrieve GPU stats         try:             self.gpu_name, self.gpu_memory_total_gb = get_device_name_and_m...

[View in documentation](hardware_metrics.py_docs.md)

### `gpu_stats`

Occurrences: 11

Context: ...json", "--showuse", "--showmeminfo", "VRAM"])     gpu_stats = json.loads(rocm_smi_output.decode("utf-8"))    ...

[View in documentation](hardware_metrics.py_docs.md)

### `gpu_stats_getter`

Occurrences: 2

Context: ...cted by torch.cuda.device_count().")         self.gpu_stats_getter = GPUStatsCollector()      def start(self):      ...

[View in documentation](hardware_metrics.py_docs.md)

### `gpu_utilization`

Occurrences: 5

Context: ... self.stop_event = threading.Event()         self.gpu_utilization = []         self.gpu_memory_used = []         se...

[View in documentation](hardware_metrics.py_docs.md)

### `gpustat`

Occurrences: 2

Context: ...um import Enum from logging import Logger  import gpustat import psutil import torch   # Data class to hold...

[View in documentation](hardware_metrics.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...         if hasattr(torch, "cuda") and torch.cuda.is_available():             self.cuda_version = torch.version....

[View in documentation](hardware_metrics.py_docs.md)

### `is_set`

Occurrences: 1

Context: ...mmunication."""         while not self.stop_event.is_set():             utilization, memory_used = self.gp...

[View in documentation](hardware_metrics.py_docs.md)

### `json`

Occurrences: 3

Context: ...import json import logging import subprocess import sys impor...

[View in documentation](hardware_metrics.py_docs.md)

### `logging`

Occurrences: 3

Context: ...import json import logging import subprocess import sys import threading imp...

[View in documentation](hardware_metrics.py_docs.md)

### `memory_total_mb`

Occurrences: 1

Context: ... self.cpu_count = psutil.cpu_count()         self.memory_total_mb = int(psutil.virtual_memory().total / (1024 * 102...

[View in documentation](hardware_metrics.py_docs.md)

### `memory_used`

Occurrences: 6

Context: ..."      utilization: list[float]  # in percent     memory_used: list[float]  # in GB     timestamps: list[float]...

[View in documentation](hardware_metrics.py_docs.md)

### `monitoring_status`

Occurrences: 5

Context: ... seconds     timestamp_0: float  # in seconds     monitoring_status: GPUMonitoringStatus      def to_dict(self) -> di...

[View in documentation](hardware_metrics.py_docs.md)

### `new_query`

Occurrences: 1

Context: ...cent"""     gpu_stats = gpustat.GPUStatCollection.new_query()     gpu_stats = gpu_stats[0]     return int(gpu...

[View in documentation](hardware_metrics.py_docs.md)

### `no_gpus_available`

Occurrences: 1

Context: ...s"     FAILED = "failed"     NO_GPUS_AVAILABLE = "no_gpus_available"     NO_SAMPLES_COLLECTED = "no_samples_collected...

[View in documentation](hardware_metrics.py_docs.md)

### `no_samples_collected`

Occurrences: 1

Context: ...= "no_gpus_available"     NO_SAMPLES_COLLECTED = "no_samples_collected"   @dataclass class GPURawMetrics:     """Raw val...

[View in documentation](hardware_metrics.py_docs.md)

### `num_available_gpus`

Occurrences: 2

Context: ...ne else logging.getLogger(__name__)          self.num_available_gpus = torch.cuda.device_count()         if self.num_a...

[View in documentation](hardware_metrics.py_docs.md)

### `psutil`

Occurrences: 3

Context: ...from logging import Logger  import gpustat import psutil import torch   # Data class to hold the hardware ...

[View in documentation](hardware_metrics.py_docs.md)

### `python_version`

Occurrences: 3

Context: ...rieve python, torch and CUDA version         self.python_version = f"{sys.version.split()[0]}"         self.torch_...

[View in documentation](hardware_metrics.py_docs.md)

### `rocm_smi_output`

Occurrences: 2

Context: ...memory used of an AMD GPU, both in percent"""     rocm_smi_output = subprocess.check_output(["rocm-smi", "--json", ...

[View in documentation](hardware_metrics.py_docs.md)

### `sample_interval_sec`

Occurrences: 4

Context: ...g benchmark execution."""      def __init__(self, sample_interval_sec: float = 0.1, logger: Logger | None = None):     ...

[View in documentation](hardware_metrics.py_docs.md)

### `start`

Occurrences: 2

Context: ...f.gpu_stats_getter = GPUStatsCollector()      def start(self):         """Start monitoring GPU metrics.""...

[View in documentation](hardware_metrics.py_docs.md)

### `stop_and_collect`

Occurrences: 1

Context: ...f.logger.debug("GPU monitoring started")      def stop_and_collect(self) -> GPURawMetrics:         """Stop monitorin...

[View in documentation](hardware_metrics.py_docs.md)

### `stop_event`

Occurrences: 4

Context: ... the stop event to enable monitoring         self.stop_event = threading.Event()         self.gpu_utilization ...

[View in documentation](hardware_metrics.py_docs.md)

### `subprocess`

Occurrences: 2

Context: ...import json import logging import subprocess import sys import threading import time from data...

[View in documentation](hardware_metrics.py_docs.md)

### `threading`

Occurrences: 4

Context: ...mport logging import subprocess import sys import threading import time from dataclasses import dataclass fro...

[View in documentation](hardware_metrics.py_docs.md)

### `time`

Occurrences: 3

Context: ...ort subprocess import sys import threading import time from dataclasses import dataclass from enum impor...

[View in documentation](hardware_metrics.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ....virtual_memory().total / (1024 * 1024))      def to_dict(self) -> dict[str, None | int | float | str]:    ...

[View in documentation](hardware_metrics.py_docs.md)

### `torch`

Occurrences: 10

Context: ...mport Logger  import gpustat import psutil import torch   # Data class to hold the hardware information d...

[View in documentation](hardware_metrics.py_docs.md)

### `torch_version`

Occurrences: 3

Context: ...ersion = f"{sys.version.split()[0]}"         self.torch_version = torch.__version__         if hasattr(torch, "cu...

[View in documentation](hardware_metrics.py_docs.md)

### `total_memory`

Occurrences: 1

Context: ...emory_total = torch.cuda.get_device_properties(0).total_memory / 1024**3     return device_name, device_memory_t...

[View in documentation](hardware_metrics.py_docs.md)

### `virtual_memory`

Occurrences: 1

Context: ...count()         self.memory_total_mb = int(psutil.virtual_memory().total / (1024 * 1024))      def to_dict(self) -...

[View in documentation](hardware_metrics.py_docs.md)

