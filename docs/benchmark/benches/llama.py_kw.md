# Keywords: llama.py

**File**: `benchmark/benches/llama.py`
**Keywords extracted**: 97

---

## Keyword Index

### `AutoModelForCausalLM`

Occurrences: 5

Context: ...y:     import torch      from transformers import AutoModelForCausalLM, AutoTokenizer, GenerationConfig, StaticCache    ...

[View in documentation](llama.py_docs.md)

### `AutoTokenizer`

Occurrences: 3

Context: ...   from transformers import AutoModelForCausalLM, AutoTokenizer, GenerationConfig, StaticCache      TRANSFORMERS_...

[View in documentation](llama.py_docs.md)

### `Event`

Occurrences: 2

Context: ... from logging import Logger from threading import Event, Thread from time import perf_counter, sleep   # ...

[View in documentation](llama.py_docs.md)

### `GenerationConfig`

Occurrences: 3

Context: ...rmers import AutoModelForCausalLM, AutoTokenizer, GenerationConfig, StaticCache      TRANSFORMERS_AVAILABLE = True e...

[View in documentation](llama.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](llama.py_docs.md)

### `ImportError`

Occurrences: 1

Context: ...icCache      TRANSFORMERS_AVAILABLE = True except ImportError:     TRANSFORMERS_AVAILABLE = False     torch = N...

[View in documentation](llama.py_docs.md)

### `Logger`

Occurrences: 2

Context: ...License. import os import sys from logging import Logger from threading import Event, Thread from time imp...

[View in documentation](llama.py_docs.md)

### `MetricsRecorder`

Occurrences: 2

Context: ...import psycopg2 from benchmarks_entrypoint import MetricsRecorder   # Optional heavy ML dependencies - only require...

[View in documentation](llama.py_docs.md)

### `StaticCache`

Occurrences: 8

Context: ...odelForCausalLM, AutoTokenizer, GenerationConfig, StaticCache      TRANSFORMERS_AVAILABLE = True except ImportE...

[View in documentation](llama.py_docs.md)

### `batch_decode`

Occurrences: 6

Context: ...e}s")         logger.info(f"generated: {tokenizer.batch_decode(output.cpu().tolist())}")          # Second eager...

[View in documentation](llama.py_docs.md)

### `batch_size`

Occurrences: 6

Context: ...gth = seq_length + num_tokens_to_generate         batch_size = inputs["input_ids"].shape[0]          # Copied ...

[View in documentation](llama.py_docs.md)

### `benchmark_id`

Occurrences: 6

Context: ...32_matmul_precision("high")   def collect_metrics(benchmark_id, continue_metric_collection, metrics_recorder):  ...

[View in documentation](llama.py_docs.md)

### `benchmarks_entrypoint`

Occurrences: 2

