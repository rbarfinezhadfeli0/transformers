# Keywords: run_benchmarks.py

**File**: `benchmark_v2/run_benchmarks.py`
**Keywords extracted**: 35

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...n__":     # Parse arguments     parser = argparse.ArgumentParser()     parser.add_argument("--output-dir", type=st...

[View in documentation](run_benchmarks.py_docs.md)

### `BenchmarkRunner`

Occurrences: 2

Context: ...g_by_level from framework.benchmark_runner import BenchmarkRunner   if __name__ == "__main__":     # Parse argument...

[View in documentation](run_benchmarks.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...#!/usr/bin/env python3 # Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](run_benchmarks.py_docs.md)

### `StreamHandler`

Occurrences: 1

Context: ... args.log_level.upper())      handlers = [logging.StreamHandler(sys.stdout)]     logging.basicConfig(         lev...

[View in documentation](run_benchmarks.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ... n in args.num_tokens_to_generate):         raise ValueError("--num_tokens_to_generate arguments should be lar...

[View in documentation](run_benchmarks.py_docs.md)

### `adapt_configs`

Occurrences: 2

Context: ...port uuid  from framework.benchmark_config import adapt_configs, get_config_by_level from framework.benchmark_run...

[View in documentation](run_benchmarks.py_docs.md)

### `add_argument`

Occurrences: 15

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--output-dir", type=str, default=None, help="Out...

[View in documentation](run_benchmarks.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...tputs into model-specific subfolders. """  import argparse import logging import sys import uuid  from frame...

[View in documentation](run_benchmarks.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ... of the arguments is not provided     if len(args.batch_size) * len(args.sequence_length) * len(args.num_token...

[View in documentation](run_benchmarks.py_docs.md)

### `benchmark_config`

Occurrences: 1

Context: ...rt logging import sys import uuid  from framework.benchmark_config import adapt_configs, get_config_by_level from fr...

[View in documentation](run_benchmarks.py_docs.md)

### `benchmark_run_uuid`

Occurrences: 2

Context: ...gs = parser.parse_args()      # Setup logging     benchmark_run_uuid = str(uuid.uuid4())[:8]     numeric_level = getat...

[View in documentation](run_benchmarks.py_docs.md)

### `benchmark_runner`

Occurrences: 1

Context: ...adapt_configs, get_config_by_level from framework.benchmark_runner import BenchmarkRunner   if __name__ == "__main__...

[View in documentation](run_benchmarks.py_docs.md)

### `branch_name`

Occurrences: 1

Context: ...r = BenchmarkRunner(logger, args.output_dir, args.branch_name, args.commit_id, args.commit_message)     timesta...

[View in documentation](run_benchmarks.py_docs.md)

### `commit_id`

Occurrences: 1

Context: ...r(logger, args.output_dir, args.branch_name, args.commit_id, args.commit_message)     timestamp, results = ru...

[View in documentation](run_benchmarks.py_docs.md)

### `commit_message`

Occurrences: 1

Context: ...utput_dir, args.branch_name, args.commit_id, args.commit_message)     timestamp, results = runner.run_benchmarks( ...

[View in documentation](run_benchmarks.py_docs.md)

### `dataset_id`

Occurrences: 3

Context: ..._to_profile, pretty_print_summary=True     )      dataset_id = args.push_result_to_dataset     if dataset_id i...

[View in documentation](run_benchmarks.py_docs.md)

### `framework.benchmark_config`

Occurrences: 1

Context: ...parse import logging import sys import uuid  from framework.benchmark_config import adapt_configs, get_config_by_level from fr...

[View in documentation](run_benchmarks.py_docs.md)

### `framework.benchmark_runner`

Occurrences: 1

Context: ...ig import adapt_configs, get_config_by_level from framework.benchmark_runner import BenchmarkRunner   if __name__ == "__main__...

[View in documentation](run_benchmarks.py_docs.md)

### `get_config_by_level`

Occurrences: 2

Context: ... framework.benchmark_config import adapt_configs, get_config_by_level from framework.benchmark_runner import BenchmarkR...

[View in documentation](run_benchmarks.py_docs.md)

### `log_level`

Occurrences: 1

Context: ...())[:8]     numeric_level = getattr(logging, args.log_level.upper())      handlers = [logging.StreamHandler(s...

[View in documentation](run_benchmarks.py_docs.md)

### `logging`

Occurrences: 6

Context: ...-specific subfolders. """  import argparse import logging import sys import uuid  from framework.benchmark_...

[View in documentation](run_benchmarks.py_docs.md)

### `model_id`

Occurrences: 1

Context: ...mp, results = runner.run_benchmarks(         args.model_id, configs, args.num_tokens_to_profile, pretty_prin...

[View in documentation](run_benchmarks.py_docs.md)

### `no_gpu_monitoring`

Occurrences: 1

Context: ...    args.num_tokens_to_generate,         not args.no_gpu_monitoring,     )      runner = BenchmarkRunner(logger, args...

[View in documentation](run_benchmarks.py_docs.md)

### `num_tokens_to_generate`

Occurrences: 4

Context: ... two measurements     if any(n <= 1 for n in args.num_tokens_to_generate):         raise ValueError("--num_tokens_to_gener...

[View in documentation](run_benchmarks.py_docs.md)

### `num_tokens_to_profile`

Occurrences: 1

Context: ..._benchmarks(         args.model_id, configs, args.num_tokens_to_profile, pretty_print_summary=True     )      dataset_id ...

[View in documentation](run_benchmarks.py_docs.md)

### `numeric_level`

Occurrences: 2

Context: ...   benchmark_run_uuid = str(uuid.uuid4())[:8]     numeric_level = getattr(logging, args.log_level.upper())      h...

[View in documentation](run_benchmarks.py_docs.md)

### `output_dir`

Occurrences: 2

Context: ...uuid}")     logger.info(f"Output directory: {args.output_dir}")      # We cannot compute ITL if we don't have ...

[View in documentation](run_benchmarks.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... not pushed to the Hub.",     )     args = parser.parse_args()      # Setup logging     benchmark_run_uuid = s...

[View in documentation](run_benchmarks.py_docs.md)

### `pretty_print_summary`

Occurrences: 1

Context: ...gs.model_id, configs, args.num_tokens_to_profile, pretty_print_summary=True     )      dataset_id = args.push_result_to_...

[View in documentation](run_benchmarks.py_docs.md)

### `push_result_to_dataset`

Occurrences: 1

Context: ...y_print_summary=True     )      dataset_id = args.push_result_to_dataset     if dataset_id is not None and len(results) > ...

[View in documentation](run_benchmarks.py_docs.md)

### `push_results_to_hub`

Occurrences: 1

Context: ... is not None and len(results) > 0:         runner.push_results_to_hub(dataset_id, results, timestamp) ...

[View in documentation](run_benchmarks.py_docs.md)

### `run_benchmarks`

Occurrences: 1

Context: ...s.commit_message)     timestamp, results = runner.run_benchmarks(         args.model_id, configs, args.num_tokens_...

[View in documentation](run_benchmarks.py_docs.md)

### `sequence_length`

Occurrences: 2

Context: ...t provided     if len(args.batch_size) * len(args.sequence_length) * len(args.num_tokens_to_generate) == 0:        ...

[View in documentation](run_benchmarks.py_docs.md)

### `store_true`

Occurrences: 1

Context: ..._argument(         "--no-gpu-monitoring", action="store_true", help="Disables GPU monitoring during benchmark ...

[View in documentation](run_benchmarks.py_docs.md)

### `uuid`

Occurrences: 2

Context: ... import argparse import logging import sys import uuid  from framework.benchmark_config import adapt_con...

[View in documentation](run_benchmarks.py_docs.md)

