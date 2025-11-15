# Keywords: collated_reports.py

**File**: `utils/collated_reports.py`
**Keywords extracted**: 55

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser(description="Post process models test reports.") ...

[View in documentation](collated_reports.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ...last_daily_ci_run     from huggingface_hub import HfApi      api = HfApi()      # if it is not a schedule...

[View in documentation](collated_reports.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](collated_reports.py_docs.md)

### `Path`

Occurrences: 6

Context: ... dataclasses import dataclass from pathlib import Path   DEFAULT_GPU_NAMES = ["mi300", "mi325", "mi355",...

[View in documentation](collated_reports.py_docs.md)

### `add_argument`

Occurrences: 6

Context: ...n="Post process models test reports.")     parser.add_argument("--path", "-p", help="Path to the reports folder"...

[View in documentation](collated_reports.py_docs.md)

### `argparse`

Occurrences: 3

Context: ...ions and # limitations under the License.  import argparse import json import subprocess from dataclasses im...

[View in documentation](collated_reports.py_docs.md)

### `check_output`

Occurrences: 1

Context: ...        try:             commit_hash = subprocess.check_output(["git", "rev-parse", "HEAD"]).decode("utf-8").str...

[View in documentation](collated_reports.py_docs.md)

### `ci_results_`

Occurrences: 1

Context: ...me}",         path_in_repo=f"{report_repo_folder}/ci_results_{job}/{filename}",         repo_id=report_repo_id,...

[View in documentation](collated_reports.py_docs.md)

### `class`

Occurrences: 1

Context: ...unknown"      return commit_hash[:7]   @dataclass class Args:     path: Path     machine_type: str     gp...

[View in documentation](collated_reports.py_docs.md)

### `collated_report_buffer`

Occurrences: 3

Context: ...0,         "error": 0,         None: 0,     }     collated_report_buffer = []      path = args.path     machine_type = arg...

[View in documentation](collated_reports.py_docs.md)

### `collated_reports`

Occurrences: 1

Context: ...ternatively we can check for the existence of the collated_reports file and upload in notification_service.py     im...

[View in documentation](collated_reports.py_docs.md)

### `collated_reports_`

Occurrences: 1

Context: ...ed_report_buffer.append(report)      filename = f"collated_reports_{machine_type}_{commit_hash}.json"     # Write col...

[View in documentation](collated_reports.py_docs.md)

### `commit_hash`

Occurrences: 14

Context: ...NAMES)      return gpu_name   def get_commit_hash(commit_hash: str | None) -> str:     # Get commit hash if ava...

[View in documentation](collated_reports.py_docs.md)

### `created_at`

Occurrences: 1

Context: ...  )     workflow_run_created_time = workflow_run["created_at"]     report_repo_folder = workflow_run_created_t...

