# Keywords: get_previous_daily_ci.py

**File**: `utils/get_previous_daily_ci.py`
**Keywords extracted**: 31

---

## Keyword Index

### `ZipFile`

Occurrences: 1

Context: ...tput_dir, artifact_name)             with zipfile.ZipFile(artifact_zip_path) as z:                 z.extrac...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `artifact_name`

Occurrences: 11

Context: ...       downloaded_artifact_names = []         for artifact_name in artifact_names:             if artifact_name i...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `artifact_names`

Occurrences: 7

Context: ...e,     workflow_id=None,     commit_sha=None,     artifact_names=None, ):     """Get the artifacts of last complet...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `artifact_url`

Occurrences: 3

Context: ...artifact_name in artifacts_links:                 artifact_url = artifacts_links[artifact_name]                 ...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `artifact_zip_path`

Occurrences: 3

Context: ...tifact_name in downloaded_artifact_names:         artifact_zip_path = os.path.join(output_dir, f"{artifact_name}.zip"...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `artifacts_links`

Occurrences: 4

Context: ...    )     if workflow_run_id is not None:         artifacts_links = get_artifacts_links(workflow_run_id=workflow_ru...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `commit_sha`

Occurrences: 17

Context: ...un(token, workflow_run_id=None, workflow_id=None, commit_sha=None):     """Get the last completed workflow run...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `download_artifact`

Occurrences: 2

Context: ...port requests from get_ci_error_statistics import download_artifact, get_artifacts_links   def get_daily_ci_runs(toke...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `downloaded_artifact_names`

Occurrences: 5

Context: ... artifact_names = artifacts_links.keys()          downloaded_artifact_names = []         for artifact_name in artifact_names:...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `exclude_pull_requests`

Occurrences: 1

Context: ...only `num_runs` results     url += f"?branch=main&exclude_pull_requests=true&per_page={num_runs}"      result = requests....

[View in documentation](get_previous_daily_ci.py_docs.md)

### `file_path`

Occurrences: 3

Context: ...        for filename in filename:                 file_path = os.path.join(target_dir, filename)             ...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `get_artifacts_links`

Occurrences: 2

Context: ...get_ci_error_statistics import download_artifact, get_artifacts_links   def get_daily_ci_runs(token, num_runs=7, workfl...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `get_ci_error_statistics`

Occurrences: 1

Context: ...import os import zipfile  import requests from get_ci_error_statistics import download_artifact, get_artifacts_links   d...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `get_daily_ci_runs`

Occurrences: 2

Context: ...port download_artifact, get_artifacts_links   def get_daily_ci_runs(token, num_runs=7, workflow_id=None):     """Get ...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `get_last_daily_ci_artifacts`

Occurrences: 2

Context: ...ead_sha"]      return workflow_run_head_sha   def get_last_daily_ci_artifacts(     output_dir,     token,     workflow_run_id=N...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `get_last_daily_ci_reports`

Occurrences: 1

Context: ...)          return downloaded_artifact_names   def get_last_daily_ci_reports(     output_dir,     token,     workflow_run_id=N...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `get_last_daily_ci_run`

Occurrences: 3

Context: ...["workflow_runs"]      return workflow_runs   def get_last_daily_ci_run(token, workflow_run_id=None, workflow_id=None, co...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `get_last_daily_ci_run_commit`

Occurrences: 1

Context: ...kflow_run["id"]      return workflow_run_id   def get_last_daily_ci_run_commit(token, workflow_run_id=None, workflow_id=None, co...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `get_last_daily_ci_workflow_run_id`

Occurrences: 2

Context: ...             break      return workflow_run   def get_last_daily_ci_workflow_run_id(token, workflow_run_id=None, workflow_id=None, co...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `head_sha`

Occurrences: 3

Context: ...turn the latest completed run with `workflow_run["head_sha"]` matching the specified sha.         elif commi...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `num_runs`

Occurrences: 3

Context: ...et_artifacts_links   def get_daily_ci_runs(token, num_runs=7, workflow_id=None):     """Get the workflow run...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `output_dir`

Occurrences: 7

Context: ...n_head_sha   def get_last_daily_ci_artifacts(     output_dir,     token,     workflow_run_id=None,     workflo...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `per_page`

Occurrences: 1

Context: ... url += f"?branch=main&exclude_pull_requests=true&per_page={num_runs}"      result = requests.get(f"{url}&ev...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `requests`

Occurrences: 5

Context: ...import os import zipfile  import requests from get_ci_error_statistics import download_arti...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `target_dir`

Occurrences: 4

Context: ...if os.path.isfile(artifact_zip_path):             target_dir = os.path.join(output_dir, artifact_name)        ...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `workflow_id`

Occurrences: 21

Context: ..._links   def get_daily_ci_runs(token, num_runs=7, workflow_id=None):     """Get the workflow runs of the schedu...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `workflow_run`

Occurrences: 16

Context: ...flow_run_id = os.environ["GITHUB_RUN_ID"]         workflow_run = requests.get(             f"https://api.github....

[View in documentation](get_previous_daily_ci.py_docs.md)

### `workflow_run_head_sha`

Occurrences: 3

Context: ...w_id=workflow_id, commit_sha=commit_sha     )     workflow_run_head_sha = None     if workflow_run is not None:         w...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `workflow_run_id`

Occurrences: 27

Context: ....com/repos/huggingface/transformers/actions/runs/{workflow_run_id}     # and check the `workflow_id` key.      if n...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `workflow_runs`

Occurrences: 8

Context: ...url}&event=schedule", headers=headers).json()     workflow_runs = result["workflow_runs"]     if len(workflow_run...

[View in documentation](get_previous_daily_ci.py_docs.md)

### `zipfile`

Occurrences: 2

Context: ...import os import zipfile  import requests from get_ci_error_statistics imp...

[View in documentation](get_previous_daily_ci.py_docs.md)

