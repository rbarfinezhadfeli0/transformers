# Keywords: get_ci_error_statistics.py

**File**: `utils/get_ci_error_statistics.py`
**Keywords extracted**: 58

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `Counter`

Occurrences: 4

Context: ... traceback import zipfile from collections import Counter  import requests   def get_jobs(workflow_run_id, ...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `GitHub`

Occurrences: 6

Context: ...low_run_id, token=None):     """Extract jobs in a GitHub Actions workflow run"""      headers = None     i...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...mes in the caller and callee.     # For example, `PyTorch 1.11 / Model tests (models/albert, single-gpu)`. ...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...f len(errors) != len(failed_tests):         raise ValueError(             f"`errors` and `failed_tests` should...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `ZipFile`

Occurrences: 1

Context: ..._tests = []     job_name = None      with zipfile.ZipFile(artifact_zip_path) as z:         for filename in ...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...mentParser()     # Required parameters     parser.add_argument("--workflow_run_id", type=str, required=True, hel...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `allow_redirects`

Occurrences: 2

Context: ...ult = requests.get(artifact_url, headers=headers, allow_redirects=False)     download_url = result.headers["Locatio...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `archive_download_url`

Occurrences: 2

Context: ...    artifacts.update({artifact["name"]: artifact["archive_download_url"] for artifact in result["artifacts"]})         p...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...import argparse import json import math import os import time imp...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `artifact_dir`

Occurrences: 3

Context: ...d_tests)]      return result   def get_all_errors(artifact_dir, job_links=None):     """Extract errors from all ...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `artifact_name`

Occurrences: 2

Context: ...t_exc()}")      return {}   def download_artifact(artifact_name, artifact_url, output_dir, token):     """Downloa...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `artifact_url`

Occurrences: 2

Context: ... return {}   def download_artifact(artifact_name, artifact_url, output_dir, token):     """Download a GitHub Act...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `artifact_zip_path`

Occurrences: 3

Context: ...se.content)   def get_errors_from_single_artifact(artifact_zip_path, job_links=None):     """Extract errors from a do...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `collections`

Occurrences: 1

Context: ... import time import traceback import zipfile from collections import Counter  import requests   def get_jobs(wo...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `download_artifact`

Occurrences: 2

Context: ...\n{traceback.format_exc()}")      return {}   def download_artifact(artifact_name, artifact_url, output_dir, token): ...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `download_url`

Occurrences: 2

Context: ..._url, headers=headers, allow_redirects=False)     download_url = result.headers["Location"]     response = reque...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `ensure_ascii`

Occurrences: 3

Context: ...="UTF-8") as fp:         json.dump(job_links, fp, ensure_ascii=False, indent=4)      artifacts = get_artifacts_l...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `error_counts`

Occurrences: 3

Context: ...])         counts = counter.most_common()         error_counts = {error: count for error, count in counts if (er...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `error_filter`

Occurrences: 6

Context: ...))      return errors   def reduce_by_error(logs, error_filter=None):     """count each error"""      counter = ...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `error_line`

Occurrences: 3

Context: ...      try:                                     # `error_line` is the place where `error` occurs               ...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...er.parse_args()      os.makedirs(args.output_dir, exist_ok=True)      _job_links = get_job_links(args.workfl...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `failed_tests`

Occurrences: 8

Context: ... artifact (in .zip format)"""     errors = []     failed_tests = []     job_name = None      with zipfile.ZipFil...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `failures_line`

Occurrences: 2

Context: ... # read the file                 if filename in ["failures_line.txt", "summary_short.txt", "job_name.txt"]:      ...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `file_path`

Occurrences: 2

Context: ...uests.get(download_url, allow_redirects=True)     file_path = os.path.join(output_dir, f"{artifact_name}.zip"...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `format_exc`

Occurrences: 3

Context: ...Unknown error, could not fetch links:\n{traceback.format_exc()}")      return []   def get_job_links(workflow_...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `get_all_errors`

Occurrences: 2

Context: ...p(errors, failed_tests)]      return result   def get_all_errors(artifact_dir, job_links=None):     """Extract err...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `get_artifacts_links`

Occurrences: 2

Context: ...\n{traceback.format_exc()}")      return {}   def get_artifacts_links(workflow_run_id, token=None):     """Get all arti...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `get_errors_from_single_artifact`

Occurrences: 2

