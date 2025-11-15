# Keywords: benchmark.py

**File**: `benchmark/benchmark.py`
**Keywords extracted**: 62

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ...  return values.split(",")      parser = argparse.ArgumentParser()      parser.add_argument("--config-dir", type=s...

[View in documentation](benchmark.py_docs.md)

### `Benchmark`

Occurrences: 2

Context: ...ce_hub import HfApi from optimum_benchmark import Benchmark from optimum_benchmark_wrapper import main   PATH...

[View in documentation](benchmark.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ... from git import Repo from huggingface_hub import HfApi from optimum_benchmark import Benchmark from opti...

[View in documentation](benchmark.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](benchmark.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...         for key in keys:                 # Avoid KeyError when a user's specified metric has typo.         ...

[View in documentation](benchmark.py_docs.md)

### `Path`

Occurrences: 4

Context: ...textlib import contextmanager from pathlib import Path  from git import Repo from huggingface_hub import...

[View in documentation](benchmark.py_docs.md)

### `Repo`

Occurrences: 4

Context: ...manager from pathlib import Path  from git import Repo from huggingface_hub import HfApi from optimum_be...

[View in documentation](benchmark.py_docs.md)

### `add_argument`

Occurrences: 8

Context: ...   parser = argparse.ArgumentParser()      parser.add_argument("--config-dir", type=str, required=True, help="Th...

[View in documentation](benchmark.py_docs.md)

### `arg_dix`

Occurrences: 3

Context: ...         sweep_dir_arg_idx = idx     exp_run_dir, arg_dix, arg_name = (         (sweep_dir, sweep_dir_arg_i...

[View in documentation](benchmark.py_docs.md)

### `arg_name`

Occurrences: 2

Context: ...sweep_dir_arg_idx = idx     exp_run_dir, arg_dix, arg_name = (         (sweep_dir, sweep_dir_arg_idx, "hydra...

[View in documentation](benchmark.py_docs.md)

### `argparse`

Occurrences: 2

Context: ..._shapes.batch_size=1,2 --multirun ``` """  import argparse import glob import json import os.path import re ...

[View in documentation](benchmark.py_docs.md)

### `batch_size`

Occurrences: 5

Context: ...shapes.sequence_length=5,7 benchmark.input_shapes.batch_size=1,2 --multirun ``` """  import argparse import gl...

[View in documentation](benchmark.py_docs.md)

### `benchmark_name`

Occurrences: 7

Context: ...hydra's `${hydra.job.override_dirname}`.)         benchmark_name = re.sub(f"backend.model={model},*", "", report_d...

[View in documentation](benchmark.py_docs.md)

### `benchmark_report`

Occurrences: 1

Context: ...    reports = glob.glob(os.path.join(run_dir, "**/benchmark_report.json"), recursive=True)     report_dirs = [str(Pa...

[View in documentation](benchmark.py_docs.md)

### `checkout_commit`

Occurrences: 2

Context: ...__).parent.parent.resolve()   @contextmanager def checkout_commit(repo: Repo, commit_id: str):     """     Context ...

[View in documentation](benchmark.py_docs.md)

### `combine_summaries`

Occurrences: 2

Context: ...ummary, fp, indent=4)      return summaries   def combine_summaries(summaries):     """Combine a list of summary obta...

[View in documentation](benchmark.py_docs.md)

### `combined_summary`

Occurrences: 1

Context: ...  json.dump(run_summaries, fp, indent=4)          combined_summary = combine_summaries(run_summaries)          if ar...

[View in documentation](benchmark.py_docs.md)

### `commit_id`

Occurrences: 3

Context: ...  @contextmanager def checkout_commit(repo: Repo, commit_id: str):     """     Context manager that checks ou...

[View in documentation](benchmark.py_docs.md)

### `commit_run_dir`

Occurrences: 8

Context: ...      commit = str(repo.head.commit)              commit_run_dir = exp_run_dir             if exp_run_dir is not N...

[View in documentation](benchmark.py_docs.md)

### `config_dir`

Occurrences: 1

Context: ...                      ]                 main(args.config_dir, args.config_name, model_arg + dir_args + optimum...

[View in documentation](benchmark.py_docs.md)

### `config_name`

Occurrences: 1

Context: ...     ]                 main(args.config_dir, args.config_name, model_arg + dir_args + optimum_benchmark_args)  ...

[View in documentation](benchmark.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ...son import os.path import re import tempfile from contextlib import contextmanager from pathlib import Path  f...

[View in documentation](benchmark.py_docs.md)

### `contextmanager`

Occurrences: 2

Context: ... import re import tempfile from contextlib import contextmanager from pathlib import Path  from git import Repo fr...

[View in documentation](benchmark.py_docs.md)

### `current_head`

Occurrences: 5

Context: ... checkout inside the context manager.     """     current_head = repo.head.commit if repo.head.is_detached else ...

[View in documentation](benchmark.py_docs.md)

### `dir_args`

Occurrences: 3

Context: ...={model}"] if model != "" else []                 dir_args = []                 if commit_run_dir is not Non...

[View in documentation](benchmark.py_docs.md)

### `ensure_empty`

Occurrences: 3

Context: ... our own customization     parser.add_argument("--ensure_empty", type=bool, default=True, help="If to create a t...

[View in documentation](benchmark.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...gs.ensure_empty:         os.makedirs(exp_run_dir, exist_ok=True)         exp_run_dir = tempfile.mkdtemp(dir=...

[View in documentation](benchmark.py_docs.md)

### `exp_run_dir`

Occurrences: 13

Context: ...: summary["metrics"]}      with open(os.path.join(exp_run_dir, "summary.json"), "w") as fp:         json.dump(c...

[View in documentation](benchmark.py_docs.md)

### `expand_metrics`

Occurrences: 5

Context: ...t(current_head)   def summarize(run_dir, metrics, expand_metrics=False):     """Produce a summary for each optimum...

[View in documentation](benchmark.py_docs.md)

### `folder_path`

Occurrences: 1

Context: ...()             api.upload_folder(                 folder_path=exp_run_dir,                 path_in_repo=args.pa...

[View in documentation](benchmark.py_docs.md)

### `from_json`

Occurrences: 1

Context: ...           continue         benchmark = Benchmark.from_json(os.path.join(report_dir, "benchmark.json"))      ...

[View in documentation](benchmark.py_docs.md)

### `glob`

Occurrences: 3

Context: ...ze=1,2 --multirun ``` """  import argparse import glob import json import os.path import re import tempf...

[View in documentation](benchmark.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...om pathlib import Path  from git import Repo from huggingface_hub import HfApi from optimum_benchmark import Benchm...

[View in documentation](benchmark.py_docs.md)

### `input_shapes`

Occurrences: 10

Context: ...put.value backend.model=google/gemma-2b benchmark.input_shapes.sequence_length=5,7 benchmark.input_shapes.batch_...

[View in documentation](benchmark.py_docs.md)

### `is_detached`

Occurrences: 2

Context: ...     current_head = repo.head.commit if repo.head.is_detached else repo.head.ref      try:         repo.git.che...

[View in documentation](benchmark.py_docs.md)

### `json`

Occurrences: 11

Context: ...tirun ``` """  import argparse import glob import json import os.path import re import tempfile from con...

[View in documentation](benchmark.py_docs.md)

### `list_str`

Occurrences: 2

Context: ...rn combined   if __name__ == "__main__":      def list_str(values):         return values.split(",")      pa...

[View in documentation](benchmark.py_docs.md)

### `metrics_values`

Occurrences: 7

Context: ...  benchmark_name = benchmark.config.name          metrics_values = {}         # post-processing of report: show a ...

[View in documentation](benchmark.py_docs.md)

### `model_arg`

Occurrences: 2

Context: ...             for model in models:                 model_arg = [f"backend.model={model}"] if model != "" else ...

[View in documentation](benchmark.py_docs.md)

### `optimum_benchmark`

Occurrences: 1

Context: ...mport Repo from huggingface_hub import HfApi from optimum_benchmark import Benchmark from optimum_benchmark_wrapper i...

[View in documentation](benchmark.py_docs.md)

### `optimum_benchmark_args`

Occurrences: 8

Context: ..."A valid user access token (string).")      args, optimum_benchmark_args = parser.parse_known_args()      repo = Repo(PATH...

[View in documentation](benchmark.py_docs.md)

### `optimum_benchmark_wrapper`

Occurrences: 1

Context: ...fApi from optimum_benchmark import Benchmark from optimum_benchmark_wrapper import main   PATH_TO_REPO = Path(__file__).paren...

[View in documentation](benchmark.py_docs.md)

### `os.path`

Occurrences: 9

Context: ..."  import argparse import glob import json import os.path import re import tempfile from contextlib import ...

[View in documentation](benchmark.py_docs.md)

### `override_dirname`

Occurrences: 2

Context: ...  # (we rely on the usage of hydra's `${hydra.job.override_dirname}`.)         benchmark_name = re.sub(f"backend.mod...

[View in documentation](benchmark.py_docs.md)

### `parse_known_args`

Occurrences: 1

Context: ...ng).")      args, optimum_benchmark_args = parser.parse_known_args()      repo = Repo(PATH_TO_REPO)      metrics = [...

[View in documentation](benchmark.py_docs.md)

### `path_in_repo`

Occurrences: 4

Context: ...le will be uploaded.")     parser.add_argument("--path_in_repo", type=str, default=None, help="Relative filepath...

[View in documentation](benchmark.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...mpfile from contextlib import contextmanager from pathlib import Path  from git import Repo from huggingfac...

[View in documentation](benchmark.py_docs.md)

### `per_token`

Occurrences: 6

Context: ...9205c691fe046461724 --metrics=decode.latency.mean,per_token.latency.mean,per_token.throughput.value backend.m...

[View in documentation](benchmark.py_docs.md)

### `repo_id`

Occurrences: 4

Context: ...ded in the summary.")      parser.add_argument("--repo_id", type=str, default=None, help="The repository to...

[View in documentation](benchmark.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...            repo_id=args.repo_id,                 repo_type="dataset",                 token=args.token,     ...

[View in documentation](benchmark.py_docs.md)

### `report_dir`

Occurrences: 6

Context: ...or report in reports]      summaries = []     for report_dir in report_dirs:         commit = re.search(r"/com...

[View in documentation](benchmark.py_docs.md)

### `report_dirs`

Occurrences: 2

Context: ... "**/benchmark_report.json"), recursive=True)     report_dirs = [str(Path(report).parent) for report in reports...

[View in documentation](benchmark.py_docs.md)

### `run_dir`

Occurrences: 6

Context: ...  repo.git.checkout(current_head)   def summarize(run_dir, metrics, expand_metrics=False):     """Produce a...

[View in documentation](benchmark.py_docs.md)

### `run_dir_arg_idx`

Occurrences: 3

Context: ..._head]      # Get the specified run directory     run_dir_arg_idx, run_dir = -1, None     sweep_dir_arg_idx, sweep_...

[View in documentation](benchmark.py_docs.md)

### `run_summaries`

Occurrences: 4

Context: ..._run_dir = tempfile.mkdtemp(dir=exp_run_dir)      run_summaries = []     for commit in commits:         with chec...

[View in documentation](benchmark.py_docs.md)

### `sequence_length`

Occurrences: 5

Context: ...kend.model=google/gemma-2b benchmark.input_shapes.sequence_length=5,7 benchmark.input_shapes.batch_size=1,2 --multi...

[View in documentation](benchmark.py_docs.md)

### `summarize`

Occurrences: 3

Context: ...ly:         repo.git.checkout(current_head)   def summarize(run_dir, metrics, expand_metrics=False):     """P...

[View in documentation](benchmark.py_docs.md)

### `sweep_dir`

Occurrences: 3

Context: ...rg_idx, run_dir = -1, None     sweep_dir_arg_idx, sweep_dir = -1, None     for idx, arg in enumerate(optimum_...

[View in documentation](benchmark.py_docs.md)

### `sweep_dir_arg_idx`

Occurrences: 3

Context: ...ctory     run_dir_arg_idx, run_dir = -1, None     sweep_dir_arg_idx, sweep_dir = -1, None     for idx, arg in enumera...

[View in documentation](benchmark.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ... glob import json import os.path import re import tempfile from contextlib import contextmanager from pathli...

[View in documentation](benchmark.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...ys = metric.split(".")             value = report.to_dict()             current = metrics_values           ...

[View in documentation](benchmark.py_docs.md)

### `upload_folder`

Occurrences: 1

Context: ... to Hub             api = HfApi()             api.upload_folder(                 folder_path=exp_run_dir,        ...

[View in documentation](benchmark.py_docs.md)

