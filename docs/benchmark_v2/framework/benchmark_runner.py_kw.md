# Keywords: benchmark_runner.py

**File**: `benchmark_v2/framework/benchmark_runner.py`
**Keywords extracted**: 179

---

## Keyword Index

### `AttributeError`

Occurrences: 1

Context: ... backend_map.get(backend_name.lower())     except AttributeError:         # torch.nn.attention.SDPBackend not avai...

[View in documentation](benchmark_runner.py_docs.md)

### `AutoTokenizer`

Occurrences: 2

Context: ...ansformers import (     AutoModelForCausalLM,     AutoTokenizer,     CompileConfig,     GenerationConfig,     Gen...

[View in documentation](benchmark_runner.py_docs.md)

### `BaseStreamer`

Occurrences: 2

Context: ..., ) from transformers.generation.streamers import BaseStreamer  from .benchmark_config import BenchmarkConfig fr...

[View in documentation](benchmark_runner.py_docs.md)

### `BenchmarkConfig`

Occurrences: 4

Context: ...mport BaseStreamer  from .benchmark_config import BenchmarkConfig from .data_classes import BenchmarkMetadata, Benc...

[View in documentation](benchmark_runner.py_docs.md)

### `BenchmarkMetadata`

Occurrences: 2

Context: ... import BenchmarkConfig from .data_classes import BenchmarkMetadata, BenchmarkResult, GPURawMetrics, pretty_print_dic...

[View in documentation](benchmark_runner.py_docs.md)

### `BenchmarkResult`

Occurrences: 2

Context: ...nfig from .data_classes import BenchmarkMetadata, BenchmarkResult, GPURawMetrics, pretty_print_dict from .hardware_...

[View in documentation](benchmark_runner.py_docs.md)

### `BenchmarkRunner`

Occurrences: 1

