# Keywords: get_github_job_time.py

**File**: `utils/get_github_job_time.py`
**Keywords extracted**: 26

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ..._run_id 2945609517     """      parser = argparse.ArgumentParser()     # Required parameters     parser.add_argume...

[View in documentation](get_github_job_time.py_docs.md)

### `GitHub`

Occurrences: 3

Context: ...:     """Extract time info from a single job in a GitHub Actions workflow run"""      job_info = {}      s...

[View in documentation](get_github_job_time.py_docs.md)

### `add_argument`

Occurrences: 1

Context: ...mentParser()     # Required parameters     parser.add_argument("--workflow_run_id", type=str, required=True, hel...

[View in documentation](get_github_job_time.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...import argparse import math import traceback  import dateutil.par...

[View in documentation](get_github_job_time.py_docs.md)

### `completed_at`

Occurrences: 2

Context: ... {}      start = job["started_at"]     end = job["completed_at"]      start_datetime = date_parser.parse(start) ...

[View in documentation](get_github_job_time.py_docs.md)

### `date_parser`

Occurrences: 3

Context: ... math import traceback  import dateutil.parser as date_parser import requests   def extract_time_from_single_jo...

[View in documentation](get_github_job_time.py_docs.md)

### `dateutil.parser`

Occurrences: 1

Context: ...ort argparse import math import traceback  import dateutil.parser as date_parser import requests   def extract_time...

[View in documentation](get_github_job_time.py_docs.md)

### `duration_in_min`

Occurrences: 2

Context: ...t)     end_datetime = date_parser.parse(end)      duration_in_min = round((end_datetime - start_datetime).total_sec...

[View in documentation](get_github_job_time.py_docs.md)

### `end_datetime`

Occurrences: 2

Context: ...    start_datetime = date_parser.parse(start)     end_datetime = date_parser.parse(end)      duration_in_min = r...

[View in documentation](get_github_job_time.py_docs.md)

### `extract_time_from_single_job`

Occurrences: 3

Context: ...eutil.parser as date_parser import requests   def extract_time_from_single_job(job):     """Extract time info from a single job ...

[View in documentation](get_github_job_time.py_docs.md)

### `format_exc`

Occurrences: 1

Context: ...Unknown error, could not fetch links:\n{traceback.format_exc()}")      return {}   if __name__ == "__main__": ...

[View in documentation](get_github_job_time.py_docs.md)

### `get_github_job_time`

Occurrences: 1

Context: ..."__main__":     r"""     Example:          python get_github_job_time.py --workflow_run_id 2945609517     """      pars...

[View in documentation](get_github_job_time.py_docs.md)

### `get_job_time`

Occurrences: 2

Context: ...on"] = duration_in_min      return job_info   def get_job_time(workflow_run_id, token=None):     """Extract time...

[View in documentation](get_github_job_time.py_docs.md)

### `job_info`

Occurrences: 5

Context: ...ngle job in a GitHub Actions workflow run"""      job_info = {}      start = job["started_at"]     end = job...

[View in documentation](get_github_job_time.py_docs.md)

### `job_time`

Occurrences: 8

Context: ...t = requests.get(url, headers=headers).json()     job_time = {}      try:         job_time.update({job["name...

[View in documentation](get_github_job_time.py_docs.md)

### `math`

Occurrences: 2

Context: ...import argparse import math import traceback  import dateutil.parser as date_...

[View in documentation](get_github_job_time.py_docs.md)

### `pages_to_iterate_over`

Occurrences: 2

Context: ...ngle_job(job) for job in result["jobs"]})         pages_to_iterate_over = math.ceil((result["total_count"] - 100) / 100) ...

[View in documentation](get_github_job_time.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...tHub Actions workflow run id.")     args = parser.parse_args()      job_time = get_job_time(args.workflow_run_...

[View in documentation](get_github_job_time.py_docs.md)

### `per_page`

Occurrences: 1

Context: .../transformers/actions/runs/{workflow_run_id}/jobs?per_page=100"     result = requests.get(url, headers=heade...

[View in documentation](get_github_job_time.py_docs.md)

### `requests`

Occurrences: 3

Context: ...ack  import dateutil.parser as date_parser import requests   def extract_time_from_single_job(job):     """E...

[View in documentation](get_github_job_time.py_docs.md)

### `start_datetime`

Occurrences: 2

Context: ...["started_at"]     end = job["completed_at"]      start_datetime = date_parser.parse(start)     end_datetime = dat...

[View in documentation](get_github_job_time.py_docs.md)

### `started_at`

Occurrences: 2

Context: ...kflow run"""      job_info = {}      start = job["started_at"]     end = job["completed_at"]      start_dateti...

[View in documentation](get_github_job_time.py_docs.md)

### `total_count`

Occurrences: 1

Context: ...       pages_to_iterate_over = math.ceil((result["total_count"] - 100) / 100)          for i in range(pages_to_...

[View in documentation](get_github_job_time.py_docs.md)

### `total_seconds`

Occurrences: 1

Context: ...on_in_min = round((end_datetime - start_datetime).total_seconds() / 60.0)      job_info["started_at"] = start    ...

[View in documentation](get_github_job_time.py_docs.md)

### `traceback`

Occurrences: 2

Context: ...import argparse import math import traceback  import dateutil.parser as date_parser import req...

[View in documentation](get_github_job_time.py_docs.md)

### `workflow_run_id`

Occurrences: 5

Context: ...on_in_min      return job_info   def get_job_time(workflow_run_id, token=None):     """Extract time info for all jo...

[View in documentation](get_github_job_time.py_docs.md)

