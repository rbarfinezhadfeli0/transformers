# Keywords: process_bad_commit_report.py

**File**: `utils/process_bad_commit_report.py`
**Keywords extracted**: 42

---

## Keyword Index

### `ArthurZucker`

Occurrences: 1

Context: ...     # TODO: extend     team_members = [         "ArthurZucker",         "Cyrilvallez",         "LysandreJik",  ...

[View in documentation](process_bad_commit_report.py_docs.md)

### `Counter`

Occurrences: 2

Context: ...""  import json import os from collections import Counter from copy import deepcopy  from get_previous_dail...

[View in documentation](process_bad_commit_report.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ...get_last_daily_ci_run from huggingface_hub import HfApi   if __name__ == "__main__":     api = HfApi()   ...

[View in documentation](process_bad_commit_report.py_docs.md)

### `LysandreJik`

Occurrences: 1

Context: ...  "ArthurZucker",         "Cyrilvallez",         "LysandreJik",         "MekkCyber",         "Rocketknight1",  ...

[View in documentation](process_bad_commit_report.py_docs.md)

### `MekkCyber`

Occurrences: 1

Context: ...   "Cyrilvallez",         "LysandreJik",         "MekkCyber",         "Rocketknight1",         "SunMarc",    ...

[View in documentation](process_bad_commit_report.py_docs.md)

### `SunMarc`

Occurrences: 1

Context: ...   "MekkCyber",         "Rocketknight1",         "SunMarc",         "ebezzam",         "eustlb",         "g...

[View in documentation](process_bad_commit_report.py_docs.md)

### `check_bad_commit`

Occurrences: 1

Context: ...failures_with_bad_commit.json` produced by `utils/check_bad_commit.py`.  This is used by `.github/workflows/check_fa...

[View in documentation](process_bad_commit_report.py_docs.md)

### `check_failed_model_tests`

Occurrences: 1

Context: ...d_commit.py`.  This is used by `.github/workflows/check_failed_model_tests.yml` to produce a slack report of the following f...

[View in documentation](process_bad_commit_report.py_docs.md)

### `ci_results_`

Occurrences: 4

Context: ...fp:         data = json.load(fp)      with open(f"ci_results_{job_name}/job_links.json") as fp:         job_lin...

[View in documentation](process_bad_commit_report.py_docs.md)

### `collections`

Occurrences: 1

Context: ...it": 1    } } ``` """  import json import os from collections import Counter from copy import deepcopy  from ge...

[View in documentation](process_bad_commit_report.py_docs.md)

### `commit_info`

Occurrences: 3

Context: ...dump(data, fp, indent=4, ensure_ascii=False)      commit_info = api.upload_file(         path_or_fileobj="new_f...

[View in documentation](process_bad_commit_report.py_docs.md)

### `copy`

Occurrences: 1

Context: ...on import os from collections import Counter from copy import deepcopy  from get_previous_daily_ci impor...

[View in documentation](process_bad_commit_report.py_docs.md)

### `created_at`

Occurrences: 1

Context: ...  )     workflow_run_created_time = workflow_run["created_at"]      report_repo_folder = workflow_run_created_...

[View in documentation](process_bad_commit_report.py_docs.md)

### `deepcopy`

Occurrences: 2

Context: ... from collections import Counter from copy import deepcopy  from get_previous_daily_ci import get_last_daily...

[View in documentation](process_bad_commit_report.py_docs.md)

### `ensure_ascii`

Occurrences: 2

Context: ..."w") as fp:         json.dump(data, fp, indent=4, ensure_ascii=False)      commit_info = api.upload_file(       ...

[View in documentation](process_bad_commit_report.py_docs.md)

### `failed_test`

Occurrences: 5

Context: ...ed_tests in model_result.items():             for failed_test in failed_tests:                 key = model     ...

[View in documentation](process_bad_commit_report.py_docs.md)

### `failed_tests`

Occurrences: 8

Context: ...model_result in data.items():         for device, failed_tests in model_result.items():             for failed_t...

[View in documentation](process_bad_commit_report.py_docs.md)

### `get_last_daily_ci_run`

Occurrences: 2

Context: ...mport deepcopy  from get_previous_daily_ci import get_last_daily_ci_run from huggingface_hub import HfApi   if __name__ =...

[View in documentation](process_bad_commit_report.py_docs.md)

### `get_previous_daily_ci`

Occurrences: 1

Context: ...ns import Counter from copy import deepcopy  from get_previous_daily_ci import get_last_daily_ci_run from huggingface_hub...

[View in documentation](process_bad_commit_report.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...evious_daily_ci import get_last_daily_ci_run from huggingface_hub import HfApi   if __name__ == "__main__":     api...

[View in documentation](process_bad_commit_report.py_docs.md)

### `job_link`

Occurrences: 2

Context: ...e` and same for `multi-gpu` to match the keys in `job_link`.     for model, model_result in data.items():   ...

[View in documentation](process_bad_commit_report.py_docs.md)

### `job_links`

Occurrences: 4

Context: ...n.load(fp)      with open(f"ci_results_{job_name}/job_links.json") as fp:         job_links = json.load(fp)  ...

[View in documentation](process_bad_commit_report.py_docs.md)

### `job_name`

Occurrences: 7

Context: ...if __name__ == "__main__":     api = HfApi()      job_name = os.environ.get("JOB_NAME")      # Upload to Hub...

[View in documentation](process_bad_commit_report.py_docs.md)

### `json`

Occurrences: 17

Context: ...l script to process `new_failures_with_bad_commit.json` produced by `utils/check_bad_commit.py`.  This i...

[View in documentation](process_bad_commit_report.py_docs.md)

### `merged_by`

Occurrences: 2

Context: ...embers:                     author = failed_test["merged_by"]                  if author not in new_data:    ...

[View in documentation](process_bad_commit_report.py_docs.md)

### `model_result`

Occurrences: 8

Context: ...` to match the keys in `job_link`.     for model, model_result in data.items():         for device, failed_tests...

[View in documentation](process_bad_commit_report.py_docs.md)

### `new_data`

Occurrences: 9

Context: ...ing the number of failures grouped by authors     new_data = {}     for model, model_result in data.items():...

[View in documentation](process_bad_commit_report.py_docs.md)

### `new_data_full`

Occurrences: 4

Context: ...dict(new_data[author])      # Group by author     new_data_full = {author: deepcopy(data) for author in new_data}...

[View in documentation](process_bad_commit_report.py_docs.md)

### `new_failures_with_bad_commit`

Occurrences: 6

Context: ..."""An internal script to process `new_failures_with_bad_commit.json` produced by `utils/check_bad_commit.py`.  T...

[View in documentation](process_bad_commit_report.py_docs.md)

### `new_failures_with_bad_commit_grouped_by_authors`

Occurrences: 4

Context: ...v in _data.items() if len(v) > 0}      with open("new_failures_with_bad_commit_grouped_by_authors.json", "w") as fp:         json.dump(new_data_ful...

[View in documentation](process_bad_commit_report.py_docs.md)

### `path_in_repo`

Occurrences: 2

Context: ...eobj="new_failures_with_bad_commit.json",         path_in_repo=f"{report_repo_folder}/ci_results_{job_name}/new_...

[View in documentation](process_bad_commit_report.py_docs.md)

### `path_or_fileobj`

Occurrences: 2

Context: ...alse)      commit_info = api.upload_file(         path_or_fileobj="new_failures_with_bad_commit.json",         path...

[View in documentation](process_bad_commit_report.py_docs.md)

### `repo_id`

Occurrences: 2

Context: ...name}/new_failures_with_bad_commit.json",         repo_id=report_repo_id,         repo_type="dataset",     ...