Context: ...) as fp:         fp.write(response.content)   def get_errors_from_single_artifact(artifact_zip_path, job_links=None):     """Extrac...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `get_job_links`

Occurrences: 2

Context: ...\n{traceback.format_exc()}")      return []   def get_job_links(workflow_run_id, token=None):     """Extract job ...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `get_jobs`

Occurrences: 1

Context: ...collections import Counter  import requests   def get_jobs(workflow_run_id, token=None):     """Extract jobs...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `get_model`

Occurrences: 2

Context: ...em[1]["count"], reverse=True))     return r   def get_model(test):     """Get the model name from a test meth...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `html_url`

Occurrences: 2

Context: ... try:         job_links.update({job["name"]: job["html_url"] for job in result["jobs"]})         pages_to_it...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `job_link`

Occurrences: 3

Context: ...have some"             " problem."         )      job_link = None     if job_name and job_links:         job...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `job_links`

Occurrences: 16

Context: ...t = requests.get(url, headers=headers).json()     job_links = {}      try:         job_links.update({job["nam...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `job_name`

Occurrences: 6

Context: ...mat)"""     errors = []     failed_tests = []     job_name = None      with zipfile.ZipFile(artifact_zip_pat...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `json`

Occurrences: 17

Context: ...import argparse import json import math import os import time import tracebac...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `make_github_table`

Occurrences: 2

Context: ...em[1]["count"], reverse=True))     return r   def make_github_table(reduced_by_error):     header = "| no. | error | ...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `make_github_table_per_model`

Occurrences: 2

Context: ...s.append(line)      return "\n".join(lines)   def make_github_table_per_model(reduced_by_model):     header = "| model | no. of...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `math`

Occurrences: 4

Context: ...import argparse import json import math import os import time import traceback import zip...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `most_common`

Occurrences: 5

Context: ...update([x[1] for x in logs])     counts = counter.most_common()     r = {}     for error, count in counts:     ...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `n_errors`

Occurrences: 3

Context: ...er is None or error not in error_filter)}         n_errors = sum(error_counts.values())         if n_errors ...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `output_dir`

Occurrences: 11

Context: ...ef download_artifact(artifact_name, artifact_url, output_dir, token):     """Download a GitHub Action artifact...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `pages_to_iterate_over`

Occurrences: 6

Context: ... try:         jobs.extend(result["jobs"])         pages_to_iterate_over = math.ceil((result["total_count"] - 100) / 100) ...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... has actions:read permission.")     args = parser.parse_args()      os.makedirs(args.output_dir, exist_ok=True...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `per_page`

Occurrences: 3

Context: .../transformers/actions/runs/{workflow_run_id}/jobs?per_page=100"     result = requests.get(url, headers=heade...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `reduce_by_error`

Occurrences: 2

Context: ...p, job_links=job_links))      return errors   def reduce_by_error(logs, error_filter=None):     """count each error...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `reduce_by_model`

Occurrences: 2

Context: ... else:         test = None      return test   def reduce_by_model(logs, error_filter=None):     """count each error...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `reduced_by_error`

Occurrences: 6

Context: ...verse=True))     return r   def make_github_table(reduced_by_error):     header = "| no. | error | status |"     sep...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `reduced_by_model`

Occurrences: 7

Context: ...\n".join(lines)   def make_github_table_per_model(reduced_by_model):     header = "| model | no. of errors | major e...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `requests`

Occurrences: 9

Context: ...t zipfile from collections import Counter  import requests   def get_jobs(workflow_run_id, token=None):     ...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `summary_short`

Occurrences: 2

Context: ...            if filename in ["failures_line.txt", "summary_short.txt", "job_name.txt"]:                     with z...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `time`

Occurrences: 2

Context: ...argparse import json import math import os import time import traceback import zipfile from collections ...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `total_count`

Occurrences: 3

Context: ...       pages_to_iterate_over = math.ceil((result["total_count"] - 100) / 100)          for i in range(pages_to_...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `traceback`

Occurrences: 4

Context: ...ort json import math import os import time import traceback import zipfile from collections import Counter  i...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `workflow_call`

Occurrences: 1

Context: ...rgs.token)     job_links = {}     # To deal with `workflow_call` event, where a job name is the combination of th...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `workflow_run_id`

Occurrences: 9

Context: ...ns import Counter  import requests   def get_jobs(workflow_run_id, token=None):     """Extract jobs in a GitHub Act...

[View in documentation](get_ci_error_statistics.py_docs.md)

### `zipfile`

Occurrences: 2

Context: ...ath import os import time import traceback import zipfile from collections import Counter  import requests ...

[View in documentation](get_ci_error_statistics.py_docs.md)

