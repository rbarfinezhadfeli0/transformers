# Keywords: notification_service_doc_tests.py

**File**: `utils/notification_service_doc_tests.py`
**Keywords extracted**: 67

---

## Keyword Index

### `Artifact`

Occurrences: 3

Context: ...t   def retrieve_available_artifacts():     class Artifact:         def __init__(self, name: str):          ...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `GitHub`

Occurrences: 1

Context: ...          "text": {"type": "plain_text", "text": "GitHub Action job", "emoji": True},                 "url...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2022 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `Message`

Occurrences: 2

Context: ...    in_error = False      return failures   class Message:     def __init__(self, title: str, doc_test_resu...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `UnicodeDecodeError`

Occurrences: 1

Context: ...file.split(".")[0]] = f.read()             except UnicodeDecodeError as e:                 raise ValueError(f"Could no...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...     if self.thread_ts is None:             raise ValueError("Can only post reply if a post has been made.")  ...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `WebClient`

Occurrences: 2

Context: ..._statistics import get_jobs from slack_sdk import WebClient   client = WebClient(token=os.environ["CI_SLACK_B...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...lse      return failures   class Message:     def __init__(self, title: str, doc_test_results: dict):       ...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `__str__`

Occurrences: 1

Context: ...e = name             self.paths = []          def __str__(self):             return self.name          def ...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `add_path`

Occurrences: 2

Context: ...(self):             return self.name          def add_path(self, path: str):             self.paths.append({...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `all_failures`

Occurrences: 2

Context: ...         job_result["failures"] = {}              all_failures = extract_first_line_failure(artifact["failures_s...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `all_results`

Occurrences: 2

Context: ...     @property     def time(self) -> str:         all_results = [*self.doc_test_results.values()]         time_...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `artifact_key`

Occurrences: 1

Context: ...ble_artifacts()      doc_test_results = {}     # `artifact_key` is the artifact path     for artifact_obj in ava...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `artifact_name`

Occurrences: 7

Context: ...tdir())     for directory in directories:         artifact_name = directory         if artifact_name not in _avai...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `artifact_name_to_job_map`

Occurrences: 3

Context: ...n=os.environ["ACCESS_REPO_INFO_TOKEN"]     )      artifact_name_to_job_map = {}     for job in github_actions_jobs:         ...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `artifact_obj`

Occurrences: 2

Context: ...    # `artifact_key` is the artifact path     for artifact_obj in available_artifacts.values():         artifact...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `artifact_path`

Occurrences: 5

Context: ...fact_obj in available_artifacts.values():         artifact_path = artifact_obj.paths[0]         if not artifact_p...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `available_artifacts`

Occurrences: 2

Context: ...p[artifact_name] = job                 break      available_artifacts = retrieve_available_artifacts()      doc_test_re...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `category_failures`

Occurrences: 4

Context: ...,             },         }      @property     def category_failures(self) -> list[dict]:         failure_blocks = [] ...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `doc_test_results`

Occurrences: 15

Context: ...class Message:     def __init__(self, title: str, doc_test_results: dict):         self.title = title          self....

[View in documentation](notification_service_doc_tests.py_docs.md)

### `doc_tests_gpu_test_reports_`

Occurrences: 2

Context: ...         if not artifact_path["path"].startswith("doc_tests_gpu_test_reports_"):             continue          # change "_" bac...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `ensure_ascii`

Occurrences: 1

Context: ...") as fp:         json.dump(doc_test_results, fp, ensure_ascii=False, indent=4)      message = Message("[INFO] R...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `error_message`

Occurrences: 1

Context: ...      #   - failures: dict in the format 'test': 'error_message'         job_result = {}         doc_test_results...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `error_out`

Occurrences: 1

Context: ...urn json.dumps(blocks)      @staticmethod     def error_out():         payload = [             {             ...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...d as artifact     os.makedirs("doc_test_results", exist_ok=True)     with open("doc_test_results/doc_test_re...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `extract_first_line_failure`

Occurrences: 2

Context: ...1])      return failed, success, time_spent   def extract_first_line_failure(failures_short_lines):     failures = {}     file...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `failure_blocks`

Occurrences: 3

Context: ...ef category_failures(self) -> list[dict]:         failure_blocks = []          MAX_ERROR_TEXT = 3000 - len("The fo...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `failure_text`

Occurrences: 8

Context: ...X_ERROR_TEXT = 3000 - len("[Truncated]")          failure_text = ""         for key, value in failures.items(): ...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `failures`

Occurrences: 26

Context: ...act_first_line_failure(failures_short_lines):     failures = {}     file = None     in_error = False     for...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `failures_short`

Occurrences: 1

Context: ...l_failures = extract_first_line_failure(artifact["failures_short"])             for line in artifact["summary_shor...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `failures_short_lines`

Occurrences: 2

Context: ...cess, time_spent   def extract_first_line_failure(failures_short_lines):     failures = {}     file = None     in_error ...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `file_path`

Occurrences: 2

Context: ...         if "::" in line:                         file_path, test = line.split("::")                     else...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `get_ci_error_statistics`

Occurrences: 1

Context: ...import json import os import re import time  from get_ci_error_statistics import get_jobs from slack_sdk import WebClient  ...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `get_jobs`

Occurrences: 2

Context: ... import time  from get_ci_error_statistics import get_jobs from slack_sdk import WebClient   client = WebCli...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `get_reply_blocks`

Occurrences: 2

Context: ...ayload,             text=text,         )      def get_reply_blocks(self, job_name, job_link, failures, text):       ...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `github_actions_jobs`

Occurrences: 2

Context: ...NNEL_ID = os.environ["SLACK_REPORT_CHANNEL"]      github_actions_jobs = get_jobs(         workflow_run_id=os.environ["G...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `handle_test_results`

Occurrences: 2

Context: ...ent(token=os.environ["CI_SLACK_BOT_TOKEN"])   def handle_test_results(test_results):     expressions = test_results.spl...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `header`

Occurrences: 4

Context: ...minutes)}m{int(seconds)}s"      @property     def header(self) -> dict:         return {"type": "header", ...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `html_url`

Occurrences: 1

Context: ...th["path"]]         job_result["job_link"] = job["html_url"]         job_result["category"] = "Python Exampl...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `in_error`

Occurrences: 4

Context: ...ort_lines):     failures = {}     file = None     in_error = False     for line in failures_short_lines.spli...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `job_link`

Occurrences: 5

Context: ...      )      def get_reply_blocks(self, job_name, job_link, failures, text):         # `text` must be less t...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `job_name`

Occurrences: 8

Context: ...t=text,         )      def get_reply_blocks(self, job_name, job_link, failures, text):         # `text` must...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `job_result`

Occurrences: 20

Context: ... self.title = title          self.n_success = sum(job_result["n_success"] for job_result in doc_test_results.v...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `json`

Occurrences: 9

Context: ...ions and # limitations under the License.  import json import os import re import time  from get_ci_erro...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `line_length`

Occurrences: 3

Context: ...ailures:\n\n\n\n") - len("[Truncated]\n")         line_length = 40         category_failures = {k: v["failed"] ...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `n_failures`

Occurrences: 10

Context: ...result in doc_test_results.values())         self.n_failures = sum(job_result["n_failures"] for job_result in ...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `n_success`

Occurrences: 4

Context: ...: dict):         self.title = title          self.n_success = sum(job_result["n_success"] for job_result in d...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `n_tests`

Occurrences: 4

Context: ...result in doc_test_results.values())         self.n_tests = self.n_success + self.n_failures          # Fai...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `new_text`

Occurrences: 6

Context: ..., failure in enumerate(failures):                 new_text = text + f"`{failure}`\n"                 if len(...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `no_failures`

Occurrences: 2

Context: ...ext", "text": self.title}}      @property     def no_failures(self) -> dict:         return {             "type...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `payload`

Occurrences: 8

Context: ...     return failure_blocks      @property     def payload(self) -> str:         blocks = [self.header]     ...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `plain_text`

Occurrences: 9

Context: ...      return {"type": "header", "text": {"type": "plain_text", "text": self.title}}      @property     def no_...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `post`

Occurrences: 4

Context: ...",             blocks=payload,         )      def post(self):         print("Sending the following paylo...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `post_reply`

Occurrences: 2

Context: ...kdwn", "text": failure_text}},         ]      def post_reply(self):         if self.thread_ts is None:        ...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `retrieve_artifact`

Occurrences: 2

Context: ...           )                  time.sleep(1)   def retrieve_artifact(name: str):     _artifact = {}      if os.path.ex...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `retrieve_available_artifacts`

Occurrences: 2

Context: ...ame, file)}.") from e      return _artifact   def retrieve_available_artifacts():     class Artifact:         def __init__(self,...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `single_category_failures`