[View in documentation](process_bad_commit_report.py_docs.md)

### `repo_type`

Occurrences: 2

Context: ...it.json",         repo_id=report_repo_id,         repo_type="dataset",         token=os.environ.get("TRANSFOR...

[View in documentation](process_bad_commit_report.py_docs.md)

### `report_repo_folder`

Occurrences: 7

Context: ...led run, upload the reports to a subfolder under `report_repo_folder`     report_repo_subfolder = ""     if os.getenv(...

[View in documentation](process_bad_commit_report.py_docs.md)

### `report_repo_id`

Occurrences: 4

Context: ...report_repo_folder}/{report_repo_subfolder}"      report_repo_id = os.getenv("REPORT_REPO_ID")      with open("new...

[View in documentation](process_bad_commit_report.py_docs.md)

### `report_repo_subfolder`

Occurrences: 6

Context: ...rts to a subfolder under `report_repo_folder`     report_repo_subfolder = ""     if os.getenv("GITHUB_EVENT_NAME") != "sc...

[View in documentation](process_bad_commit_report.py_docs.md)

### `team_members`

Occurrences: 2

Context: ...LOAD_TOKEN", None),     )      # TODO: extend     team_members = [         "ArthurZucker",         "Cyrilvallez"...

[View in documentation](process_bad_commit_report.py_docs.md)

### `upload_file`

Occurrences: 2

Context: ...ent=4, ensure_ascii=False)      commit_info = api.upload_file(         path_or_fileobj="new_failures_with_bad_c...

[View in documentation](process_bad_commit_report.py_docs.md)

### `workflow_run`

Occurrences: 2

Context: ..._subfolder = f"runs/{report_repo_subfolder}"      workflow_run = get_last_daily_ci_run(         token=os.environ...

[View in documentation](process_bad_commit_report.py_docs.md)

### `workflow_run_created_time`

Occurrences: 2

Context: ...kflow_run_id=os.getenv("GITHUB_RUN_ID")     )     workflow_run_created_time = workflow_run["created_at"]      report_repo_fol...

[View in documentation](process_bad_commit_report.py_docs.md)

### `workflow_run_id`

Occurrences: 1

Context: ...      token=os.environ["ACCESS_REPO_INFO_TOKEN"], workflow_run_id=os.getenv("GITHUB_RUN_ID")     )     workflow_run...

[View in documentation](process_bad_commit_report.py_docs.md)

