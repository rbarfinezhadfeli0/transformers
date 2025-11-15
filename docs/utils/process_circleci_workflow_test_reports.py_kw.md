# Keywords: process_circleci_workflow_test_reports.py

**File**: `utils/process_circleci_workflow_test_reports.py`
**Keywords extracted**: 21

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--workflow_id", type=s...

[View in documentation](process_circleci_workflow_test_reports.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](process_circleci_workflow_test_reports.py_docs.md)

### `add_argument`

Occurrences: 1

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--workflow_id", type=str, required=True)     arg...

[View in documentation](process_circleci_workflow_test_reports.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import json import os  import requests   if __nam...

[View in documentation](process_circleci_workflow_test_reports.py_docs.md)

### `exist_ok`

Occurrences: 3

Context: ...s = r.json()["items"]      os.makedirs("outputs", exist_ok=True)      workflow_summary = {}     # for each j...

[View in documentation](process_circleci_workflow_test_reports.py_docs.md)

### `job_artifacts`

Occurrences: 2

Context: ... os.environ.get("CIRCLE_TOKEN", "")})             job_artifacts = r.json()["items"]              os.makedirs(job[...

[View in documentation](process_circleci_workflow_test_reports.py_docs.md)

### `job_name`

Occurrences: 2

Context: ... indent=4)      new_workflow_summary = {}     for job_name, job_summary in workflow_summary.items():        ...

[View in documentation](process_circleci_workflow_test_reports.py_docs.md)

### `job_number`

Occurrences: 1

Context: .../circleci.com/api/v2/project/{project_slug}/{job['job_number']}/artifacts"             r = requests.get(url, h...

[View in documentation](process_circleci_workflow_test_reports.py_docs.md)

### `job_summary`

Occurrences: 2

Context: ...      new_workflow_summary = {}     for job_name, job_summary in workflow_summary.items():         for test, st...

[View in documentation](process_circleci_workflow_test_reports.py_docs.md)

### `job_test_summaries`

Occurrences: 3

Context: ...tputs/{job['name']}", exist_ok=True)              job_test_summaries = {}             for artifact in job_artifacts:  ...

[View in documentation](process_circleci_workflow_test_reports.py_docs.md)

### `json`

Occurrences: 7

Context: ...tations under the License. import argparse import json import os  import requests   if __name__ == "__ma...

[View in documentation](process_circleci_workflow_test_reports.py_docs.md)

### `new_workflow_summary`

Occurrences: 9

Context: ...            json.dump(summary, fp, indent=4)      new_workflow_summary = {}     for job_name, job_summary in workflow_su...

[View in documentation](process_circleci_workflow_test_reports.py_docs.md)

### `node_index`

Occurrences: 4

Context: ...dswith("/summary_short.txt"):                     node_index = artifact["node_index"]                     url ...

[View in documentation](process_circleci_workflow_test_reports.py_docs.md)

### `node_test_summary`

Occurrences: 2

Context: ...         summary = {}             for node_index, node_test_summary in job_test_summaries.items():                 fo...

[View in documentation](process_circleci_workflow_test_reports.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...w_id", type=str, required=True)     args = parser.parse_args()     workflow_id = args.workflow_id      r = req...

[View in documentation](process_circleci_workflow_test_reports.py_docs.md)

### `project_slug`

Occurrences: 3

Context: ..., download artifacts     for job in jobs:         project_slug = job["project_slug"]         if job["name"].star...

[View in documentation](process_circleci_workflow_test_reports.py_docs.md)

### `requests`

Occurrences: 4

Context: ...se. import argparse import json import os  import requests   if __name__ == "__main__":     parser = argpars...

[View in documentation](process_circleci_workflow_test_reports.py_docs.md)

### `summary_short`

Occurrences: 1

Context: ...swith("reports/") and artifact["path"].endswith("/summary_short.txt"):                     node_index = artifact[...

[View in documentation](process_circleci_workflow_test_reports.py_docs.md)

### `test_summary`

Occurrences: 4

Context: ...ron.get("CIRCLE_TOKEN", "")})                     test_summary = r.text                     job_test_summaries[n...

[View in documentation](process_circleci_workflow_test_reports.py_docs.md)

### `workflow_id`

Occurrences: 4

Context: ...parse.ArgumentParser()     parser.add_argument("--workflow_id", type=str, required=True)     args = parser.pars...

[View in documentation](process_circleci_workflow_test_reports.py_docs.md)

### `workflow_summary`

Occurrences: 3

Context: ...]      os.makedirs("outputs", exist_ok=True)      workflow_summary = {}     # for each job, download artifacts     f...

[View in documentation](process_circleci_workflow_test_reports.py_docs.md)

