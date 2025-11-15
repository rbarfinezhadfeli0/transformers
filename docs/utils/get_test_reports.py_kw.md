# Keywords: get_test_reports.py

**File**: `utils/get_test_reports.py`
**Keywords extracted**: 45

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... --tmp-cache /tmp/     """      parser = argparse.ArgumentParser()     parser.add_argument("folder", help="Path to...

[View in documentation](get_test_reports.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](get_test_reports.py_docs.md)

### `IMPORTANT_MODELS`

Occurrences: 8

Context: ... Path  import torch  from .important_files import IMPORTANT_MODELS   def is_valid_test_dir(path: Path) -> bool:     ...

[View in documentation](get_test_reports.py_docs.md)

### `Path`

Occurrences: 11

Context: ...rt subprocess import tempfile from pathlib import Path  import torch  from .important_files import IMPOR...

[View in documentation](get_test_reports.py_docs.md)

### `TemporaryDirectory`

Occurrences: 1

Context: ...not not_device_test"]      ctx_manager = tempfile.TemporaryDirectory(prefix=tmp_cache) if tmp_cache else contextlib.nu...

[View in documentation](get_test_reports.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...rocesses = args.processes     else:         raise ValueError(f"Invalid processes argument: {args.processes}") ...

[View in documentation](get_test_reports.py_docs.md)

### `add_argument`

Occurrences: 11

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("folder", help="Path to test root folder (e.g., ....

[View in documentation](get_test_reports.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...et testing  Example usages are below. """  import argparse import contextlib import os import subprocess imp...

[View in documentation](get_test_reports.py_docs.md)

### `collect_outputs`

Occurrences: 1

Context: ...)      # Handle collection of outputs     if args.collect_outputs:         os.environ["PATCH_TESTING_METHODS_TO_COL...

[View in documentation](get_test_reports.py_docs.md)

### `contextlib`

Occurrences: 2

Context: ...ple usages are below. """  import argparse import contextlib import os import subprocess import tempfile from ...

[View in documentation](get_test_reports.py_docs.md)

### `cpu_tests`

Occurrences: 9

Context: ...machine_type: str, dry_run: bool, tmp_cache: str, cpu_tests: bool ) -> None:     """     Execute pytest on a ...

[View in documentation](get_test_reports.py_docs.md)

### `ctx_manager`

Occurrences: 2

Context: ...   cmd = cmd + ["-m", "not not_device_test"]      ctx_manager = tempfile.TemporaryDirectory(prefix=tmp_cache) i...

[View in documentation](get_test_reports.py_docs.md)

### `device_count`

Occurrences: 1

Context: ...         machine_type = "multi-gpu" if torch.cuda.device_count() > 1 else "single-gpu"     else:         machine...

[View in documentation](get_test_reports.py_docs.md)

### `dry_run`

Occurrences: 9

Context: ...ir: Path, root_test_dir: Path, machine_type: str, dry_run: bool, tmp_cache: str, cpu_tests: bool ) -> None:...

[View in documentation](get_test_reports.py_docs.md)

### `full_path`

Occurrences: 5

Context: ...aults to 1.     """     # Check path to suite     full_path = test_root / suite     if not full_path.exists()...

[View in documentation](get_test_reports.py_docs.md)

### `get_test_reports`

Occurrences: 6

Context: ...   # Basic model testing         python3 -m utils.get_test_reports tests/ --suite models          # Run slow tests f...

[View in documentation](get_test_reports.py_docs.md)

### `handle_suite`

Occurrences: 3

Context: ...  subprocess.run(cmd, check=False, env=env)   def handle_suite(     suite: str,     test_root: Path,     machine...

[View in documentation](get_test_reports.py_docs.md)

### `important_files`

Occurrences: 1

Context: ...ile from pathlib import Path  import torch  from .important_files import IMPORTANT_MODELS   def is_valid_test_dir(p...

[View in documentation](get_test_reports.py_docs.md)

### `is_available`

Occurrences: 1

Context: ...rgs.machine_type == "":         if not torch.cuda.is_available():             machine_type = "cpu"         else:...

[View in documentation](get_test_reports.py_docs.md)

### `is_dir`

Occurrences: 1

Context: ...ir, not start with '__' or '.'"""     return path.is_dir() and not path.name.startswith("__") and not path...

[View in documentation](get_test_reports.py_docs.md)

### `is_valid_test_dir`

Occurrences: 2

