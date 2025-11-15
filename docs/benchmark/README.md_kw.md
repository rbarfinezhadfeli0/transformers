# Keywords: README.md

**File**: `benchmark/README.md`
**Keywords extracted**: 42

---

## Keyword Index

### `MetricsRecorder`

Occurrences: 3

Context: ...e=100): ```  ## Writing metrics to the database  `MetricsRecorder` is thread-safe, in the sense of the python [`Thr...

[View in documentation](README.md_docs.md)

### `benchmark_id`

Occurrences: 3

Context: ...trics"), logger, branch, commit_id, commit_msg)   benchmark_id = metrics_recorder.initialise_benchmark({"gpu_nam...

[View in documentation](README.md_docs.md)

### `benchmarks_entrypoint`

Occurrences: 1

Context: ...o see an example of this in practice.  ```py from benchmarks_entrypoint import MetricsRecorder import psycopg2  def run_b...

[View in documentation](README.md_docs.md)

### `collect_device_measurements`

Occurrences: 1

Context: ... collect device measurements     metrics_recorder.collect_device_measurements(         benchmark_id, cpu_util, mem_megabytes, g...

[View in documentation](README.md_docs.md)

### `collect_model_measurements`

Occurrences: 1

Context: ...lect your model measurements     metrics_recorder.collect_model_measurements(         benchmark_id,         {             "mod...

[View in documentation](README.md_docs.md)

### `commit_id`

Occurrences: 3

Context: ...py def run_benchmark(logger: Logger, branch: str, commit_id: str, commit_msg: str, num_tokens_to_generate=100...

[View in documentation](README.md_docs.md)

### `commit_msg`

Occurrences: 3

Context: ...mark(logger: Logger, branch: str, commit_id: str, commit_msg: str, num_tokens_to_generate=100): ```  ## Writin...

[View in documentation](README.md_docs.md)

### `cpu_util`

Occurrences: 1

Context: ...ollect_device_measurements(         benchmark_id, cpu_util, mem_megabytes, gpu_util, gpu_mem_megabytes     )...

[View in documentation](README.md_docs.md)

### `first_compile_generate_time`

Occurrences: 1

Context: ...,             "first_compile_generate_time_secs": first_compile_generate_time,             "second_compile_generate_time_secs":...

[View in documentation](README.md_docs.md)

### `first_compile_generate_time_secs`

Occurrences: 1

Context: ...mean_secs": mean_time_to_next_token,             "first_compile_generate_time_secs": first_compile_generate_time,             "secon...

[View in documentation](README.md_docs.md)

### `first_eager_forward_pass_time_secs`

Occurrences: 1

Context: ... "model_load_time": model_load_time,             "first_eager_forward_pass_time_secs": first_eager_fwd_pass_time,             "second_...

[View in documentation](README.md_docs.md)

### `first_eager_fwd_pass_time`

Occurrences: 1

Context: ...            "first_eager_forward_pass_time_secs": first_eager_fwd_pass_time,             "second_eager_forward_pass_time_secs...

[View in documentation](README.md_docs.md)

### `first_eager_generate_time`

Occurrences: 1

Context: ...me,             "first_eager_generate_time_secs": first_eager_generate_time,             "second_eager_generate_time_secs": s...

[View in documentation](README.md_docs.md)

### `first_eager_generate_time_secs`

Occurrences: 1

Context: ...e_secs": second_eager_fwd_pass_time,             "first_eager_generate_time_secs": first_eager_generate_time,             "second_...

[View in documentation](README.md_docs.md)

### `fourth_compile_generate_time`

Occurrences: 1

Context: ...             "fourth_compile_generate_time_secs": fourth_compile_generate_time,         },     ) ``` ...

[View in documentation](README.md_docs.md)

### `fourth_compile_generate_time_secs`

Occurrences: 1

Context: ..._secs": third_compile_generate_time,             "fourth_compile_generate_time_secs": fourth_compile_generate_time,         },     ) ...

[View in documentation](README.md_docs.md)

### `gpu_mem_megabytes`

Occurrences: 1

Context: ... benchmark_id, cpu_util, mem_megabytes, gpu_util, gpu_mem_megabytes     )     # To collect your model measurements   ...

[View in documentation](README.md_docs.md)

### `gpu_name`

Occurrences: 2

Context: ...mark_id = metrics_recorder.initialise_benchmark({"gpu_name": gpu_name, "model_id": model_id})     # To colle...

[View in documentation](README.md_docs.md)

### `gpu_util`

Occurrences: 1

Context: ...s(         benchmark_id, cpu_util, mem_megabytes, gpu_util, gpu_mem_megabytes     )     # To collect your mo...

[View in documentation](README.md_docs.md)

### `initialise_benchmark`

Occurrences: 1

Context: ...id, commit_msg)   benchmark_id = metrics_recorder.initialise_benchmark({"gpu_name": gpu_name, "model_id": model_id})    ...

[View in documentation](README.md_docs.md)

### `mean_time_to_next_token`

Occurrences: 1

Context: ...oken,             "time_to_next_token_mean_secs": mean_time_to_next_token,             "first_compile_generate_time_secs": ...

[View in documentation](README.md_docs.md)

### `mem_megabytes`

Occurrences: 1

Context: ...ice_measurements(         benchmark_id, cpu_util, mem_megabytes, gpu_util, gpu_mem_megabytes     )     # To colle...

[View in documentation](README.md_docs.md)

### `metrics_recorder`

Occurrences: 4

Context: ..., commit_msg: str, num_tokens_to_generate=100):   metrics_recorder = MetricsRecorder(psycopg2.connect("dbname=metric...

[View in documentation](README.md_docs.md)

### `model_id`

Occurrences: 2

Context: ...rder.initialise_benchmark({"gpu_name": gpu_name, "model_id": model_id})     # To collect device measurements...

[View in documentation](README.md_docs.md)

### `model_load_time`

Occurrences: 2

Context: ...nts(         benchmark_id,         {             "model_load_time": model_load_time,             "first_eager_forwa...

[View in documentation](README.md_docs.md)

### `num_tokens_to_generate`

Occurrences: 2

Context: ...er, branch: str, commit_id: str, commit_msg: str, num_tokens_to_generate=100): ```  ## Writing metrics to the database  `M...