Context: ...Add the parent directory to Python path to import benchmarks_entrypoint sys.path.insert(0, os.path.dirname(os.path.dirnam...

[View in documentation](llama.py_docs.md)

### `cache_implementation`

Occurrences: 1

Context: ...response)         # When calling `generate` with `cache_implementation="static" later, this is also used to create a `St...

[View in documentation](llama.py_docs.md)

### `collect_device_measurements`

Occurrences: 1

Context: ..._stats[0]["memory.used"]         metrics_recorder.collect_device_measurements(             benchmark_id, cpu_util, mem_megabyte...

[View in documentation](llama.py_docs.md)

### `collect_metrics`

Occurrences: 2

Context: ... torch.set_float32_matmul_precision("high")   def collect_metrics(benchmark_id, continue_metric_collection, metrics...

[View in documentation](llama.py_docs.md)

### `collect_model_measurements`

Occurrences: 1

Context: ...tput.cpu().tolist())}")          metrics_recorder.collect_model_measurements(             benchmark_id,             {         ...

[View in documentation](llama.py_docs.md)

### `commit_id`

Occurrences: 2

Context: ...Logger,     repository: str,     branch: str,     commit_id: str,     commit_msg: str,     metrics_recorder=N...

[View in documentation](llama.py_docs.md)

### `commit_msg`

Occurrences: 2

Context: ...ry: str,     branch: str,     commit_id: str,     commit_msg: str,     metrics_recorder=None,     num_tokens_t...

[View in documentation](llama.py_docs.md)

### `continue_metric_collection`

Occurrences: 5

Context: ...ision("high")   def collect_metrics(benchmark_id, continue_metric_collection, metrics_recorder):     p = psutil.Process(os.get...

[View in documentation](llama.py_docs.md)

### `cpu_percent`

Occurrences: 1

Context: ...       with p.oneshot():             cpu_util = p.cpu_percent()             mem_megabytes = p.memory_info().rss...

[View in documentation](llama.py_docs.md)

### `cpu_util`

Occurrences: 2

Context: ...n.is_set():         with p.oneshot():             cpu_util = p.cpu_percent()             mem_megabytes = p.m...

[View in documentation](llama.py_docs.md)

### `do_sample`

Occurrences: 1

Context: ...ch.float16)         gen_config = GenerationConfig(do_sample=False, top_p=1, temperature=1)         logger.inf...

[View in documentation](llama.py_docs.md)

### `empty_like`

Occurrences: 1

Context: ...hout a cuda synchronization             q = torch.empty_like(probs_sort).exponential_(1)             return to...

[View in documentation](llama.py_docs.md)

### `first_compile_generate_time`

Occurrences: 3

Context: ..._key_values)         end = perf_counter()         first_compile_generate_time = end - start         logger.info(f"completed fir...

[View in documentation](llama.py_docs.md)

### `first_compile_generate_time_secs`

Occurrences: 1

Context: ..._secs": mean_time_to_next_token,                 "first_compile_generate_time_secs": first_compile_generate_time,                 "s...

[View in documentation](llama.py_docs.md)

### `first_eager_forward_pass_time_secs`

Occurrences: 1

Context: ...del_load_time": model_load_time,                 "first_eager_forward_pass_time_secs": first_eager_fwd_pass_time,                 "sec...

[View in documentation](llama.py_docs.md)

### `first_eager_fwd_pass_time`

Occurrences: 3

Context: ...ynchronize()         end = perf_counter()         first_eager_fwd_pass_time = end - start         logger.info(f"completed fir...

[View in documentation](llama.py_docs.md)

### `first_eager_generate_time`

Occurrences: 3

Context: ...ynchronize()         end = perf_counter()         first_eager_generate_time = end - start         logger.info(f"completed fir...

[View in documentation](llama.py_docs.md)

### `first_eager_generate_time_secs`

Occurrences: 1

Context: ...cs": second_eager_fwd_pass_time,                 "first_eager_generate_time_secs": first_eager_generate_time,                 "sec...

[View in documentation](llama.py_docs.md)

### `fourth_compile_generate_time`

Occurrences: 3

Context: ..._key_values)         end = perf_counter()         fourth_compile_generate_time = end - start         logger.info(f"completed fou...

[View in documentation](llama.py_docs.md)

### `fourth_compile_generate_time_secs`

Occurrences: 1

Context: ...s": third_compile_generate_time,                 "fourth_compile_generate_time_secs": fourth_compile_generate_time,             },   ...

[View in documentation](llama.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ... measurement         model = AutoModelForCausalLM.from_pretrained(model_id, dtype=torch.float16)         gen_config...

[View in documentation](llama.py_docs.md)

### `gen_config`

Occurrences: 3

Context: ...pretrained(model_id, dtype=torch.float16)         gen_config = GenerationConfig(do_sample=False, top_p=1, temp...

[View in documentation](llama.py_docs.md)

### `generation_config`

Occurrences: 3

Context: ...ained(             model_id, dtype=torch.float16, generation_config=gen_config         ).eval()         model.to(devi...

[View in documentation](llama.py_docs.md)

### `gpu_mem_megabytes`

Occurrences: 2

Context: ...pu_util = gpu_stats[0]["utilization.gpu"]         gpu_mem_megabytes = gpu_stats[0]["memory.used"]         metrics_rec...

[View in documentation](llama.py_docs.md)

### `gpu_name`

Occurrences: 4

Context: ...s = gpustat.GPUStatCollection.new_query()         gpu_name = gpu_stats[0]["name"]         benchmark_id = met...

[View in documentation](llama.py_docs.md)

### `gpu_stats`

Occurrences: 5

Context: ...tes = p.memory_info().rss / (1024 * 1024)         gpu_stats = gpustat.GPUStatCollection.new_query()         g...

[View in documentation](llama.py_docs.md)

### `gpu_util`

Occurrences: 2

Context: ...s = gpustat.GPUStatCollection.new_query()         gpu_util = gpu_stats[0]["utilization.gpu"]         gpu_mem...

[View in documentation](llama.py_docs.md)

### `gpustat`

Occurrences: 3

Context: ....path.dirname(os.path.abspath(__file__)))) import gpustat import psutil import psycopg2 from benchmarks_ent...

[View in documentation](llama.py_docs.md)

### `idx_next`

Occurrences: 2

Context: ...bs(logits[0, -1], temperature, top_k)             idx_next = multinomial_sample_one_no_sync(probs)          ...

[View in documentation](llama.py_docs.md)

### `initialise_benchmark`

Occurrences: 1

Context: ...]["name"]         benchmark_id = metrics_recorder.initialise_benchmark({"gpu_name": gpu_name, "model_id": model_id})    ...

[View in documentation](llama.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...e you will re-use it         seq_length = inputs["input_ids"].shape[1]         model.generation_config.max_le...

[View in documentation](llama.py_docs.md)

### `input_pos`

Occurrences: 9

Context: ...r.info("running generation timing loop")          input_pos = torch.arange(0, seq_length, device=device)     ...

[View in documentation](llama.py_docs.md)

### `is_set`

Occurrences: 1

Context: ...etpid())     while not continue_metric_collection.is_set():         with p.oneshot():             cpu_util...

[View in documentation](llama.py_docs.md)

### `logging`

Occurrences: 1

Context: ...ions under the License. import os import sys from logging import Logger from threading import Event, Thread...

[View in documentation](llama.py_docs.md)

### `logits_to_probs`

Occurrences: 2

Context: ...1, keepdim=True).to(dtype=torch.int)          def logits_to_probs(logits, temperature: float = 1.0, top_k: int | No...

[View in documentation](llama.py_docs.md)

### `max_batch_size`

Occurrences: 5

Context: ...ch.device(device):             model.setup_caches(max_batch_size=batch_size, max_seq_len=seq_length + num_tokens_t...

[View in documentation](llama.py_docs.md)

### `max_cache_len`

Occurrences: 4

Context: ...ice,             dtype=torch.float16,             max_cache_len=seq_length + 128,         )         # 1st call   ...

[View in documentation](llama.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...icCache` object         # with sequence length = `max_length`. The longer the more you will re-use it         ...

[View in documentation](llama.py_docs.md)

### `max_seq_len`

Occurrences: 1

Context: ...    model.setup_caches(max_batch_size=batch_size, max_seq_len=seq_length + num_tokens_to_generate)          inp...

[View in documentation](llama.py_docs.md)

### `mean_time_to_next_token`

Occurrences: 2

Context: ...()             total_time += end - start          mean_time_to_next_token = total_time / 20          logger.info("running c...

[View in documentation](llama.py_docs.md)

### `mem_megabytes`

Occurrences: 2

Context: ...           cpu_util = p.cpu_percent()             mem_megabytes = p.memory_info().rss / (1024 * 1024)         gpu...

[View in documentation](llama.py_docs.md)

### `memory_info`

Occurrences: 1

Context: ...l = p.cpu_percent()             mem_megabytes = p.memory_info().rss / (1024 * 1024)         gpu_stats = gpustat...

[View in documentation](llama.py_docs.md)

### `metrics_recorder`

Occurrences: 10

Context: ...metrics(benchmark_id, continue_metric_collection, metrics_recorder):     p = psutil.Process(os.getpid())     while n...

[View in documentation](llama.py_docs.md)

### `metrics_thread`

Occurrences: 5

Context: ...urn      continue_metric_collection = Event()     metrics_thread = None     model_id = "meta-llama/Llama-2-7b-hf" ...

[View in documentation](llama.py_docs.md)

### `model_id`

Occurrences: 8

Context: ...ollection = Event()     metrics_thread = None     model_id = "meta-llama/Llama-2-7b-hf"      # If no metrics...

[View in documentation](llama.py_docs.md)

### `model_load_time`

Occurrences: 4

Context: ...ynchronize()         end = perf_counter()         model_load_time = end - start         logger.info(f"loaded model ...

[View in documentation](llama.py_docs.md)

### `multinomial_sample_one_no_sync`

Occurrences: 2

Context: ...      # Copied from the gpt-fast repo         def multinomial_sample_one_no_sync(probs_sort):  # Does multinomial sampling without...

[View in documentation](llama.py_docs.md)

### `new_query`

Occurrences: 2

Context: ...24)         gpu_stats = gpustat.GPUStatCollection.new_query()         gpu_util = gpu_stats[0]["utilization.gp...

[View in documentation](llama.py_docs.md)

### `next_token`

Occurrences: 13

Context: ...el(inputs, position_ids=input_pos).logits         next_token, probs = sample(logits, temperature=0.6, top_k=5)...

[View in documentation](llama.py_docs.md)

### `num_tokens_to_generate`

Occurrences: 3

Context: ...  commit_msg: str,     metrics_recorder=None,     num_tokens_to_generate=100, ):     # Check if required ML dependencies a...

[View in documentation](llama.py_docs.md)

### `past_key_values`

Occurrences: 12

Context: ...el, mode="max-autotune", fullgraph=True)          past_key_values = StaticCache(             model.config,         ...

[View in documentation](llama.py_docs.md)

### `perf_counter`

Occurrences: 27

Context: ...m threading import Event, Thread from time import perf_counter, sleep   # Add the parent directory to Python pat...

[View in documentation](llama.py_docs.md)

### `position_ids`

Occurrences: 4

Context: ...Backend.MATH):             logits = model(inputs, position_ids=input_pos).logits         next_token, probs = sam...

[View in documentation](llama.py_docs.md)

### `probs_sort`

Occurrences: 3

Context: ...t repo         def multinomial_sample_one_no_sync(probs_sort):  # Does multinomial sampling without a cuda syn...

[View in documentation](llama.py_docs.md)

### `psutil`

Occurrences: 2

Context: ...s.path.abspath(__file__)))) import gpustat import psutil import psycopg2 from benchmarks_entrypoint import...

[View in documentation](llama.py_docs.md)

### `psycopg2`

Occurrences: 2

Context: ...(__file__)))) import gpustat import psutil import psycopg2 from benchmarks_entrypoint import MetricsRecorder...

[View in documentation](llama.py_docs.md)

### `return_tensors`

Occurrences: 2

Context: ... are so cute?"         inputs = tokenizer(prompt, return_tensors="pt").to(device)          # Specify the max lengt...

[View in documentation](llama.py_docs.md)

### `run_benchmark`

Occurrences: 1

Context: ...mem_megabytes         )         sleep(0.01)   def run_benchmark(     logger: Logger,     repository: str,     bra...

[View in documentation](llama.py_docs.md)

### `sample`

Occurrences: 5

Context: ...ts, dim=-1)             return probs          def sample(logits, temperature: float = 1.0, top_k: int | No...

[View in documentation](llama.py_docs.md)

### `sdpa_kernel`

Occurrences: 4

Context: ... = perf_counter()         with torch.nn.attention.sdpa_kernel(torch.nn.attention.SDPBackend.MATH):             ...

[View in documentation](llama.py_docs.md)

### `second_compile_generate_time`

Occurrences: 3

Context: ..._key_values)         end = perf_counter()         second_compile_generate_time = end - start         logger.info(f"completed sec...

[View in documentation](llama.py_docs.md)

### `second_compile_generate_time_secs`

Occurrences: 1

Context: ...s": first_compile_generate_time,                 "second_compile_generate_time_secs": second_compile_generate_time,                 "...

[View in documentation](llama.py_docs.md)

### `second_eager_forward_pass_time_secs`

Occurrences: 1

Context: ...ecs": first_eager_fwd_pass_time,                 "second_eager_forward_pass_time_secs": second_eager_fwd_pass_time,                 "fi...

[View in documentation](llama.py_docs.md)

### `second_eager_fwd_pass_time`

Occurrences: 3

Context: ...ynchronize()         end = perf_counter()         second_eager_fwd_pass_time = end - start         logger.info(f"completed sec...

[View in documentation](llama.py_docs.md)

### `second_eager_generate_time`

Occurrences: 3

Context: ...ynchronize()         end = perf_counter()         second_eager_generate_time = end - start         logger.info(f"completed sec...

[View in documentation](llama.py_docs.md)

### `second_eager_generate_time_secs`

Occurrences: 1

Context: ...ecs": first_eager_generate_time,                 "second_eager_generate_time_secs": second_eager_generate_time,                 "ti...

[View in documentation](llama.py_docs.md)

### `seq_length`

Occurrences: 12

Context: ...`. The longer the more you will re-use it         seq_length = inputs["input_ids"].shape[1]         model.gene...

[View in documentation](llama.py_docs.md)

### `setup_caches`

Occurrences: 1

Context: ...     with torch.device(device):             model.setup_caches(max_batch_size=batch_size, max_seq_len=seq_length...

[View in documentation](llama.py_docs.md)

### `should_close_recorder`

Occurrences: 3

Context: ...it_id, commit_msg, True             )             should_close_recorder = True         except Exception as e:            ...

[View in documentation](llama.py_docs.md)

### `third_compile_generate_time`

Occurrences: 3

Context: ..._key_values)         end = perf_counter()         third_compile_generate_time = end - start         logger.info(f"completed thi...

[View in documentation](llama.py_docs.md)

### `third_compile_generate_time_secs`

Occurrences: 1

Context: ...": second_compile_generate_time,                 "third_compile_generate_time_secs": third_compile_generate_time,                 "f...

[View in documentation](llama.py_docs.md)

### `threading`

Occurrences: 1

Context: ...ort os import sys from logging import Logger from threading import Event, Thread from time import perf_counte...

[View in documentation](llama.py_docs.md)

### `time`

Occurrences: 2

Context: ...t Logger from threading import Event, Thread from time import perf_counter, sleep   # Add the parent dir...

[View in documentation](llama.py_docs.md)

### `time_to_first_token`

Occurrences: 2

Context: ...ynchronize()         end = perf_counter()         time_to_first_token = end - start          input_pos = torch.tensor([...

[View in documentation](llama.py_docs.md)

### `time_to_first_token_secs`

Occurrences: 1

Context: ...cs": second_eager_generate_time,                 "time_to_first_token_secs": time_to_first_token,                 "time_to_s...

[View in documentation](llama.py_docs.md)

### `time_to_next_token_mean_secs`

Occurrences: 1

Context: ...oken_secs": time_to_third_token,                 "time_to_next_token_mean_secs": mean_time_to_next_token,                 "first...

[View in documentation](llama.py_docs.md)

### `time_to_second_token`

Occurrences: 2

Context: ...ynchronize()         end = perf_counter()         time_to_second_token = end - start          input_pos = torch.tensor([...

[View in documentation](llama.py_docs.md)

### `time_to_second_token_secs`

Occurrences: 1

Context: ...oken_secs": time_to_first_token,                 "time_to_second_token_secs": time_to_second_token,                 "time_to_...

[View in documentation](llama.py_docs.md)

### `time_to_third_token`

Occurrences: 2

Context: ...ynchronize()         end = perf_counter()         time_to_third_token = end - start          logger.info("running longe...

[View in documentation](llama.py_docs.md)

### `time_to_third_token_secs`

Occurrences: 1

Context: ...ken_secs": time_to_second_token,                 "time_to_third_token_secs": time_to_third_token,                 "time_to_n...

[View in documentation](llama.py_docs.md)

### `top_k`

Occurrences: 9

Context: ...logits_to_probs(logits, temperature: float = 1.0, top_k: int | None = None):             logits = logits ...

[View in documentation](llama.py_docs.md)

### `top_p`

Occurrences: 1

Context: ...   gen_config = GenerationConfig(do_sample=False, top_p=1, temperature=1)         logger.info("loading mo...

[View in documentation](llama.py_docs.md)

### `torch`

Occurrences: 48

Context: ...en actually running the benchmark try:     import torch      from transformers import AutoModelForCausalL...

[View in documentation](llama.py_docs.md)

### `total_time`

Occurrences: 3

Context: ..."running longer generation timing loop")          total_time = 0         for i in range(20):             input...

[View in documentation](llama.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ing the benchmark try:     import torch      from transformers import AutoModelForCausalLM, AutoTokenizer, Gener...

[View in documentation](llama.py_docs.md)