Context: ...()         else:             return value   class BenchmarkRunner:     """Main benchmark runner that coordinates be...

[View in documentation](benchmark_runner.py_docs.md)

### `BenchmarkStreamer`

Occurrences: 2

Context: ...torch.cuda.synchronize()     gc.collect()   class BenchmarkStreamer(BaseStreamer):     def __init__(self, **kwargs) -...

[View in documentation](benchmark_runner.py_docs.md)

### `CompileConfig`

Occurrences: 2

Context: ...     AutoModelForCausalLM,     AutoTokenizer,     CompileConfig,     GenerationConfig,     GenerationMixin, ) fro...

[View in documentation](benchmark_runner.py_docs.md)

### `Dataset`

Occurrences: 2

Context: ...ing import Any  import torch from datasets import Dataset from huggingface_hub import HfApi from tqdm impor...

[View in documentation](benchmark_runner.py_docs.md)

### `FxGraphCache`

Occurrences: 2

Context: ...he         if hasattr(torch._inductor.codecache, "FxGraphCache"):             torch._inductor.codecache.FxGraphC...

[View in documentation](benchmark_runner.py_docs.md)

### `GPUMonitor`

Occurrences: 4

Context: ..., pretty_print_dict from .hardware_metrics import GPUMonitor   try:     from kernels import Mode, kernelize  #...

[View in documentation](benchmark_runner.py_docs.md)

### `GenerationConfig`

Occurrences: 3

Context: ...usalLM,     AutoTokenizer,     CompileConfig,     GenerationConfig,     GenerationMixin, ) from transformers.generat...

[View in documentation](benchmark_runner.py_docs.md)

### `GenerationMixin`

Occurrences: 2

Context: ...zer,     CompileConfig,     GenerationConfig,     GenerationMixin, ) from transformers.generation.streamers import ...

[View in documentation](benchmark_runner.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ...tasets import Dataset from huggingface_hub import HfApi from tqdm import trange  from transformers import...

[View in documentation](benchmark_runner.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...rnels import Mode, kernelize  # noqa: F401 except ImportError:     kernelize = None     Mode = None   DEFAULT_P...

[View in documentation](benchmark_runner.py_docs.md)

### `Mode`

Occurrences: 4

Context: ... import GPUMonitor   try:     from kernels import Mode, kernelize  # noqa: F401 except ImportError:     ...

[View in documentation](benchmark_runner.py_docs.md)

### `ProfilerActivity`

Occurrences: 2

Context: ...r.profile(             activities=[torch.profiler.ProfilerActivity.CPU, torch.profiler.ProfilerActivity.CUDA],      ...

[View in documentation](benchmark_runner.py_docs.md)

### `PyCodeCache`

Occurrences: 3

Context: ...or.codecache.FxGraphCache.clear()         # Clear PyCodeCache         if hasattr(torch._inductor.codecache, "Py...

[View in documentation](benchmark_runner.py_docs.md)

### `Queue`

Occurrences: 2

Context: ...t from datetime import datetime from queue import Queue from typing import Any  import torch from dataset...

[View in documentation](benchmark_runner.py_docs.md)

### `RuntimeError`

Occurrences: 3

Context: ...nager.is_running():                         raise RuntimeError("Generation thread exited unexpectedly")         ...

[View in documentation](benchmark_runner.py_docs.md)

### `StopIteration`

Occurrences: 1

Context: ...  if value == self.stop_signal:             raise StopIteration()         else:             return value   class ...

[View in documentation](benchmark_runner.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...s = Dataset.from_list(rows)         with tempfile.TemporaryDirectory() as tmp:             jsonl_path = os.path.join(t...

[View in documentation](benchmark_runner.py_docs.md)

### `TritonFuture`

Occurrences: 4

Context: ...decache.PyCodeCache.cache_clear()         # Clear TritonFuture cache (for async compilation)         if hasattr(...

[View in documentation](benchmark_runner.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...  if PUSH_TO_HUB_TOKEN is None:             raise ValueError(                 "PUSH_TO_HUB_TOKEN is not set, c...

[View in documentation](benchmark_runner.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...   class BenchmarkStreamer(BaseStreamer):     def __init__(self, **kwargs) -> None:         self.timeout = k...

[View in documentation](benchmark_runner.py_docs.md)

### `__iter__`

Occurrences: 1

Context: ...   self.text_queue.put(self.stop_signal)      def __iter__(self):         return self      def __next__(self...

[View in documentation](benchmark_runner.py_docs.md)

### `__next__`

Occurrences: 1

Context: ... def __iter__(self):         return self      def __next__(self):         value = self.text_queue.get(timeou...

[View in documentation](benchmark_runner.py_docs.md)

### `add_requests`

Occurrences: 1

Context: ....inputs["input_ids"].tolist()             manager.add_requests(inputs, max_new_tokens=max_new_tokens, streaming=...

[View in documentation](benchmark_runner.py_docs.md)

### `all_results`

Occurrences: 10

Context: ...odel ID and list of benchmark configs."""         all_results = {}         timestamp = datetime.now().strftime(...

[View in documentation](benchmark_runner.py_docs.md)

### `attn_implementation`

Occurrences: 3

Context: ...om_pretrained(             model_id, dtype=dtype, attn_implementation=config.attn_implementation, generation_config=gen...

[View in documentation](benchmark_runner.py_docs.md)

### `backend_map`

Occurrences: 2

Context: ...me is None:         return None      try:         backend_map = {             "math": torch.nn.attention.SDPBac...

[View in documentation](benchmark_runner.py_docs.md)

### `backend_name`

Occurrences: 3

Context: ...it_hash.readline().strip()   def get_sdpa_backend(backend_name: str | None) -> torch.nn.attention.SDPBackend | N...

[View in documentation](benchmark_runner.py_docs.md)

### `base_path`

Occurrences: 2

Context: ...s=re.DOTALL)   def get_git_revision() -> str:     base_path = pathlib.Path(__file__).parent.parent.parent    ...

[View in documentation](benchmark_runner.py_docs.md)

### `batch_size`

Occurrences: 4

Context: ...            [DEFAULT_PROMPT for _ in range(config.batch_size)],             return_tensors="pt",             m...

[View in documentation](benchmark_runner.py_docs.md)

### `benchmark_config`

Occurrences: 1

Context: ...s.generation.streamers import BaseStreamer  from .benchmark_config import BenchmarkConfig from .data_classes import ...

[View in documentation](benchmark_runner.py_docs.md)

### `benchmark_config_hash`

Occurrences: 1

Context: ...lts.items():             row = {                 "benchmark_config_hash": cfg_hash,                 "config": entry["conf...

[View in documentation](benchmark_runner.py_docs.md)

### `benchmark_configs`

Occurrences: 3

Context: ...rks(         self,         model_id: str,         benchmark_configs: list[BenchmarkConfig],         num_tokens_to_pro...

[View in documentation](benchmark_runner.py_docs.md)

### `benchmark_results`

Occurrences: 1

Context: ...join(os.path.dirname(os.path.dirname(__file__)), "benchmark_results")         self.output_dir = output_dir         se...

[View in documentation](benchmark_runner.py_docs.md)

### `benchmark_run_`

Occurrences: 1

Context: ...imestamp else timestamp             file_name = f"benchmark_run_{timestamp}.jsonl"             api.upload_file(   ...

[View in documentation](benchmark_runner.py_docs.md)

### `branch_name`

Occurrences: 5

Context: ...r,         output_dir: str | None = None,         branch_name: str | None = None,         commit_id: str | None...

[View in documentation](benchmark_runner.py_docs.md)

### `cache_clear`

Occurrences: 1

Context: ...            torch._inductor.codecache.PyCodeCache.cache_clear()         # Clear TritonFuture cache (for async c...

[View in documentation](benchmark_runner.py_docs.md)

### `cache_implementation`

Occurrences: 1

Context: ...ns=config.compile_options)             gen_config.cache_implementation = "static"          # Load model         self.log...

[View in documentation](benchmark_runner.py_docs.md)

### `cfg_hash`

Occurrences: 7

Context: ...o dict         converted_results = {}         for cfg_hash in results.keys():             converted_results[...

[View in documentation](benchmark_runner.py_docs.md)

### `cleanup`

Occurrences: 2

Context: ...elf.model: GenerationMixin | None = None      def cleanup(self) -> None:         del self.model         sel...

[View in documentation](benchmark_runner.py_docs.md)

### `commit_id`

Occurrences: 6

Context: ...,         branch_name: str | None = None,         commit_id: str | None = None,         commit_message: str |...

[View in documentation](benchmark_runner.py_docs.md)

### `commit_message`

Occurrences: 5

Context: ...ne,         commit_id: str | None = None,         commit_message: str | None = None,     ) -> None:         # Thos...

[View in documentation](benchmark_runner.py_docs.md)

### `compact_content`

Occurrences: 2

Context: ...# Remove extra whitespace but keep commas         compact_content = re.sub(r"\s+", " ", content).strip()         re...

[View in documentation](benchmark_runner.py_docs.md)

### `compact_json_numeric_arrays`

Occurrences: 2

Context: ...OKEN = os.getenv("PUSH_TO_HUB_TOKEN", None)   def compact_json_numeric_arrays(data: dict):     # Match arrays that contain only...

[View in documentation](benchmark_runner.py_docs.md)

### `compile_config`

Occurrences: 1

Context: ....compile_mode is not None:             gen_config.compile_config = CompileConfig(mode=config.compile_mode, options...

[View in documentation](benchmark_runner.py_docs.md)

### `compile_mode`

Occurrences: 2

Context: ...       # Prepare compile config         if config.compile_mode is not None:             gen_config.compile_confi...

[View in documentation](benchmark_runner.py_docs.md)

### `compile_options`

Occurrences: 1

Context: ...leConfig(mode=config.compile_mode, options=config.compile_options)             gen_config.cache_implementation = "s...

[View in documentation](benchmark_runner.py_docs.md)

### `config_name`

Occurrences: 2

Context: ...rofile_generate(self, num_tokens_to_profile: int, config_name: str) -> None:         """Profile the latency of ...

[View in documentation](benchmark_runner.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ...athlib import re import tempfile import time from contextlib import nullcontext from datetime import datetime ...

[View in documentation](benchmark_runner.py_docs.md)

### `continuous_batching`

Occurrences: 1

Context: ... generate_fn = self.time_generate_batch if config.continuous_batching else self.time_generate             flush_memory(...

[View in documentation](benchmark_runner.py_docs.md)

### `converted_results`

Occurrences: 3

Context: ...ename)          # Convert results to dict         converted_results = {}         for cfg_hash in results.keys():     ...

[View in documentation](benchmark_runner.py_docs.md)

### `cudnn_attention`

Occurrences: 1

Context: ...tion.SDPBackend.EFFICIENT_ATTENTION,             "cudnn_attention": torch.nn.attention.SDPBackend.CUDNN_ATTENTION, ...

[View in documentation](benchmark_runner.py_docs.md)

### `data_classes`

Occurrences: 1

Context: ...om .benchmark_config import BenchmarkConfig from .data_classes import BenchmarkMetadata, BenchmarkResult, GPURaw...

[View in documentation](benchmark_runner.py_docs.md)

### `dataset_id`

Occurrences: 5

Context: ...eturn filepath      def push_results_to_hub(self, dataset_id: str, results: dict[Any, Any], timestamp: str) ->...

[View in documentation](benchmark_runner.py_docs.md)

### `datasets`

Occurrences: 1

Context: ...t Queue from typing import Any  import torch from datasets import Dataset from huggingface_hub import HfApi ...

[View in documentation](benchmark_runner.py_docs.md)

### `datetime`

Occurrences: 5

Context: ...port time from contextlib import nullcontext from datetime import datetime from queue import Queue from typi...

[View in documentation](benchmark_runner.py_docs.md)

### `decoded_output`

Occurrences: 4

Context: ... if gpu_monitor is not None else None             decoded_output = self.tokenizer.decode(                 [res.gen...

[View in documentation](benchmark_runner.py_docs.md)

### `do_sample`

Occurrences: 2

Context: ...       gen_config = GenerationConfig(             do_sample=False, top_p=1.0, temperature=1.0, max_new_tokens...

[View in documentation](benchmark_runner.py_docs.md)

### `efficient_attention`

Occurrences: 1

Context: ...ttention.SDPBackend.FLASH_ATTENTION,             "efficient_attention": torch.nn.attention.SDPBackend.EFFICIENT_ATTENTI...

[View in documentation](benchmark_runner.py_docs.md)

### `empty_cache`

Occurrences: 1

Context: ... if torch.cuda.is_available():         torch.cuda.empty_cache()         torch.cuda.synchronize()     gc.collect...

[View in documentation](benchmark_runner.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...                 json_lines.append(json.dumps(ex, ensure_ascii=False))                 f.write("\n".join(json_li...

[View in documentation](benchmark_runner.py_docs.md)

### `eos_token`

Occurrences: 1

Context: ... open-ended generation             self.tokenizer.eos_token = self.tokenizer.pad_token             self._setu...

[View in documentation](benchmark_runner.py_docs.md)

### `eos_token_id`

Occurrences: 2

Context: ...       max_new_tokens=max_new_tokens,             eos_token_id=self.tokenizer.eos_token_id,             pad_toke...

[View in documentation](benchmark_runner.py_docs.md)

### `exist_ok`

Occurrences: 3

Context: ...mmit_message         os.makedirs(self.output_dir, exist_ok=True)         self.profile_dir = None         # A...

[View in documentation](benchmark_runner.py_docs.md)

### `export_chrome_trace`

Occurrences: 1

Context: ...irs(self.profile_dir, exist_ok=True)         prof.export_chrome_trace(f"{self.profile_dir}/{config_name}.json")      de...

[View in documentation](benchmark_runner.py_docs.md)

### `file_name`

Occurrences: 2

Context: ...M%S") if not timestamp else timestamp             file_name = f"benchmark_run_{timestamp}.jsonl"             ...

[View in documentation](benchmark_runner.py_docs.md)

### `finished_requests`

Occurrences: 3

Context: ...           num_requests = len(inputs)             finished_requests = 0             while finished_requests < num_req...

[View in documentation](benchmark_runner.py_docs.md)

### `first_key`

Occurrences: 2

Context: ...         print("First run metadata:")             first_key = list(all_results.keys())[0]             first_m...

[View in documentation](benchmark_runner.py_docs.md)

### `first_metadata`

Occurrences: 3

Context: ...rst_key = list(all_results.keys())[0]             first_metadata = all_results[first_key]["metadata"].to_dict()   ...

[View in documentation](benchmark_runner.py_docs.md)

### `first_req_id`

Occurrences: 4

Context: ...okens=max_new_tokens, streaming=True)             first_req_id = None             num_requests = len(inputs)    ...

[View in documentation](benchmark_runner.py_docs.md)

### `first_req_results`

Occurrences: 4

Context: ...         manager.start()         try:             first_req_results = []             timestamps = []             wall...

[View in documentation](benchmark_runner.py_docs.md)

### `flash_attention`

Occurrences: 1

Context: ... torch.nn.attention.SDPBackend.MATH,             "flash_attention": torch.nn.attention.SDPBackend.FLASH_ATTENTION, ...

[View in documentation](benchmark_runner.py_docs.md)

### `flush_memory`

Occurrences: 3

Context: ...in older torch versions         return None   def flush_memory():     """Flush GPU memory and run garbage collec...

[View in documentation](benchmark_runner.py_docs.md)

### `from_list`

Occurrences: 1

Context: ...           rows.append(row)          ds = Dataset.from_list(rows)         with tempfile.TemporaryDirectory() ...

[View in documentation](benchmark_runner.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...el_id:             self.tokenizer = AutoTokenizer.from_pretrained(model_id)             # We set the EOS token to t...

[View in documentation](benchmark_runner.py_docs.md)

### `gen_config`

Occurrences: 4

Context: ...True          # Prepare generation config         gen_config = GenerationConfig(             do_sample=False, ...

[View in documentation](benchmark_runner.py_docs.md)

### `generate_batch`

Occurrences: 1

Context: ...ig": config,             }      # TODO: refactor `generate_batch` to handle streaming so we can use it here     de...

[View in documentation](benchmark_runner.py_docs.md)

### `generate_fn`

Occurrences: 4

Context: ...t first to see if this scenario works             generate_fn = self.time_generate_batch if config.continuous_b...

[View in documentation](benchmark_runner.py_docs.md)

### `generated_tokens`

Occurrences: 1

Context: ...put = self.tokenizer.decode(                 [res.generated_tokens[0] for res in first_req_results], skip_special_to...

[View in documentation](benchmark_runner.py_docs.md)

### `generation_config`

Occurrences: 1

Context: ..., attn_implementation=config.attn_implementation, generation_config=gen_config         )         self.model = self.mo...

[View in documentation](benchmark_runner.py_docs.md)

### `get_git_revision`

Occurrences: 2

Context: ...a, indent=4, default=str), flags=re.DOTALL)   def get_git_revision() -> str:     base_path = pathlib.Path(__file__)....

[View in documentation](benchmark_runner.py_docs.md)

### `get_result`

Occurrences: 1

Context: ...de perf too much                 result = manager.get_result()                 if result:                     ...

[View in documentation](benchmark_runner.py_docs.md)

### `get_sdpa_backend`

Occurrences: 2

Context: ...         return git_hash.readline().strip()   def get_sdpa_backend(backend_name: str | None) -> torch.nn.attention.S...

[View in documentation](benchmark_runner.py_docs.md)

### `git_dir`

Occurrences: 3

Context: ...= pathlib.Path(__file__).parent.parent.parent     git_dir = base_path / ".git"     with (git_dir / "HEAD")....

[View in documentation](benchmark_runner.py_docs.md)

### `git_hash`

Occurrences: 2

Context: ...-1].strip()     with (git_dir / ref).open("r") as git_hash:         return git_hash.readline().strip()   def...

[View in documentation](benchmark_runner.py_docs.md)

### `gpu_metrics`

Occurrences: 7

Context: ...token_generation_times, shape_and_decoded_output, gpu_metrics = generate_fn(                 max_new_tokens=1, ...

[View in documentation](benchmark_runner.py_docs.md)

### `gpu_monitor`

Occurrences: 12

Context: ... = generate_fn(                 max_new_tokens=1, gpu_monitor=None             )             if e2e_latency < 0...

[View in documentation](benchmark_runner.py_docs.md)

### `gpu_monitoring`

Occurrences: 1

Context: ...monitor=(GPUMonitor(logger=self.logger) if config.gpu_monitoring else None),                 )                 res...

[View in documentation](benchmark_runner.py_docs.md)

### `hardware_info`

Occurrences: 3

Context: ...ults[first_key]["metadata"].to_dict()             hardware_info = first_metadata.pop("hardware_info")            ...

[View in documentation](benchmark_runner.py_docs.md)

### `hardware_metrics`

Occurrences: 1

Context: ...arkResult, GPURawMetrics, pretty_print_dict from .hardware_metrics import GPUMonitor   try:     from kernels import ...

[View in documentation](benchmark_runner.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...y  import torch from datasets import Dataset from huggingface_hub import HfApi from tqdm import trange  from transf...

[View in documentation](benchmark_runner.py_docs.md)

### `infer_name`

Occurrences: 1

Context: ...                print(f"Config: {result['config'].infer_name(compact=False)}\n")                 result["measu...

[View in documentation](benchmark_runner.py_docs.md)

### `init_continuous_batching`

Occurrences: 1

Context: ...mple=True,         )         manager = self.model.init_continuous_batching(config)         manager.start()         try:     ...

[View in documentation](benchmark_runner.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ....perf_counter()             inputs = self.inputs["input_ids"].tolist()             manager.add_requests(input...

[View in documentation](benchmark_runner.py_docs.md)

### `input_tokens`

Occurrences: 3

Context: ...generation had the right number of tokens         input_tokens = self.inputs["input_ids"].size(-1)         batch...

[View in documentation](benchmark_runner.py_docs.md)

### `is_available`

Occurrences: 1

Context: ....clear()     # Clear CUDA cache     if torch.cuda.is_available():         torch.cuda.empty_cache()         torch...

[View in documentation](benchmark_runner.py_docs.md)

### `is_finished`

Occurrences: 1

Context: ...er() - wall_time_0)                     if result.is_finished():                         finished_requests += 1...

[View in documentation](benchmark_runner.py_docs.md)

### `is_running`

Occurrences: 1

Context: ...         else:                     if not manager.is_running():                         raise RuntimeError("Ge...

[View in documentation](benchmark_runner.py_docs.md)

### `json`

Occurrences: 5

Context: ...import gc import json import logging import os import pathlib import re...

[View in documentation](benchmark_runner.py_docs.md)

### `json_lines`

Occurrences: 3

Context: ... with open(jsonl_path, "w") as f:                 json_lines = []                 for ex in ds:               ...

[View in documentation](benchmark_runner.py_docs.md)

### `jsonl_path`

Occurrences: 3

Context: ...tempfile.TemporaryDirectory() as tmp:             jsonl_path = os.path.join(tmp, "data.jsonl")             wit...

[View in documentation](benchmark_runner.py_docs.md)

### `kernels`

Occurrences: 1

Context: ...ardware_metrics import GPUMonitor   try:     from kernels import Mode, kernelize  # noqa: F401 except Impor...

[View in documentation](benchmark_runner.py_docs.md)

### `logging`

Occurrences: 2

Context: ...import gc import json import logging import os import pathlib import re import tempfil...

[View in documentation](benchmark_runner.py_docs.md)

### `max_length`

Occurrences: 1

Context: ...e)],             return_tensors="pt",             max_length=config.sequence_length,             truncation=Tr...

[View in documentation](benchmark_runner.py_docs.md)

### `max_new_tokens`

Occurrences: 17

Context: ...     do_sample=False, top_p=1.0, temperature=1.0, max_new_tokens=config.num_tokens_to_generate         )          ...

[View in documentation](benchmark_runner.py_docs.md)

### `measurement_iterations`

Occurrences: 2

Context: ...     self.logger.info(f"Benchmarking with {config.measurement_iterations} iterations.")             for _ in trange(config...

[View in documentation](benchmark_runner.py_docs.md)

### `model_dir`

Occurrences: 3

Context: ...model_name = model_name.replace("/", "_")         model_dir = os.path.join(self.output_dir, model_name)      ...

[View in documentation](benchmark_runner.py_docs.md)

### `model_id`

Occurrences: 15

Context: ...    flush_memory()      def setup_benchmark(self, model_id: str, config: BenchmarkConfig) -> None:         #...

[View in documentation](benchmark_runner.py_docs.md)

### `model_name`

Occurrences: 5

Context: ...mestamp, all_results)      def save_results(self, model_name: str, results: dict, timestamp: str = "") -> str:...

[View in documentation](benchmark_runner.py_docs.md)

### `n_configs`

Occurrences: 3

Context: ...        start_time = time.perf_counter()          n_configs = len(benchmark_configs)         for i, config in...

[View in documentation](benchmark_runner.py_docs.md)

### `n_results`

Occurrences: 2

Context: ...KEN environment variable."             )          n_results = len(results)         self.logger.info(f"Pushing...

[View in documentation](benchmark_runner.py_docs.md)

### `new_tokens`

Occurrences: 3

Context: ...batch_size, output_tokens = outputs.shape         new_tokens = output_tokens - input_tokens         if new_tok...

[View in documentation](benchmark_runner.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...ernel(sdpa_backend)          with sdpa_ctx, torch.no_grad():             self.logger.info(f"Running benchma...

[View in documentation](benchmark_runner.py_docs.md)

### `nullcontext`

Occurrences: 2

Context: ...mport tempfile import time from contextlib import nullcontext from datetime import datetime from queue import Q...

[View in documentation](benchmark_runner.py_docs.md)

### `num_generated_tokens`

Occurrences: 1

Context: ...=result["config"].batch_size,                     num_generated_tokens=result["config"].num_tokens_to_generate,         ...

[View in documentation](benchmark_runner.py_docs.md)

### `num_requests`

Occurrences: 2

Context: ...True)             first_req_id = None             num_requests = len(inputs)             finished_requests = 0  ...

[View in documentation](benchmark_runner.py_docs.md)

### `num_tokens_to_generate`

Occurrences: 4

Context: ...top_p=1.0, temperature=1.0, max_new_tokens=config.num_tokens_to_generate         )          # Prepare compile config      ...

[View in documentation](benchmark_runner.py_docs.md)

### `num_tokens_to_profile`

Occurrences: 7

Context: ...    self, model_id: str, config: BenchmarkConfig, num_tokens_to_profile: int = 0     ) -> dict[str, Any] | None:         ...

[View in documentation](benchmark_runner.py_docs.md)

### `output_dir`

Occurrences: 8

Context: ...    self,         logger: logging.Logger,         output_dir: str | None = None,         branch_name: str | No...

[View in documentation](benchmark_runner.py_docs.md)

### `output_tokens`

Occurrences: 2

Context: ....inputs["input_ids"].size(-1)         batch_size, output_tokens = outputs.shape         new_tokens = output_token...

[View in documentation](benchmark_runner.py_docs.md)

### `pad_token`

Occurrences: 1

Context: ...        self.tokenizer.eos_token = self.tokenizer.pad_token             self._setup_for = model_id          #...

[View in documentation](benchmark_runner.py_docs.md)

### `pad_token_id`

Occurrences: 2

Context: ...token_id=self.tokenizer.eos_token_id,             pad_token_id=self.tokenizer.pad_token_id,             do_sampl...

[View in documentation](benchmark_runner.py_docs.md)

### `path_in_repo`

Occurrences: 1

Context: ...      path_or_fileobj=jsonl_path,                 path_in_repo=file_name,                 repo_id=dataset_id,   ...

[View in documentation](benchmark_runner.py_docs.md)

### `path_or_fileobj`

Occurrences: 1

Context: ...onl"             api.upload_file(                 path_or_fileobj=jsonl_path,                 path_in_repo=file_nam...

[View in documentation](benchmark_runner.py_docs.md)

### `pathlib`

Occurrences: 2

Context: ...rt gc import json import logging import os import pathlib import re import tempfile import time from contex...

[View in documentation](benchmark_runner.py_docs.md)

### `perf_counter`

Occurrences: 9

Context: ...eneration."""         self.timestamps.append(time.perf_counter())         self.text_queue.put(value)      def en...

[View in documentation](benchmark_runner.py_docs.md)

### `pretty_print_dict`

Occurrences: 2

Context: ...enchmarkMetadata, BenchmarkResult, GPURawMetrics, pretty_print_dict from .hardware_metrics import GPUMonitor   try:  ...

[View in documentation](benchmark_runner.py_docs.md)

### `pretty_print_summary`

Occurrences: 2

Context: ...,         num_tokens_to_profile: int = 0,         pretty_print_summary: bool = True,     ) -> tuple[str, dict[str, Any]]...

[View in documentation](benchmark_runner.py_docs.md)

### `profile_dir`

Occurrences: 5

Context: ...dirs(self.output_dir, exist_ok=True)         self.profile_dir = None         # Attributes that are reset for ea...

[View in documentation](benchmark_runner.py_docs.md)

### `profile_generate`

Occurrences: 2

Context: ...f num_tokens_to_profile > 0:                 self.profile_generate(num_tokens_to_profile, config.name)              ...

[View in documentation](benchmark_runner.py_docs.md)

### `push_results_to_hub`

Occurrences: 1

Context: ... to {filepath}")         return filepath      def push_results_to_hub(self, dataset_id: str, results: dict[Any, Any], t...

[View in documentation](benchmark_runner.py_docs.md)

### `queue`

Occurrences: 1

Context: ...rt nullcontext from datetime import datetime from queue import Queue from typing import Any  import torch...

[View in documentation](benchmark_runner.py_docs.md)

### `record_shapes`

Occurrences: 1

Context: ...orch.profiler.ProfilerActivity.CUDA],             record_shapes=True,         )         with profiler as prof:   ...

[View in documentation](benchmark_runner.py_docs.md)

### `replace_numeric_array`

Occurrences: 2

Context: ....\d+)?\s*,\s*)*\d+(?:\.\d+)?)\s*\n\s*\]"      def replace_numeric_array(match):         # Get the array content         c...

[View in documentation](benchmark_runner.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...          path_in_repo=file_name,                 repo_id=dataset_id,                 repo_type="dataset", ...

[View in documentation](benchmark_runner.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...              repo_id=dataset_id,                 repo_type="dataset",                 token=PUSH_TO_HUB_TOKE...

[View in documentation](benchmark_runner.py_docs.md)

### `request_id`

Occurrences: 2

Context: ...ne:                         first_req_id = result.request_id                     if result.request_id == first...

[View in documentation](benchmark_runner.py_docs.md)

### `reset_code_caches`

Occurrences: 1

Context: ...esets     torch._dynamo.reset()     torch._dynamo.reset_code_caches()     if hasattr(torch._inductor, "codecache"):  ...

[View in documentation](benchmark_runner.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ..._length,             truncation=True,             return_attention_mask=True,         ).to(config.device)         self.in...

[View in documentation](benchmark_runner.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...T for _ in range(config.batch_size)],             return_tensors="pt",             max_length=config.sequence_leng...

[View in documentation](benchmark_runner.py_docs.md)

### `run_benchmark`

Occurrences: 2

Context: ...rnelize(self.model, mode=Mode.INFERENCE)      def run_benchmark(         self, model_id: str, config: BenchmarkCo...

[View in documentation](benchmark_runner.py_docs.md)

### `run_benchmarks`

Occurrences: 1

Context: ..."{self.profile_dir}/{config_name}.json")      def run_benchmarks(         self,         model_id: str,         ben...

[View in documentation](benchmark_runner.py_docs.md)

### `save_results`

Occurrences: 2

Context: ...sults             self.cleanup()             self.save_results(model_id, all_results, timestamp=timestamp)      ...

[View in documentation](benchmark_runner.py_docs.md)

### `sdpa_backend`

Occurrences: 3

Context: ...config.attn_implementation == "sdpa":             sdpa_backend = get_sdpa_backend(config.sdpa_backend)          ...

[View in documentation](benchmark_runner.py_docs.md)

### `sdpa_ctx`

Occurrences: 3

Context: ...rk with the given model ID and config."""         sdpa_ctx = nullcontext()         if config.attn_implementa...

[View in documentation](benchmark_runner.py_docs.md)

### `sdpa_kernel`

Occurrences: 1

Context: ...ackend)             sdpa_ctx = torch.nn.attention.sdpa_kernel(sdpa_backend)          with sdpa_ctx, torch.no_gr...

[View in documentation](benchmark_runner.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...eturn_tensors="pt",             max_length=config.sequence_length,             truncation=True,             return_...

[View in documentation](benchmark_runner.py_docs.md)

### `setup_benchmark`

Occurrences: 2

Context: ...self.model = None         flush_memory()      def setup_benchmark(self, model_id: str, config: BenchmarkConfig) -> ...

[View in documentation](benchmark_runner.py_docs.md)

### `shape_and_decoded_output`

Occurrences: 7

Context: ...             e2e_latency, token_generation_times, shape_and_decoded_output, gpu_metrics = generate_fn(                 max_n...

[View in documentation](benchmark_runner.py_docs.md)

### `skip_special_tokens`

Occurrences: 2

Context: ...enerated_tokens[0] for res in first_req_results], skip_special_tokens=True             )             shape_and_decoded_...

[View in documentation](benchmark_runner.py_docs.md)

### `start_time`

Occurrences: 2

Context: ... datetime.now().strftime("%Y%m%d_%H%M%S")         start_time = time.perf_counter()          n_configs = len(be...

[View in documentation](benchmark_runner.py_docs.md)

### `stop_and_collect`

Occurrences: 2

Context: ...f_counter()             gpu_metrics = gpu_monitor.stop_and_collect() if gpu_monitor is not None else None           ...

[View in documentation](benchmark_runner.py_docs.md)

### `stop_signal`

Occurrences: 3

Context: ...[]         self.text_queue = Queue()         self.stop_signal = None      def put(self, value):         """Rece...

[View in documentation](benchmark_runner.py_docs.md)

### `string`

Occurrences: 1

Context: ...end | None:     """Get the SDPA backend enum from string name."""     if backend_name is None:         ret...

[View in documentation](benchmark_runner.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...logging import os import pathlib import re import tempfile import time from contextlib import nullcontext fr...

[View in documentation](benchmark_runner.py_docs.md)

### `text_queue`

Occurrences: 4

Context: ...t", 10)         self.timestamps = []         self.text_queue = Queue()         self.stop_signal = None      de...

[View in documentation](benchmark_runner.py_docs.md)

### `time`

Occurrences: 11

Context: ...s import pathlib import re import tempfile import time from contextlib import nullcontext from datetime ...

[View in documentation](benchmark_runner.py_docs.md)

### `time_generate`

Occurrences: 2

Context: ...ate_batch if config.continuous_batching else self.time_generate             flush_memory()             e2e_latenc...

[View in documentation](benchmark_runner.py_docs.md)

### `time_generate_batch`

Occurrences: 2

Context: ...his scenario works             generate_fn = self.time_generate_batch if config.continuous_batching else self.time_gene...

[View in documentation](benchmark_runner.py_docs.md)

### `to_dict`

Occurrences: 7

Context: ...rst_metadata = all_results[first_key]["metadata"].to_dict()             hardware_info = first_metadata.pop(...

[View in documentation](benchmark_runner.py_docs.md)

### `token_generation_times`

Occurrences: 5

Context: ...          flush_memory()             e2e_latency, token_generation_times, shape_and_decoded_output, gpu_metrics = generate...

[View in documentation](benchmark_runner.py_docs.md)

### `top_p`

Occurrences: 1

Context: ... = GenerationConfig(             do_sample=False, top_p=1.0, temperature=1.0, max_new_tokens=config.num_t...

[View in documentation](benchmark_runner.py_docs.md)

### `torch`

Occurrences: 28

Context: ...queue import Queue from typing import Any  import torch from datasets import Dataset from huggingface_hub...

[View in documentation](benchmark_runner.py_docs.md)

### `tqdm`

Occurrences: 1

Context: ...rt Dataset from huggingface_hub import HfApi from tqdm import trange  from transformers import (     Aut...

[View in documentation](benchmark_runner.py_docs.md)

### `trange`

Occurrences: 3

Context: ...rom huggingface_hub import HfApi from tqdm import trange  from transformers import (     AutoModelForCausa...

[View in documentation](benchmark_runner.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ce_hub import HfApi from tqdm import trange  from transformers import (     AutoModelForCausalLM,     AutoTokeni...

[View in documentation](benchmark_runner.py_docs.md)

### `transformers.generation.streamers`

Occurrences: 1

Context: ...    GenerationConfig,     GenerationMixin, ) from transformers.generation.streamers import BaseStreamer  from .benchmark_config impor...

[View in documentation](benchmark_runner.py_docs.md)

### `typing`

Occurrences: 1

Context: ...time import datetime from queue import Queue from typing import Any  import torch from datasets import Dat...

[View in documentation](benchmark_runner.py_docs.md)

### `upload_file`

Occurrences: 1

Context: ..."benchmark_run_{timestamp}.jsonl"             api.upload_file(                 path_or_fileobj=jsonl_path,     ...

[View in documentation](benchmark_runner.py_docs.md)

### `use_cache`

Occurrences: 1

Context: ...         ).to(config.device)         self.inputs["use_cache"] = True          # Prepare generation config    ...

[View in documentation](benchmark_runner.py_docs.md)

### `warmup_iterations`

Occurrences: 2

Context: ...       self.logger.info(f"Warming up with {config.warmup_iterations} iterations...")             for _ in trange(conf...

[View in documentation](benchmark_runner.py_docs.md)