[View in documentation](collated_reports.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...rt json import subprocess from dataclasses import dataclass from pathlib import Path   DEFAULT_GPU_NAMES = ["...

[View in documentation](collated_reports.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...mport argparse import json import subprocess from dataclasses import dataclass from pathlib import Path   DEFAU...

[View in documentation](collated_reports.py_docs.md)

### `from`

Occurrences: 4

Context: ...e.  import argparse import json import subprocess from dataclasses import dataclass from pathlib import ...

[View in documentation](collated_reports.py_docs.md)

### `get_arguments`

Occurrences: 2

Context: ...: str | None     report_repo_id: str | None   def get_arguments(args: argparse.Namespace) -> Args:     path = val...

[View in documentation](collated_reports.py_docs.md)

### `get_commit_hash`

Occurrences: 2

Context: ...me, DEFAULT_GPU_NAMES)      return gpu_name   def get_commit_hash(commit_hash: str | None) -> str:     # Get commit...

[View in documentation](collated_reports.py_docs.md)

### `get_device_name`

Occurrences: 1

Context: ...  import torch              gpu_name = torch.cuda.get_device_name()         except Exception as e:             prin...

[View in documentation](collated_reports.py_docs.md)

### `get_gpu_name`

Occurrences: 2

Context: ... {path} is not a directory"     return path   def get_gpu_name(gpu_name: str | None) -> str:     # Get GPU name ...

[View in documentation](collated_reports.py_docs.md)

### `get_last_daily_ci_run`

Occurrences: 2

Context: ... import os      from get_previous_daily_ci import get_last_daily_ci_run     from huggingface_hub import HfApi      api = ...

[View in documentation](collated_reports.py_docs.md)

### `get_previous_daily_ci`

Occurrences: 1

Context: ...n notification_service.py     import os      from get_previous_daily_ci import get_last_daily_ci_run     from huggingface...

[View in documentation](collated_reports.py_docs.md)

### `gpu_name`

Occurrences: 20

Context: ..., "mi355", "h100", "a10"]   def simplify_gpu_name(gpu_name: str, simplified_names: list[str]) -> str:     ma...

[View in documentation](collated_reports.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...us_daily_ci import get_last_daily_ci_run     from huggingface_hub import HfApi      api = HfApi()      # if it is n...

[View in documentation](collated_reports.py_docs.md)

### `is_dir`

Occurrences: 1

Context: ...rn if provided     path = Path(p)     assert path.is_dir(), f"Path {path} is not a directory"     return p...

[View in documentation](collated_reports.py_docs.md)

### `json`

Occurrences: 3

Context: ...ations under the License.  import argparse import json import subprocess from dataclasses import datacla...

[View in documentation](collated_reports.py_docs.md)

### `machine_type`

Occurrences: 10

Context: ...h[:7]   @dataclass class Args:     path: Path     machine_type: str     gpu_name: str     commit_hash: str     j...

[View in documentation](collated_reports.py_docs.md)

### `model_dir`

Occurrences: 4

Context: ...l directories and create collated reports     for model_dir in sorted(path.iterdir()):         if not model_d...

[View in documentation](collated_reports.py_docs.md)

### `model_name`

Occurrences: 2

Context: ...       # Create a new entry for the model         model_name = model_dir.name.split("models_")[-1].removesuffi...

[View in documentation](collated_reports.py_docs.md)

### `notification_service`

Occurrences: 1

Context: ...stence of the collated_reports file and upload in notification_service.py     import os      from get_previous_daily_ci ...

[View in documentation](collated_reports.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...efault=None     )     args = get_arguments(parser.parse_args())      # Initialize accumulators for collated re...

[View in documentation](collated_reports.py_docs.md)

### `parse_short_summary_line`

Occurrences: 2

Context: ...      return matches[0]     return gpu_name   def parse_short_summary_line(line: str) -> tuple[str | None, int]:     if line...

[View in documentation](collated_reports.py_docs.md)

### `path_in_repo`

Occurrences: 1

Context: ...e(         path_or_fileobj=f"{filename}",         path_in_repo=f"{report_repo_folder}/ci_results_{job}/{filename...

[View in documentation](collated_reports.py_docs.md)

### `path_or_fileobj`

Occurrences: 1

Context: ...rt_repo_subfolder}"      api.upload_file(         path_or_fileobj=f"{filename}",         path_in_repo=f"{report_rep...

[View in documentation](collated_reports.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...subprocess from dataclasses import dataclass from pathlib import Path   DEFAULT_GPU_NAMES = ["mi300", "mi32...

[View in documentation](collated_reports.py_docs.md)

### `repo_id`

Occurrences: 1

Context: ...epo_folder}/ci_results_{job}/{filename}",         repo_id=report_repo_id,         repo_type="dataset",     ...

[View in documentation](collated_reports.py_docs.md)

### `repo_type`

Occurrences: 1

Context: ...lename}",         repo_id=report_repo_id,         repo_type="dataset",         token=os.getenv("TRANSFORMERS_...

[View in documentation](collated_reports.py_docs.md)

### `report_repo_folder`

Occurrences: 5

Context: ...led run, upload the reports to a subfolder under `report_repo_folder`     report_repo_subfolder = ""     if os.getenv(...

[View in documentation](collated_reports.py_docs.md)

### `report_repo_id`

Occurrences: 10

Context: ... str     commit_hash: str     job: str | None     report_repo_id: str | None   def get_arguments(args: argparse.Na...

[View in documentation](collated_reports.py_docs.md)

### `report_repo_subfolder`

Occurrences: 6

Context: ...rts to a subfolder under `report_repo_folder`     report_repo_subfolder = ""     if os.getenv("GITHUB_EVENT_NAME") != "sc...

[View in documentation](collated_reports.py_docs.md)

### `short_summary_lines`

Occurrences: 2

Context: ...dir / "summary_short.txt", "r") as f:             short_summary_lines = f.readlines()          # Parse short summary   ...

[View in documentation](collated_reports.py_docs.md)

### `simplified_name`

Occurrences: 3

Context: ...ames: list[str]) -> str:     matches = []     for simplified_name in simplified_names:         if simplified_name i...

[View in documentation](collated_reports.py_docs.md)

### `simplified_names`

Occurrences: 2

Context: ...0", "a10"]   def simplify_gpu_name(gpu_name: str, simplified_names: list[str]) -> str:     matches = []     for simp...

[View in documentation](collated_reports.py_docs.md)

### `simplify_gpu_name`

Occurrences: 2

Context: ... ["mi300", "mi325", "mi355", "h100", "a10"]   def simplify_gpu_name(gpu_name: str, simplified_names: list[str]) -> st...

[View in documentation](collated_reports.py_docs.md)

### `subprocess`

Occurrences: 2

Context: ... the License.  import argparse import json import subprocess from dataclasses import dataclass from pathlib im...

[View in documentation](collated_reports.py_docs.md)

### `summary_short`

Occurrences: 1

Context: ...Read short summary         with open(model_dir / "summary_short.txt", "r") as f:             short_summary_lines ...

[View in documentation](collated_reports.py_docs.md)

### `torch`

Occurrences: 2

Context: ...gpu_name is None:         try:             import torch              gpu_name = torch.cuda.get_device_nam...

[View in documentation](collated_reports.py_docs.md)

### `total_status_count`

Occurrences: 4

Context: ...# Initialize accumulators for collated report     total_status_count = {         "passed": 0,         "failed": 0,    ...

[View in documentation](collated_reports.py_docs.md)

### `upload_collated_report`

Occurrences: 2

Context: ...gpu_name, commit_hash, job, report_repo_id)   def upload_collated_report(job: str, report_repo_id: str, filename: str):   ...

[View in documentation](collated_reports.py_docs.md)

### `upload_file`

Occurrences: 1

Context: ...rt_repo_folder}/{report_repo_subfolder}"      api.upload_file(         path_or_fileobj=f"{filename}",         p...

[View in documentation](collated_reports.py_docs.md)

### `validate_path`

Occurrences: 2

Context: ...       return "error", 1     return None, 0   def validate_path(p: str) -> Path:     # Validate path and apply gl...

[View in documentation](collated_reports.py_docs.md)

### `workflow_run`

Occurrences: 2

Context: ..._subfolder = f"runs/{report_repo_subfolder}"      workflow_run = get_last_daily_ci_run(         token=os.environ...

[View in documentation](collated_reports.py_docs.md)

### `workflow_run_created_time`

Occurrences: 2

Context: ...kflow_run_id=os.getenv("GITHUB_RUN_ID")     )     workflow_run_created_time = workflow_run["created_at"]     report_repo_fold...

[View in documentation](collated_reports.py_docs.md)

### `workflow_run_id`

Occurrences: 1

Context: ...      token=os.environ["ACCESS_REPO_INFO_TOKEN"], workflow_run_id=os.getenv("GITHUB_RUN_ID")     )     workflow_run...

[View in documentation](collated_reports.py_docs.md)