Occurrences: 2

Context: ...ults.items() if isinstance(v, dict)}          def single_category_failures(category, failures):             text = ""       ...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `slack_sdk`

Occurrences: 1

Context: ...from get_ci_error_statistics import get_jobs from slack_sdk import WebClient   client = WebClient(token=os.en...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `sorted_dict`

Occurrences: 2

Context: ...ly post reply if a post has been made.")          sorted_dict = sorted(self.doc_test_results.items(), key=lambd...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `summary_short`

Occurrences: 1

Context: ...ilures_short"])             for line in artifact["summary_short"].split("\n"):                 if re.search("FAIL...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `test_results`

Occurrences: 2

Context: ...["CI_SLACK_BOT_TOKEN"])   def handle_test_results(test_results):     expressions = test_results.split(" ")      ...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `thread_ts`

Occurrences: 4

Context: ...n_failures else "All tests passed."          self.thread_ts = client.chat_postMessage(             channel=SL...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `time`

Occurrences: 8

Context: ... License.  import json import os import re import time  from get_ci_error_statistics import get_jobs fro...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `time_parts`

Occurrences: 7

Context: ... = 0          for time in time_spent:             time_parts = time.split(":")              # Time can be form...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `time_spent`

Occurrences: 9

Context: ... it is too long, those signs are not present.     time_spent = expressions[-2] if "=" in expressions[-1] else ...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `total_secs`

Occurrences: 5

Context: ...r in all_results if len(r["time_spent"])]         total_secs = 0          for time in time_spent:             ...

[View in documentation](notification_service_doc_tests.py_docs.md)

### `workflow_run_id`

Occurrences: 1

Context: ...EL"]      github_actions_jobs = get_jobs(         workflow_run_id=os.environ["GITHUB_RUN_ID"], token=os.environ["AC...

[View in documentation](notification_service_doc_tests.py_docs.md)