Context: ...om .important_files import IMPORTANT_MODELS   def is_valid_test_dir(path: Path) -> bool:     """Check if a given path...

[View in documentation](get_test_reports.py_docs.md)

### `machine_type`

Occurrences: 14

Context: ...   suite: str, subdir: Path, root_test_dir: Path, machine_type: str, dry_run: bool, tmp_cache: str, cpu_tests: b...

[View in documentation](get_test_reports.py_docs.md)

### `not_device_test`

Occurrences: 1

Context: ...if not cpu_tests:         cmd = cmd + ["-m", "not not_device_test"]      ctx_manager = tempfile.TemporaryDirectory(...

[View in documentation](get_test_reports.py_docs.md)

### `only_in`

Occurrences: 11

Context: ...: str = "",     resume_at: str | None = None,     only_in: list[str] | None = None,     cpu_tests: bool = F...

[View in documentation](get_test_reports.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...inferred if not provided"     )     args = parser.parse_args()      # Handle run slow     if args.run_slow:   ...

[View in documentation](get_test_reports.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ... import os import subprocess import tempfile from pathlib import Path  import torch  from .important_files ...

[View in documentation](get_test_reports.py_docs.md)

### `process_id`

Occurrences: 9

Context: ...] | None = None,     cpu_tests: bool = False,     process_id: int = 1,     total_processes: int = 1, ) -> None...

[View in documentation](get_test_reports.py_docs.md)

### `relative_path`

Occurrences: 3

Context: ...s; if False, exclude non-device tests     """     relative_path = subdir.relative_to(root_test_dir)     report_na...

[View in documentation](get_test_reports.py_docs.md)

### `relative_to`

Occurrences: 1

Context: ...n-device tests     """     relative_path = subdir.relative_to(root_test_dir)     report_name = f"{machine_type}...

[View in documentation](get_test_reports.py_docs.md)

### `report_name`

Occurrences: 2

Context: ...tive_path = subdir.relative_to(root_test_dir)     report_name = f"{machine_type}_{suite}_{relative_path}_test_r...

[View in documentation](get_test_reports.py_docs.md)

### `reports_dir`

Occurrences: 2

Context: ...TING_METHODS_TO_COLLECT_OUTPUTS"] = "yes"         reports_dir = test_root.parent / "reports"         os.environ...

[View in documentation](get_test_reports.py_docs.md)

### `resume_at`

Occurrences: 6

Context: ...,     dry_run: bool,     tmp_cache: str = "",     resume_at: str | None = None,     only_in: list[str] | None...

[View in documentation](get_test_reports.py_docs.md)

### `root_test_dir`

Occurrences: 3

Context: ...)   def run_pytest(     suite: str, subdir: Path, root_test_dir: Path, machine_type: str, dry_run: bool, tmp_cach...

[View in documentation](get_test_reports.py_docs.md)

### `run_pytest`

Occurrences: 3

Context: ...ith("__") and not path.name.startswith(".")   def run_pytest(     suite: str, subdir: Path, root_test_dir: Pat...

[View in documentation](get_test_reports.py_docs.md)

### `run_slow`

Occurrences: 1

Context: ...r.parse_args()      # Handle run slow     if args.run_slow:         os.environ["RUN_SLOW"] = "yes"         p...

[View in documentation](get_test_reports.py_docs.md)

### `store_true`

Occurrences: 4

Context: ...")     parser.add_argument("--cpu-tests", action="store_true", help="Also runs non-device tests")     parser.a...

[View in documentation](get_test_reports.py_docs.md)

### `subprocess`

Occurrences: 2

Context: ...mport argparse import contextlib import os import subprocess import tempfile from pathlib import Path  import ...

[View in documentation](get_test_reports.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...ort contextlib import os import subprocess import tempfile from pathlib import Path  import torch  from .imp...

[View in documentation](get_test_reports.py_docs.md)

### `test_root`

Occurrences: 12

Context: ... env=env)   def handle_suite(     suite: str,     test_root: Path,     machine_type: str,     dry_run: bool, ...

[View in documentation](get_test_reports.py_docs.md)

### `this`

Occurrences: 2

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](get_test_reports.py_docs.md)

### `tmp_cache`

Occurrences: 11

Context: ...test_dir: Path, machine_type: str, dry_run: bool, tmp_cache: str, cpu_tests: bool ) -> None:     """     Exec...

[View in documentation](get_test_reports.py_docs.md)

### `tmp_dir`

Occurrences: 3

Context: ... contextlib.nullcontext()     with ctx_manager as tmp_dir:         env = os.environ.copy()         if tmp_c...

[View in documentation](get_test_reports.py_docs.md)

### `torch`

Occurrences: 3

Context: ... import tempfile from pathlib import Path  import torch  from .important_files import IMPORTANT_MODELS   ...

[View in documentation](get_test_reports.py_docs.md)

### `total_processes`

Occurrences: 10

Context: ...tests: bool = False,     process_id: int = 1,     total_processes: int = 1, ) -> None:     """     Handle execution...

[View in documentation](get_test_reports.py_docs.md)