[View in documentation](README.md_docs.md)

### `run_benchmark`

Occurrences: 3

Context: ... You will need to define a python function named `run_benchmark` in your python file and the file must be located...

[View in documentation](README.md_docs.md)

### `second_compile_generate_time`

Occurrences: 1

Context: ...             "second_compile_generate_time_secs": second_compile_generate_time,             "third_compile_generate_time_secs": ...

[View in documentation](README.md_docs.md)

### `second_compile_generate_time_secs`

Occurrences: 1

Context: ..._secs": first_compile_generate_time,             "second_compile_generate_time_secs": second_compile_generate_time,             "thir...

[View in documentation](README.md_docs.md)

### `second_eager_forward_pass_time_secs`

Occurrences: 1

Context: ...me_secs": first_eager_fwd_pass_time,             "second_eager_forward_pass_time_secs": second_eager_fwd_pass_time,             "first_...

[View in documentation](README.md_docs.md)

### `second_eager_fwd_pass_time`

Occurrences: 1

Context: ...           "second_eager_forward_pass_time_secs": second_eager_fwd_pass_time,             "first_eager_generate_time_secs": fi...

[View in documentation](README.md_docs.md)

### `second_eager_generate_time`

Occurrences: 1

Context: ...e,             "second_eager_generate_time_secs": second_eager_generate_time,             "time_to_first_token_secs": time_to_...

[View in documentation](README.md_docs.md)

### `second_eager_generate_time_secs`

Occurrences: 1

Context: ...me_secs": first_eager_generate_time,             "second_eager_generate_time_secs": second_eager_generate_time,             "time_t...

[View in documentation](README.md_docs.md)

### `third_compile_generate_time`

Occurrences: 1

Context: ...,             "third_compile_generate_time_secs": third_compile_generate_time,             "fourth_compile_generate_time_secs":...

[View in documentation](README.md_docs.md)

### `third_compile_generate_time_secs`

Occurrences: 1

Context: ...secs": second_compile_generate_time,             "third_compile_generate_time_secs": third_compile_generate_time,             "fourt...

[View in documentation](README.md_docs.md)

### `time_to_first_token`

Occurrences: 1

Context: ...ate_time,             "time_to_first_token_secs": time_to_first_token,             "time_to_second_token_secs": time_to...

[View in documentation](README.md_docs.md)

### `time_to_first_token_secs`

Occurrences: 1

Context: ...e_secs": second_eager_generate_time,             "time_to_first_token_secs": time_to_first_token,             "time_to_secon...

[View in documentation](README.md_docs.md)

### `time_to_next_token_mean_secs`

Occurrences: 1

Context: ...rd_token_secs": time_to_third_token,             "time_to_next_token_mean_secs": mean_time_to_next_token,             "first_com...

[View in documentation](README.md_docs.md)

### `time_to_second_token`

Occurrences: 1

Context: ...t_token,             "time_to_second_token_secs": time_to_second_token,             "time_to_third_token_secs": time_to_...

[View in documentation](README.md_docs.md)

### `time_to_second_token_secs`

Occurrences: 1

Context: ...st_token_secs": time_to_first_token,             "time_to_second_token_secs": time_to_second_token,             "time_to_thir...

[View in documentation](README.md_docs.md)

### `time_to_third_token`

Occurrences: 1

Context: ...nd_token,             "time_to_third_token_secs": time_to_third_token,             "time_to_next_token_mean_secs": mean...

[View in documentation](README.md_docs.md)

### `time_to_third_token_secs`

Occurrences: 1

Context: ...d_token_secs": time_to_second_token,             "time_to_third_token_secs": time_to_third_token,             "time_to_next_...

[View in documentation](README.md_docs.md)

