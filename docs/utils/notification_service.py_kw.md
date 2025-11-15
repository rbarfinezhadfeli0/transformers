# Keywords: notification_service.py

**File**: `utils/notification_service.py`
**Keywords extracted**: 269

---

## Keyword Index

### `Artifact`

Occurrences: 5

Context: ...t   def retrieve_available_artifacts():     class Artifact:         def __init__(self, name: str, single_gpu...

[View in documentation](notification_service.py_docs.md)

### `AwesomeFormer`

Occurrences: 1

Context: ...he PR number in a commit title, for example, `Add AwesomeFormer model (#99999)`     pr_number_re = re.compile(r"\...

[View in documentation](notification_service.py_docs.md)

### `DeepSpeed`

Occurrences: 4

Context: ...directory",     "run_torch_cuda_extensions_gpu": "DeepSpeed",     "run_quantization_torch_gpu": "Quantization...

[View in documentation](notification_service.py_docs.md)

### `GitHub`

Occurrences: 3

Context: ...          "text": {"type": "plain_text", "text": "GitHub Action job", "emoji": True},                 "url...

[View in documentation](notification_service.py_docs.md)

### `HfApi`

Occurrences: 2

Context: ...ly_ci_workflow_run_id from huggingface_hub import HfApi from slack_sdk import WebClient   # A map associa...

[View in documentation](notification_service.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](notification_service.py_docs.md)

### `IndexError`

Occurrences: 1

Context: ... Any:     try:         return l.pop(i)     except IndexError:         return default   if __name__ == "__main_...

[View in documentation](notification_service.py_docs.md)

### `Message`

Occurrences: 5

Context: ... functools.reduce(operator.add, counters)   class Message:     def __init__(         self,         title: s...

[View in documentation](notification_service.py_docs.md)

### `PyTorch`

Occurrences: 10

Context: ..."Trainer & FSDP",     "run_pipelines_torch_gpu": "PyTorch pipelines",     "run_examples_gpu": "Examples dir...

[View in documentation](notification_service.py_docs.md)

### `UnicodeDecodeError`

Occurrences: 1

Context: ...file.split(".")[0]] = f.read()             except UnicodeDecodeError as e:                 raise ValueError(f"Could no...

[View in documentation](notification_service.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ...     if self.thread_ts is None:             raise ValueError("Can only post reply if a post has been made.")  ...

[View in documentation](notification_service.py_docs.md)

### `WebClient`

Occurrences: 2

Context: ...uggingface_hub import HfApi from slack_sdk import WebClient   # A map associating the job names (specified by...

[View in documentation](notification_service.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...(operator.add, counters)   class Message:     def __init__(         self,         title: str,         ci_tit...

[View in documentation](notification_service.py_docs.md)

### `__str__`

Occurrences: 1

Context: ...ulti_gpu             self.paths = []          def __str__(self):             return self.name          def ...

[View in documentation](notification_service.py_docs.md)

### `add_path`

Occurrences: 4

Context: ...(self):             return self.name          def add_path(self, path: str, gpu: str | None = None):        ...

[View in documentation](notification_service.py_docs.md)

### `additional_failures`

Occurrences: 2

Context: ...urn model_failure_sections      @property     def additional_failures(self) -> dict:         failures = {k: v["failed"]...

[View in documentation](notification_service.py_docs.md)

### `additional_files`

Occurrences: 12

Context: ...puts.job` in a workflow file) with the keys of # `additional_files`. job_to_test_map = {     "run_models_gpu": "Mode...

[View in documentation](notification_service.py_docs.md)

### `additional_results`

Occurrences: 31

Context: ..._title: str,         model_results: dict,         additional_results: dict,         selected_warnings: list | None = N...

[View in documentation](notification_service.py_docs.md)

### `all_additional_failures`

Occurrences: 4

Context: ...onary. Let's just add an empty entry.             all_additional_failures = dicts_to_sum([r["failed"] for r in additional_r...

[View in documentation](notification_service.py_docs.md)

### `all_failure_lines`

Occurrences: 5

Context: ...results = {job_name: prev_model_results}          all_failure_lines = {}         for job, job_result in sorted_dict: ...

[View in documentation](notification_service.py_docs.md)

### `all_results`

Occurrences: 2

Context: ...     @property     def time(self) -> str:         all_results = [*self.model_results.values(), *self.additional...

[View in documentation](notification_service.py_docs.md)

### `amd_daily_ci_workflows`

Occurrences: 2

Context: .../self-scheduled-flash-attn-caller.yml",     )     amd_daily_ci_workflows = (         "huggingface/transformers/.github/wor...

[View in documentation](notification_service.py_docs.md)

### `artifact_gpu`

Occurrences: 23

Context: ...    path = artifact_path_dict["path"]             artifact_gpu = artifact_path_dict["gpu"]              if path ...

[View in documentation](notification_service.py_docs.md)

### `artifact_name`

Occurrences: 25

Context: ...tdir())     for directory in directories:         artifact_name = directory          name_parts = artifact_name.s...

[View in documentation](notification_service.py_docs.md)

### `artifact_name_to_job_map`

Occurrences: 5

Context: ...["html_url"] for job in github_actions_jobs}      artifact_name_to_job_map = {}     for job in github_actions_jobs:         ...

[View in documentation](notification_service.py_docs.md)

### `artifact_names`

Occurrences: 4

Context: ...":             continue         else:             artifact_names = [f"ci_results_{job_name}"]             ci_artif...

[View in documentation](notification_service.py_docs.md)

### `artifact_path`

Occurrences: 5

Context: ...            time.sleep(1)   def retrieve_artifact(artifact_path: str, gpu: str | None):     if gpu not in [None, ...

[View in documentation](notification_service.py_docs.md)

### `artifact_path_dict`

Occurrences: 6

Context: ...or matrix_name in matrix_job_results:         for artifact_path_dict in available_artifacts[f"{report_name_prefix}_{ma...

[View in documentation](notification_service.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...ctual outputs for patched methods (`torch.testing.assert_close`, `assertEqual` etc.)                 if "capture...

[View in documentation](notification_service.py_docs.md)

### `available_artifacts`

Occurrences: 8

Context: ...p[artifact_name] = job                 break      available_artifacts = retrieve_available_artifacts()      test_catego...

[View in documentation](notification_service.py_docs.md)

### `button_text`

Occurrences: 3

Context: ...s avoid the CI report failing to be sent.         button_text = "Check warnings (Link not found)"         # Use...

[View in documentation](notification_service.py_docs.md)

### `captured_info`

Occurrences: 7

Context: ...es": {},             "job_link": {},             "captured_info": {},         }         for matrix_name in job_ma...

[View in documentation](notification_service.py_docs.md)

### `category_failures`

Occurrences: 9

Context: ...multi']).rjust(rjust)} | "      @property     def category_failures(self) -> dict:         if job_name != "run_models...

[View in documentation](notification_service.py_docs.md)

### `category_failures_report`

Occurrences: 4

Context: ...     if job_name != "run_models_gpu":             category_failures_report = ""             return {"type": "section", "text...

[View in documentation](notification_service.py_docs.md)

### `changed_model_failures_report`

Occurrences: 1

Context: ...os.path.join(os.getcwd(), f"ci_results_{job_name}/changed_model_failures_report.txt")                     with open(file_path, "w...

[View in documentation](notification_service.py_docs.md)

### `ci_artifacts`

Occurrences: 4

Context: ...ct_names = [f"ci_results_{job_name}"]             ci_artifacts = get_last_daily_ci_reports(                 arti...

[View in documentation](notification_service.py_docs.md)

### `ci_author`

Occurrences: 4

Context: ...ails = requests.get(ci_detail_url).json()         ci_author = ci_details["author"]["login"]          merged_b...

[View in documentation](notification_service.py_docs.md)

### `ci_detail_url`

Occurrences: 4

Context: ...    commit_number = ci_url.split("/")[-1]         ci_detail_url = f"https://api.github.com/repos/{repository_full...

[View in documentation](notification_service.py_docs.md)

### `ci_details`

Occurrences: 5

Context: ...itory_full_name}/commits/{commit_number}"         ci_details = requests.get(ci_detail_url).json()         ci_a...

[View in documentation](notification_service.py_docs.md)

### `ci_event`

Occurrences: 9

Context: ...workflow file (under the job `send_results`).     ci_event = os.environ["CI_EVENT"]      # To find the PR nu...

[View in documentation](notification_service.py_docs.md)

### `ci_name_in_report`

Occurrences: 3

Context: ...i_results_{job_name}/test_results_diff.json"      ci_name_in_report = ""     if job_name in job_to_test_map:         ...

[View in documentation](notification_service.py_docs.md)

### `ci_results_`

Occurrences: 33

Context: ...)         file_path = os.path.join(os.getcwd(), f"ci_results_{job_name}/model_failures_report.txt")         wit...

[View in documentation](notification_service.py_docs.md)

### `ci_sha`

Occurrences: 6

Context: ...    ci_title = os.environ.get("CI_TITLE", "")     ci_sha = os.environ.get("CI_SHA")      ci_url = None    ...

[View in documentation](notification_service.py_docs.md)

### `ci_title`

Occurrences: 23

Context: ...init__(         self,         title: str,         ci_title: str,         model_results: dict,         additi...

[View in documentation](notification_service.py_docs.md)

### `ci_title_block`

Occurrences: 2

Context: ...nd(title_block)          if ci_title:             ci_title_block = {"type": "section", "text": {"type": "mrkdwn", ...

[View in documentation](notification_service.py_docs.md)

### `ci_title_section`

Occurrences: 2

Context: ...ext", "text": self.title}}      @property     def ci_title_section(self) -> dict:         return {"type": "section",...

[View in documentation](notification_service.py_docs.md)

### `ci_url`

Occurrences: 8

Context: ...", "")     ci_sha = os.environ.get("CI_SHA")      ci_url = None     if ci_sha:         ci_url = f"https://...

[View in documentation](notification_service.py_docs.md)

### `collections`

Occurrences: 2

Context: ...limitations under the License.  import ast import collections import functools import json import operator impo...

[View in documentation](notification_service.py_docs.md)

### `commit_info`

Occurrences: 4

Context: ...ults_{job_name}/{filename}.json")                 commit_info = api.upload_file(                     path_or_fi...

[View in documentation](notification_service.py_docs.md)

### `commit_number`

Occurrences: 2

Context: ...e and author login to complete the report         commit_number = ci_url.split("/")[-1]         ci_detail_url = f...

[View in documentation](notification_service.py_docs.md)

### `commit_sha`

Occurrences: 1

Context: ...REPO_INFO_TOKEN"], workflow_id=other_workflow_id, commit_sha=ci_sha             )             other_workflow_r...

[View in documentation](notification_service.py_docs.md)

### `compare_job_sets`

Occurrences: 2

Context: ...ny  import requests from compare_test_runs import compare_job_sets from get_ci_error_statistics import get_jobs from...

[View in documentation](notification_service.py_docs.md)

### `compare_test_runs`

Occurrences: 1

Context: ...time from typing import Any  import requests from compare_test_runs import compare_job_sets from get_ci_error_statist...

[View in documentation](notification_service.py_docs.md)

### `compute_diff_for_failure_reports`

Occurrences: 2

Context: ...dwn", "text": category_failures_report}}      def compute_diff_for_failure_reports(self, curr_failure_report, prev_failure_report): ...

[View in documentation](notification_service.py_docs.md)

### `created_at`

Occurrences: 1

Context: ...  )     workflow_run_created_time = workflow_run["created_at"]     workflow_id = workflow_run["workflow_id"]  ...

[View in documentation](notification_service.py_docs.md)

### `curr_failure_report`

Occurrences: 2

Context: ...}      def compute_diff_for_failure_reports(self, curr_failure_report, prev_failure_report):  # noqa         # Remove t...

[View in documentation](notification_service.py_docs.md)

### `curr_map`

Occurrences: 3

Context: ...tems[-1]] = [int(x) for x in items[:-1]]          curr_map = {}         for f in entries_changed:           ...

[View in documentation](notification_service.py_docs.md)

### `current_artifacts`

Occurrences: 2

Context: ...=prev_workflow_run_id,             )              current_artifacts = sorted([d for d in os.listdir() if os.path.isdi...

[View in documentation](notification_service.py_docs.md)

### `current_artifacts_set`

Occurrences: 3

Context: ...with("_test_reports")])  # fmt: skip              current_artifacts_set = {}             for d in current_artifacts:     ...

[View in documentation](notification_service.py_docs.md)

### `default_result`

Occurrences: 3

Context: ...et_results = matrix_job_results     else:         default_result = {             "failed": {"unclassified": 0, "si...

[View in documentation](notification_service.py_docs.md)

### `device_report`

Occurrences: 13

Context: ..., value in category_failures.items():             device_report = self.get_device_report(value)              if s...

[View in documentation](notification_service.py_docs.md)

### `device_report_values`

Occurrences: 4

Context: ... if job_name == "run_models_gpu":                 device_report_values = [                     value["PyTorch"]["single"...

[View in documentation](notification_service.py_docs.md)

### `dict_failed`

Occurrences: 4

Context: ...f sum(per_model_sum(v).values()):                 dict_failed = dict(v["failed"])                  # Model job ...

[View in documentation](notification_service.py_docs.md)

### `dicts_to_sum`

Occurrences: 9

Context: ...ve error message.")      return stacktraces   def dicts_to_sum(objects: dict[str, dict] | list[dict]):     if is...

[View in documentation](notification_service.py_docs.md)

### `diff_file_url`

Occurrences: 4

Context: ...                 blocks.append(block)          if diff_file_url is not None:             block = {               ...

[View in documentation](notification_service.py_docs.md)

### `diff_map`

Occurrences: 4

Context: ...tems[-1]] = [int(x) for x in items[:-1]]          diff_map = {}         for k, v in curr_map.items():       ...

[View in documentation](notification_service.py_docs.md)

### `diff_report`

Occurrences: 4

Context: ... Save the complete difference                     diff_report = prepare_reports(                         title=...

[View in documentation](notification_service.py_docs.md)

### `diff_values`

Occurrences: 2

Context: ...     entries_changed = []         for model_name, diff_values in diff_map.items():             diff = [str(x) f...

[View in documentation](notification_service.py_docs.md)

### `elements`

Occurrences: 2

Context: ... text):         """         failures: A list with elements of the form {"line": full test name, "trace": err...

[View in documentation](notification_service.py_docs.md)

### `ensure_ascii`

Occurrences: 4

Context: ...                  json.dump(new_failed_tests, fp, ensure_ascii=False, indent=4)                  # upload result...

[View in documentation](notification_service.py_docs.md)

### `entries_changed`

Occurrences: 11

Context: ...s = prev_failure_report.split("\n")[3:-2]         entries_changed = set(model_failures).difference(prev_model_failu...

[View in documentation](notification_service.py_docs.md)

### `error_message`

Occurrences: 2

Context: ...stacktrace.index(" ")].split(":")[-2]             error_message = stacktrace[stacktrace.index(" ") :]            ...

[View in documentation](notification_service.py_docs.md)

### `error_out`

Occurrences: 3

Context: ...urn json.dumps(blocks)      @staticmethod     def error_out(title, ci_title="", runner_not_available=False, r...

[View in documentation](notification_service.py_docs.md)

### `event_payload`

Occurrences: 3

Context: ... with open(event_payload_path) as fp:             event_payload = json.load(fp)             # The event that trig...

[View in documentation](notification_service.py_docs.md)

### `event_payload_path`

Occurrences: 2

Context: ... contains the full event webhook payload.         event_payload_path = os.environ.get("GITHUB_EVENT_PATH")         # L...

[View in documentation](notification_service.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ..., "previous_reports")     os.makedirs(output_dir, exist_ok=True)      for idx, target_workflow_run_id in enu...

[View in documentation](notification_service.py_docs.md)

### `extra_blocks`

Occurrences: 3

Context: ...lures and uploaed to hub repositories             extra_blocks = self.get_new_model_failure_blocks(prev_ci_artif...

[View in documentation](notification_service.py_docs.md)

### `failure_text`

Occurrences: 22

Context: ..._against_{prev_workflow_run_id}"                  failure_text = extra_blocks[-1]["text"]["text"]               ...

[View in documentation](notification_service.py_docs.md)

### `failures`

Occurrences: 57

Context: ...                "text": f"[SUCCESS] There were no failures: all {self.n_tests} tests passed. The suite ran i...

[View in documentation](notification_service.py_docs.md)

### `failures_line`

Occurrences: 2

Context: ...       stacktraces = handle_stacktraces(artifact["failures_line"])                  # Add the captured actual out...

[View in documentation](notification_service.py_docs.md)

### `failures_report`

Occurrences: 2

Context: ...  header = "Single |  Multi | Category\n"         failures_report = prepare_reports(             title="The followi...

[View in documentation](notification_service.py_docs.md)

### `file_path`

Occurrences: 14

Context: ...             to_truncate=False,         )         file_path = os.path.join(os.getcwd(), f"ci_results_{job_nam...

[View in documentation](notification_service.py_docs.md)

### `folder_slices`

Occurrences: 6

Context: ...ix_as_str = arguments[0]         try:             folder_slices = ast.literal_eval(job_matrix_as_str)            ...

[View in documentation](notification_service.py_docs.md)

### `functools`

Occurrences: 2

Context: ...he License.  import ast import collections import functools import json import operator import os import re i...

[View in documentation](notification_service.py_docs.md)

### `get_ci_error_statistics`

Occurrences: 1

Context: ...om compare_test_runs import compare_job_sets from get_ci_error_statistics import get_jobs from get_previous_daily_ci import...

[View in documentation](notification_service.py_docs.md)

### `get_device_report`

Occurrences: 4

Context: ...          },         }      @staticmethod     def get_device_report(report, rjust=6):         if "single" in report a...

[View in documentation](notification_service.py_docs.md)

### `get_jobs`

Occurrences: 2

Context: ...pare_job_sets from get_ci_error_statistics import get_jobs from get_previous_daily_ci import get_last_daily_...

[View in documentation](notification_service.py_docs.md)

### `get_last_daily_ci_reports`

Occurrences: 3

Context: ...import get_jobs from get_previous_daily_ci import get_last_daily_ci_reports, get_last_daily_ci_run, get_last_daily_ci_workflo...

[View in documentation](notification_service.py_docs.md)

### `get_last_daily_ci_run`

Occurrences: 2

Context: ...evious_daily_ci import get_last_daily_ci_reports, get_last_daily_ci_run, get_last_daily_ci_workflow_run_id from huggingfa...

[View in documentation](notification_service.py_docs.md)

### `get_last_daily_ci_workflow_run_id`

Occurrences: 4

Context: ...get_last_daily_ci_reports, get_last_daily_ci_run, get_last_daily_ci_workflow_run_id from huggingface_hub import HfApi from slack_sdk ...

[View in documentation](notification_service.py_docs.md)

### `get_new_model_failure_blocks`

Occurrences: 3

Context: ...or now.                 new_failure_blocks = self.get_new_model_failure_blocks(                     prev_ci_artifacts=prev_ci_ar...

[View in documentation](notification_service.py_docs.md)

### `get_previous_daily_ci`

Occurrences: 1

Context: ...from get_ci_error_statistics import get_jobs from get_previous_daily_ci import get_last_daily_ci_reports, get_last_daily_...

[View in documentation](notification_service.py_docs.md)

### `get_reply_blocks`

Occurrences: 3

Context: ...ayload,             text=text,         )      def get_reply_blocks(self, job_name, job_result, failures, device, tex...

[View in documentation](notification_service.py_docs.md)

### `github_actions_job_links`

Occurrences: 1

Context: ...en=os.environ["ACCESS_REPO_INFO_TOKEN"]     )     github_actions_job_links = {job["name"]: job["html_url"] for job in github...

[View in documentation](notification_service.py_docs.md)

### `github_actions_jobs`

Occurrences: 4

Context: ...os.environ['GITHUB_RUN_ID']}"          for job in github_actions_jobs:             if "Extract warnings in CI artifacts...

[View in documentation](notification_service.py_docs.md)

### `handle_stacktraces`

Occurrences: 3

Context: ...ailed, errors, success, skipped, time_spent   def handle_stacktraces(test_results):     # These files should follow th...

[View in documentation](notification_service.py_docs.md)

### `handle_test_results`

Occurrences: 3

Context: ...fsdp",     "quantization",     "kernels", ]   def handle_test_results(test_results):     expressions = test_results.spl...

[View in documentation](notification_service.py_docs.md)

### `header`

Occurrences: 21

Context: ...minutes)}m{int(seconds)}s"      @property     def header(self) -> dict:         return {"type": "header", ...

[View in documentation](notification_service.py_docs.md)

### `html_url`

Occurrences: 5

Context: ...e actual job link                 job_link = job["html_url"]                 break          huggingface_hub_...

[View in documentation](notification_service.py_docs.md)

### `huggingface_hub`

Occurrences: 3

Context: ...ly_ci_run, get_last_daily_ci_workflow_run_id from huggingface_hub import HfApi from slack_sdk import WebClient   # ...

[View in documentation](notification_service.py_docs.md)

### `huggingface_hub_warnings`

Occurrences: 2

Context: ... = job["html_url"]                 break          huggingface_hub_warnings = [x for x in self.selected_warnings if "huggingf...

[View in documentation](notification_service.py_docs.md)

### `individual_reports`

Occurrences: 7

Context: ...failures[key]["multi"] += value["multi"]          individual_reports = []         for key, value in category_failures....

[View in documentation](notification_service.py_docs.md)

### `is_amd_daily_ci_workflow`

Occurrences: 2

Context: ...OW_REF").startswith(nvidia_daily_ci_workflow)     is_amd_daily_ci_workflow = os.environ.get("GITHUB_WORKFLOW_REF").startswit...

[View in documentation](notification_service.py_docs.md)

### `is_nvidia_daily_ci_workflow`

Occurrences: 2

Context: ...s/self-scheduled-amd-mi355-caller.yml",     )     is_nvidia_daily_ci_workflow = os.environ.get("GITHUB_WORKFLOW_REF").startswit...

[View in documentation](notification_service.py_docs.md)

### `is_scheduled_ci_run`

Occurrences: 4

Context: ...que to this run*\n\n(compared to{' Nvidia CI ' if is_scheduled_ci_run else ' '}run: <https://github.com/huggingface/tra...

[View in documentation](notification_service.py_docs.md)

### `issue_comment`

Occurrences: 2

Context: ...ppend(other_workflow_run_id)     # triggered via `issue_comment` for CI on pull requests (e.g. using the comment ...

[View in documentation](notification_service.py_docs.md)

### `job_link`

Occurrences: 16

Context: ...und)"         # Use the workflow run link         job_link = f"https://github.com/huggingface/transformers/a...

[View in documentation](notification_service.py_docs.md)

### `job_links`

Occurrences: 6

Context: ... target_results = {job_name: target_results}      job_links = {}     sorted_dict = sorted(target_results.item...

[View in documentation](notification_service.py_docs.md)

### `job_matrix`

Occurrences: 5

Context: ...e job `setup`.     if arguments[0] == "":         job_matrix = []     else:         job_matrix_as_str = argume...

[View in documentation](notification_service.py_docs.md)

### `job_matrix_as_str`

Occurrences: 2

Context: ... == "":         job_matrix = []     else:         job_matrix_as_str = arguments[0]         try:             folder_sl...

[View in documentation](notification_service.py_docs.md)

### `job_name`

Occurrences: 58

Context: ...  def category_failures(self) -> dict:         if job_name != "run_models_gpu":             category_failure...

[View in documentation](notification_service.py_docs.md)

### `job_result`

Occurrences: 24

Context: ...      )      def get_reply_blocks(self, job_name, job_result, failures, device, text):         """         fai...

[View in documentation](notification_service.py_docs.md)

### `job_to_test_map`

Occurrences: 12

Context: ...flow file) with the keys of # `additional_files`. job_to_test_map = {     "run_models_gpu": "Models",     "run_trai...

[View in documentation](notification_service.py_docs.md)

### `json`

Occurrences: 39

Context: ...rt ast import collections import functools import json import operator import os import re import sys im...

[View in documentation](notification_service.py_docs.md)

### `literal_eval`

Occurrences: 1

Context: ...s[0]         try:             folder_slices = ast.literal_eval(job_matrix_as_str)             if len(folder_slic...

[View in documentation](notification_service.py_docs.md)

### `machine_type`

Occurrences: 1

Context: ...le-gpu)`.         # This could be done by adding `machine_type` in a job's `strategy`.         # (If `job_result...

[View in documentation](notification_service.py_docs.md)

### `matrix_job_results`

Occurrences: 25

Context: ...res: as a line-break separated list of errors     matrix_job_results = {         matrix_name: {             "failed": ...

[View in documentation](notification_service.py_docs.md)

### `matrix_job_results_extra`

Occurrences: 4

Context: ...}_test_reports" in available_artifacts     }      matrix_job_results_extra = {         matrix_name: {             "captured_...

[View in documentation](notification_service.py_docs.md)

### `matrix_name`

Occurrences: 27

Context: ...list of errors     matrix_job_results = {         matrix_name: {             "failed": {m: {"unclassified": 0, ...

[View in documentation](notification_service.py_docs.md)

### `merge_commit`

Occurrences: 1

Context: ...the commit being a parent         #  of the PR's `merge_commit`.         prev_workflow_run_id = get_last_daily_c...

[View in documentation](notification_service.py_docs.md)

### `merged_by`

Occurrences: 5

Context: ...i_author = ci_details["author"]["login"]          merged_by = None         # Find the PR number (if any) and ...

[View in documentation](notification_service.py_docs.md)

### `model_category_dict`

Occurrences: 2

Context: ...tain per-model failures         def per_model_sum(model_category_dict):             return dicts_to_sum(model_category_...

[View in documentation](notification_service.py_docs.md)

### `model_failure`

Occurrences: 2

Context: ...s()]          category_failures = {}          for model_failure in model_failures:             for key, value in ...

[View in documentation](notification_service.py_docs.md)

### `model_failure_sections`

Occurrences: 4

Context: ...)          # To be sent to Slack channels         model_failure_sections = [{"type": "section", "text": {"type": "mrkdwn",...

[View in documentation](notification_service.py_docs.md)

### `model_failures`

Occurrences: 6

Context: ...dwn", "text": category_failures_report}}          model_failures = [v["failed"] for v in self.model_results.values...

[View in documentation](notification_service.py_docs.md)

### `model_failures_report`

Occurrences: 8

Context: ...reports, key=lambda s: s.split("| ")[-1])         model_failures_report = prepare_reports(             title=f"These foll...

[View in documentation](notification_service.py_docs.md)

### `model_header`

Occurrences: 7

Context: ...rt_values):                 # This is related to `model_header` below                 rjust_width = 9 if job_nam...

[View in documentation](notification_service.py_docs.md)

### `model_name`

Occurrences: 2

Context: ... = diff          entries_changed = []         for model_name, diff_values in diff_map.items():             dif...

[View in documentation](notification_service.py_docs.md)

### `model_reports`

Occurrences: 3

Context: ...specific_failures,                     }          model_reports = []         other_module_reports = []          f...

[View in documentation](notification_service.py_docs.md)

### `model_results`

Occurrences: 19

Context: ...       title: str,         ci_title: str,         model_results: dict,         additional_results: dict,         ...

[View in documentation](notification_service.py_docs.md)

### `models_bert`

Occurrences: 1

Context: ...ed to change from elements like `models/bert` to `models_bert` (the ones used as artifact names).              ...

[View in documentation](notification_service.py_docs.md)

### `models_vit`

Occurrences: 1

Context: ... keys in `model_results` may contain things like `models_vit` or `quantization_autoawq`             # Remove t...

[View in documentation](notification_service.py_docs.md)

### `module_failures_report`

Occurrences: 5

Context: ...reports, key=lambda s: s.split("| ")[-1])         module_failures_report = prepare_reports(             title=f"The follow...

[View in documentation](notification_service.py_docs.md)

### `module_header`

Occurrences: 3

Context: ..., reports=sorted_model_reports         )          module_header = "Single |  Multi | Category\n"         sorted_m...

[View in documentation](notification_service.py_docs.md)

### `multi_gpu`

Occurrences: 5

Context: ...init__(self, name: str, single_gpu: bool = False, multi_gpu: bool = False):             self.name = name     ...

[View in documentation](notification_service.py_docs.md)

### `n_additional_failures`

Occurrences: 5

Context: ...additional_unknown_gpu_failures = 0          self.n_additional_failures = (             self.n_additional_single_gpu_fail...

[View in documentation](notification_service.py_docs.md)

### `n_additional_jobs_errored_out`

Occurrences: 2

Context: ...or r in additional_results.values())         self.n_additional_jobs_errored_out = sum(r["error"] for r in additional_results.valu...

[View in documentation](notification_service.py_docs.md)

### `n_additional_multi_gpu_failures`

Occurrences: 3

Context: ...ll_additional_failures["single"]             self.n_additional_multi_gpu_failures = all_additional_failures["multi"]             se...

[View in documentation](notification_service.py_docs.md)

### `n_additional_single_gpu_failures`

Occurrences: 3

Context: ...in additional_results.values()])             self.n_additional_single_gpu_failures = all_additional_failures["single"]             s...

[View in documentation](notification_service.py_docs.md)

### `n_additional_success`

Occurrences: 2

Context: ... and success of the additional tests         self.n_additional_success = sum(r["success"] for r in additional_results.va...

[View in documentation](notification_service.py_docs.md)

### `n_additional_unknown_gpu_failures`

Occurrences: 3

Context: ...all_additional_failures["multi"]             self.n_additional_unknown_gpu_failures = all_additional_failures["unclassified"]        ...

[View in documentation](notification_service.py_docs.md)

### `n_failures`

Occurrences: 6

Context: ...ailures         )          # Results         self.n_failures = self.n_model_failures + self.n_additional_failu...

[View in documentation](notification_service.py_docs.md)

### `n_jobs_errored_out`

Occurrences: 3

Context: ...s = self.n_failures + self.n_success         self.n_jobs_errored_out = self.n_model_jobs_errored_out + self.n_addition...

[View in documentation](notification_service.py_docs.md)

### `n_model_failures`

Occurrences: 5

Context: ...d"] for r in model_results.values())         self.n_model_failures = (             self.n_model_single_gpu_failures ...

[View in documentation](notification_service.py_docs.md)

### `n_model_jobs_errored_out`

Occurrences: 2

Context: ...f.n_model_unknown_failures         )         self.n_model_jobs_errored_out = sum(r["error"] for r in model_results.values())...

[View in documentation](notification_service.py_docs.md)

### `n_model_multi_gpu_failures`

Occurrences: 2

Context: ...e"] for r in model_results.values())         self.n_model_multi_gpu_failures = sum(dicts_to_sum(r["failed"])["multi"] for r in...

[View in documentation](notification_service.py_docs.md)

### `n_model_single_gpu_failures`

Occurrences: 2

Context: ...s"] for r in model_results.values())         self.n_model_single_gpu_failures = sum(dicts_to_sum(r["failed"])["single"] for r i...

[View in documentation](notification_service.py_docs.md)

### `n_model_success`

Occurrences: 2

Context: ...es and success of the modeling tests         self.n_model_success = sum(r["success"] for r in model_results.values(...

[View in documentation](notification_service.py_docs.md)

### `n_model_unknown_failures`

Occurrences: 2

Context: ...nction between single and multi GPU.         self.n_model_unknown_failures = sum(dicts_to_sum(r["failed"])["unclassified"] f...

[View in documentation](notification_service.py_docs.md)

### `n_success`

Occurrences: 2

Context: ...ailures + self.n_additional_failures         self.n_success = self.n_model_success + self.n_additional_succes...

[View in documentation](notification_service.py_docs.md)

### `n_tests`

Occurrences: 4

Context: ..._success + self.n_additional_success         self.n_tests = self.n_failures + self.n_success         self.n...

[View in documentation](notification_service.py_docs.md)

### `name_parts`

Occurrences: 3

Context: ...ories:         artifact_name = directory          name_parts = artifact_name.split("_postfix_")         if len...

[View in documentation](notification_service.py_docs.md)

### `nb_new_failed_tests`

Occurrences: 4

Context: ...            new_failed_tests = {}                 nb_new_failed_tests = 0                 for line in failure_text.spli...

[View in documentation](notification_service.py_docs.md)

### `new_failed_tests`

Occurrences: 5

Context: ...processing to save to json format                 new_failed_tests = {}                 nb_new_failed_tests = 0     ...

[View in documentation](notification_service.py_docs.md)

### `new_failure_blocks`

Occurrences: 4

Context: ...            blocks.append(self.warnings)          new_failure_blocks = []         for idx, (prev_workflow_run_id, prev...

[View in documentation](notification_service.py_docs.md)

### `new_failures`

Occurrences: 1

Context: ...     if extra_blocks:                 filename = "new_failures"                 if idx > 0:                     ...

[View in documentation](notification_service.py_docs.md)

### `new_failures_url`

Occurrences: 3

Context: ..._TOKEN", None),                 )                 new_failures_url = f"https://huggingface.co/datasets/{report_repo_...

[View in documentation](notification_service.py_docs.md)

### `new_report`

Occurrences: 3

Context: ...eader + "\n".join(reports[: idx + 1])             new_report = f"{title}:\n```\n{_report}\n```\n"             ...

[View in documentation](notification_service.py_docs.md)

### `new_text`

Occurrences: 10

Context: ...or idx, error in enumerate(failures):             new_text = failure_text + f"*{error['line']}*\n_{error['tr...

[View in documentation](notification_service.py_docs.md)

### `no_failures`

Occurrences: 2

Context: ...", "text": self.ci_title}}      @property     def no_failures(self) -> dict:         return {             "type...

[View in documentation](notification_service.py_docs.md)

### `non_model_failures`

Occurrences: 2

Context: ...failed"].values())          failures = {}         non_model_failures = {             k: per_model_sum(v) for k, v in s...

[View in documentation](notification_service.py_docs.md)

### `notification_service`

Occurrences: 1

Context: ...      exit(0)      # sys.argv[0] is always `utils/notification_service.py`.     arguments = sys.argv[1:]     # In our us...

[View in documentation](notification_service.py_docs.md)

### `nvidia_daily_ci_workflow`

Occurrences: 2

Context: ...join(os.getcwd(), f"ci_results_{job_name}"))      nvidia_daily_ci_workflow = (         "huggingface/transformers/.github/wor...

[View in documentation](notification_service.py_docs.md)

### `offline_runners`

Occurrences: 4

Context: ...           blocks.append(ci_title_block)          offline_runners = []         if runner_not_available:            ...

[View in documentation](notification_service.py_docs.md)

### `operator`

Occurrences: 2

Context: ...t collections import functools import json import operator import os import re import sys import time from t...

[View in documentation](notification_service.py_docs.md)

### `other_ci_artifacts`

Occurrences: 8

Context: ...e = None,         prev_ci_artifacts=None,         other_ci_artifacts=None,     ):         self.title = title         s...

[View in documentation](notification_service.py_docs.md)

### `other_failures`

Occurrences: 2

Context: ... = dict_failed.pop("PyTorch")                     other_failures = dicts_to_sum(dict_failed.values())             ...

[View in documentation](notification_service.py_docs.md)

### `other_module_reports`

Occurrences: 3

Context: ...            }          model_reports = []         other_module_reports = []          for key, value in non_model_failure...

[View in documentation](notification_service.py_docs.md)

### `other_workflow_id`

Occurrences: 2

Context: ...r.yml` (not of a workflow run of it).             other_workflow_id = "90575235"             # We need to get the Nvi...

[View in documentation](notification_service.py_docs.md)

### `other_workflow_run_id`

Occurrences: 4

Context: ...n (i.e. run with the same commit SHA)             other_workflow_run_id = get_last_daily_ci_workflow_run_id(             ...

[View in documentation](notification_service.py_docs.md)

### `other_workflow_run_ids`

Occurrences: 4

Context: ...None),     )      prev_workflow_run_id = None     other_workflow_run_ids = []      if is_scheduled_ci_run:         prev_wo...

[View in documentation](notification_service.py_docs.md)

### `output_dir`

Occurrences: 9

Context: ...s = (None, None)     other_ci_artifacts = []      output_dir = os.path.join(os.getcwd(), "previous_reports")  ...

[View in documentation](notification_service.py_docs.md)

### `path_in_repo`

Occurrences: 6

Context: ...   path_or_fileobj=file_path,                     path_in_repo=f"{report_repo_folder}/ci_results_{job_name}/{fil...

[View in documentation](notification_service.py_docs.md)

### `path_or_fileobj`

Occurrences: 6

Context: ...         _ = api.upload_file(                     path_or_fileobj=file_path,                     path_in_repo=f"{re...

[View in documentation](notification_service.py_docs.md)

### `payload`

Occurrences: 11

Context: ... "text": failures_report}}      @property     def payload(self) -> str:         blocks = [self.header]     ...

[View in documentation](notification_service.py_docs.md)

### `per_model_sum`

Occurrences: 4

Context: ...:         # Obtain per-model failures         def per_model_sum(model_category_dict):             return dicts_to...

[View in documentation](notification_service.py_docs.md)

### `plain_text`

Occurrences: 17

Context: ...      return {"type": "header", "text": {"type": "plain_text", "text": self.title}}      @property     def ci_...

[View in documentation](notification_service.py_docs.md)

### `pop_default`

Occurrences: 3

Context: ...     report = new_report      return report   def pop_default(l: list[Any], i: int, default: Any) -> Any:     t...

[View in documentation](notification_service.py_docs.md)

### `post`

Occurrences: 4

Context: ...t,             blocks=payload,         )      def post(self):         payload = self.payload         pri...

[View in documentation](notification_service.py_docs.md)

### `post_reply`

Occurrences: 2

Context: ...: failure_text}})          return blocks      def post_reply(self):         if self.thread_ts is None:        ...

[View in documentation](notification_service.py_docs.md)

### `pr_number`

Occurrences: 3

Context: ...i_title)         if len(numbers) > 0:             pr_number = numbers[0]             ci_detail_url = f"https:...

[View in documentation](notification_service.py_docs.md)

### `pr_number_re`

Occurrences: 2

Context: ...r example, `Add AwesomeFormer model (#99999)`     pr_number_re = re.compile(r"\(#(\d+)\)$")      # Add Commit/PR...

[View in documentation](notification_service.py_docs.md)

### `prepare_reports`

Occurrences: 10

Context: ... | Category\n"         category_failures_report = prepare_reports(             title="The following categories had ...

[View in documentation](notification_service.py_docs.md)

### `prev_artifacts`

Occurrences: 2

Context: ...(d) and d.endswith("_test_reports")])             prev_artifacts = sorted([d for d in os.listdir(output_dir) if os...

[View in documentation](notification_service.py_docs.md)

### `prev_artifacts_set`

Occurrences: 3

Context: ...os.path.join(d, "summary_short.txt")              prev_artifacts_set = {}             for d in prev_artifacts:        ...

[View in documentation](notification_service.py_docs.md)

### `prev_ci_artifacts`

Occurrences: 22

Context: ...   selected_warnings: list | None = None,         prev_ci_artifacts=None,         other_ci_artifacts=None,     ):    ...

[View in documentation](notification_service.py_docs.md)

### `prev_error_lines`

Occurrences: 3

Context: ...ob_result["failures"][device]                     prev_error_lines = {}                     if job in prev_model_res...

[View in documentation](notification_service.py_docs.md)

### `prev_failure_report`

Occurrences: 2

Context: ...ff_for_failure_reports(self, curr_failure_report, prev_failure_report):  # noqa         # Remove the leading and traini...

[View in documentation](notification_service.py_docs.md)

### `prev_map`

Occurrences: 4

Context: ...ailures).difference(prev_model_failures)          prev_map = {}         for f in prev_model_failures:       ...

[View in documentation](notification_service.py_docs.md)

### `prev_model_failures`

Occurrences: 5

Context: ...s = curr_failure_report.split("\n")[3:-2]         prev_model_failures = prev_failure_report.split("\n")[3:-2]         e...

[View in documentation](notification_service.py_docs.md)

### `prev_model_results`

Occurrences: 8

Context: ...          job = job_to_test_map[job_name]         prev_model_results = {}         if (             f"ci_results_{job_n...

[View in documentation](notification_service.py_docs.md)

### `prev_workflow_id`

Occurrences: 2

Context: ...aller.yml` (not of a workflow run of it).         prev_workflow_id = "90575235"         # TODO (ydshieh): It's bette...

[View in documentation](notification_service.py_docs.md)

### `prev_workflow_run_id`

Occurrences: 16

Context: ...        new_failure_blocks = []         for idx, (prev_workflow_run_id, prev_ci_artifacts) in enumerate(             [se...

[View in documentation](notification_service.py_docs.md)

### `previous_reports`

Occurrences: 1

Context: ...= []      output_dir = os.path.join(os.getcwd(), "previous_reports")     os.makedirs(output_dir, exist_ok=True)     ...

[View in documentation](notification_service.py_docs.md)

### `pytorch_specific_failures`

Occurrences: 2

Context: ...job_name == "run_models_gpu":                     pytorch_specific_failures = dict_failed.pop("PyTorch")                     ...

[View in documentation](notification_service.py_docs.md)

### `quantization_autoawq`

Occurrences: 1

Context: ...results` may contain things like `models_vit` or `quantization_autoawq`             # Remove the prefix to make the repo...

[View in documentation](notification_service.py_docs.md)

### `repo_id`

Occurrences: 6

Context: ...s_{job_name}/{filename}.txt",                     repo_id=report_repo_id,                     repo_type="da...

[View in documentation](notification_service.py_docs.md)

### `repo_type`

Occurrences: 6

Context: ...      repo_id=report_repo_id,                     repo_type="dataset",                     token=os.environ.g...

[View in documentation](notification_service.py_docs.md)

### `report_name_prefix`

Occurrences: 4

Context: ...   ]      job_name = os.getenv("CI_TEST_JOB")     report_name_prefix = job_name      # This dict will contain all the ...

[View in documentation](notification_service.py_docs.md)

### `report_repo_folder`

Occurrences: 12

Context: ...bj=file_path,                     path_in_repo=f"{report_repo_folder}/ci_results_{job_name}/{filename}.txt",          ...

[View in documentation](notification_service.py_docs.md)

### `report_repo_id`

Occurrences: 9

Context: ...ame}/{filename}.txt",                     repo_id=report_repo_id,                     repo_type="dataset",        ...

[View in documentation](notification_service.py_docs.md)

### `report_repo_subfolder`

Occurrences: 6

Context: ...rts to a subfolder under `report_repo_folder`     report_repo_subfolder = ""     if os.getenv("GITHUB_EVENT_NAME") != "sc...

[View in documentation](notification_service.py_docs.md)

### `repository_full_name`

Occurrences: 5

Context: ...org = "huggingface"     repo = "transformers"     repository_full_name = f"{org}/{repo}"      # This env. variable is se...

[View in documentation](notification_service.py_docs.md)

### `requests`

Occurrences: 4

Context: ...rt sys import time from typing import Any  import requests from compare_test_runs import compare_job_sets fr...

[View in documentation](notification_service.py_docs.md)

### `retrieve_artifact`

Occurrences: 3

Context: ...       )                      time.sleep(1)   def retrieve_artifact(artifact_path: str, gpu: str | None):     if gpu ...

[View in documentation](notification_service.py_docs.md)

### `retrieve_available_artifacts`

Occurrences: 2

Context: ...ath, file)}.") from e      return _artifact   def retrieve_available_artifacts():     class Artifact:         def __init__(self,...

[View in documentation](notification_service.py_docs.md)

### `rjust_width`

Occurrences: 2

Context: ...s related to `model_header` below                 rjust_width = 9 if job_name == "run_models_gpu" else 6       ...

[View in documentation](notification_service.py_docs.md)

### `run_examples_gpu`

Occurrences: 1

Context: ...n_pipelines_torch_gpu": "PyTorch pipelines",     "run_examples_gpu": "Examples directory",     "run_torch_cuda_exten...

[View in documentation](notification_service.py_docs.md)

### `run_examples_gpu_test_reports`

Occurrences: 1

Context: ...gpu_test_reports",         "Examples directory": "run_examples_gpu_test_reports",         "DeepSpeed": "run_torch_cuda_extensions...

[View in documentation](notification_service.py_docs.md)

### `run_extract_warnings`

Occurrences: 1

Context: ...ng for the model testing job. Currently, the job `run_extract_warnings` is only run     # when `inputs.job` (in the work...

[View in documentation](notification_service.py_docs.md)

### `run_kernels_gpu`

Occurrences: 1

Context: ...run_quantization_torch_gpu": "Quantization",     "run_kernels_gpu": "Kernels", }  # The values are used as the file...

[View in documentation](notification_service.py_docs.md)

### `run_kernels_gpu_test_reports`

Occurrences: 1

Context: ...extensions_gpu_test_reports",         "Kernels": "run_kernels_gpu_test_reports",     }      if ci_event in ["push", "Nightly CI"...

[View in documentation](notification_service.py_docs.md)

### `run_models_gpu`

Occurrences: 8

Context: ...of # `additional_files`. job_to_test_map = {     "run_models_gpu": "Models",     "run_trainer_and_fsdp_gpu": "Trai...

[View in documentation](notification_service.py_docs.md)

### `run_pipelines_torch_gpu`

Occurrences: 1

Context: ...run_trainer_and_fsdp_gpu": "Trainer & FSDP",     "run_pipelines_torch_gpu": "PyTorch pipelines",     "run_examples_gpu": "E...

[View in documentation](notification_service.py_docs.md)

### `run_pipelines_torch_gpu_test_reports`

Occurrences: 1

Context: ...dditional_files = {         "PyTorch pipelines": "run_pipelines_torch_gpu_test_reports",         "Examples directory": "run_examples_gpu...

[View in documentation](notification_service.py_docs.md)

### `run_quantization_torch_gpu`

Occurrences: 2

Context: ...run_torch_cuda_extensions_gpu": "DeepSpeed",     "run_quantization_torch_gpu": "Quantization",     "run_kernels_gpu": "Kernels...

[View in documentation](notification_service.py_docs.md)

### `run_test_using_subprocess`

Occurrences: 4

Context: ...       # Avoid the extra `FAILED` entry given by `run_test_using_subprocess` causing issue when calling                      ...

[View in documentation](notification_service.py_docs.md)

### `run_torch_cuda_extensions_gpu`

Occurrences: 1

Context: ...   "run_examples_gpu": "Examples directory",     "run_torch_cuda_extensions_gpu": "DeepSpeed",     "run_quantization_torch_gpu": ...

[View in documentation](notification_service.py_docs.md)

### `run_torch_cuda_extensions_gpu_test_reports`

Occurrences: 1

Context: ...examples_gpu_test_reports",         "DeepSpeed": "run_torch_cuda_extensions_gpu_test_reports",         "Kernels": "run_kernels_gpu_test_report...

[View in documentation](notification_service.py_docs.md)

### `run_trainer_and_fsdp_gpu`

Occurrences: 1

Context: ...test_map = {     "run_models_gpu": "Models",     "run_trainer_and_fsdp_gpu": "Trainer & FSDP",     "run_pipelines_torch_gpu"...

[View in documentation](notification_service.py_docs.md)

### `runner_env_status`

Occurrences: 3

Context: ...er_status = os.environ.get("RUNNER_STATUS")     # runner_env_status = os.environ.get("RUNNER_ENV_STATUS")     setup_s...

[View in documentation](notification_service.py_docs.md)

### `runner_failed`

Occurrences: 6

Context: ...t(title, ci_title="", runner_not_available=False, runner_failed=False, setup_failed=False):         blocks = []  ...

[View in documentation](notification_service.py_docs.md)

### `runner_not_available`

Occurrences: 6

Context: ...taticmethod     def error_out(title, ci_title="", runner_not_available=False, runner_failed=False, setup_failed=False): ...

[View in documentation](notification_service.py_docs.md)

### `runner_status`

Occurrences: 3

Context: ...EL_ID = os.environ["SLACK_REPORT_CHANNEL"]      # runner_status = os.environ.get("RUNNER_STATUS")     # runner_en...

[View in documentation](notification_service.py_docs.md)

### `selected_warnings`

Occurrences: 13

Context: ...: dict,         additional_results: dict,         selected_warnings: list | None = None,         prev_ci_artifacts=No...

[View in documentation](notification_service.py_docs.md)

### `send_results`

Occurrences: 1

Context: ... variable is set in workflow file (under the job `send_results`).     ci_event = os.environ["CI_EVENT"]      # T...

[View in documentation](notification_service.py_docs.md)

### `setup_failed`

Occurrences: 5

Context: ... runner_not_available=False, runner_failed=False, setup_failed=False):         blocks = []         title_block =...

[View in documentation](notification_service.py_docs.md)

### `setup_status`

Occurrences: 2

Context: ..._status = os.environ.get("RUNNER_ENV_STATUS")     setup_status = os.environ.get("SETUP_STATUS")      # runner_no...

[View in documentation](notification_service.py_docs.md)

### `single_gpu`

Occurrences: 5

Context: ...s Artifact:         def __init__(self, name: str, single_gpu: bool = False, multi_gpu: bool = False):         ...

[View in documentation](notification_service.py_docs.md)

### `slack_sdk`

Occurrences: 1

Context: ...low_run_id from huggingface_hub import HfApi from slack_sdk import WebClient   # A map associating the job na...

[View in documentation](notification_service.py_docs.md)

### `sorted_dict`

Occurrences: 6

Context: ...rget_results = {job_name: target_results}         sorted_dict = sorted(target_results.items(), key=lambda t: t[...

[View in documentation](notification_service.py_docs.md)

### `sorted_model_reports`

Occurrences: 3

Context: ...o_result_name[job_to_test_map[job_name]]          sorted_model_reports = sorted(model_reports, key=lambda s: s.split("| ...

[View in documentation](notification_service.py_docs.md)

### `sorted_module_reports`

Occurrences: 3

Context: ...e_header = "Single |  Multi | Category\n"         sorted_module_reports = sorted(other_module_reports, key=lambda s: s.sp...

[View in documentation](notification_service.py_docs.md)

### `specific_failures`

Occurrences: 2

Context: ...e = job_to_test_map[job_name]                     specific_failures = dict_failed.pop(test_name)                     ...

[View in documentation](notification_service.py_docs.md)

### `step_link`

Occurrences: 3

Context: ... step_number is not None:                         step_link = f"{job['html_url']}#step:{step_number}:1"      ...

[View in documentation](notification_service.py_docs.md)

### `step_number`

Occurrences: 4

Context: ... "captured_info" in artifact:                     step_number = None                     for step in job.get("s...

[View in documentation](notification_service.py_docs.md)

### `summary_short`

Occurrences: 5

Context: ...eve_artifact(path, artifact_gpu)              if "summary_short" not in artifact:                 # The process m...

[View in documentation](notification_service.py_docs.md)

### `target_results`

Occurrences: 12

Context: ...      if len(self.model_results) > 0:             target_results = self.model_results         else:             ta...

[View in documentation](notification_service.py_docs.md)

### `target_workflow_run_id`

Occurrences: 6

Context: ...makedirs(output_dir, exist_ok=True)      for idx, target_workflow_run_id in enumerate([prev_workflow_run_id] + other_workf...

[View in documentation](notification_service.py_docs.md)

### `test_categories`

Occurrences: 2

Context: ...e_artifacts = retrieve_available_artifacts()      test_categories = [         "PyTorch",         "Tokenizers",     ...

[View in documentation](notification_service.py_docs.md)

### `test_modeling`

Occurrences: 1

Context: ...pu] += 1                          elif re.search("test_modeling", line):                             matrix_job_r...

[View in documentation](notification_service.py_docs.md)

### `test_name`

Occurrences: 20

Context: ...     }                  else:                     test_name = job_to_test_map[job_name]                     s...

[View in documentation](notification_service.py_docs.md)

### `test_name_and_result_pairs`

Occurrences: 4

Context: ...yload["workflow_run"]["event"] == "schedule"      test_name_and_result_pairs = []     if len(matrix_job_results) > 0:         ...

[View in documentation](notification_service.py_docs.md)

### `test_pipelines`

Occurrences: 1

Context: ...pu] += 1                          elif re.search("test_pipelines", line):                             matrix_job_r...

[View in documentation](notification_service.py_docs.md)

### `test_results`

Occurrences: 4

Context: ...tion",     "kernels", ]   def handle_test_results(test_results):     expressions = test_results.split(" ")      ...

[View in documentation](notification_service.py_docs.md)

### `test_results_diff`

Occurrences: 4

Context: ...t)              with open(f"ci_results_{job_name}/test_results_diff.json", "w") as fp:                 fp.write(repor...

[View in documentation](notification_service.py_docs.md)

### `test_to_result_name`

Occurrences: 10

Context: ...s where to save the corresponding CI job results. test_to_result_name = {     "Models": "model",     "Trainer & FSDP": ...

[View in documentation](notification_service.py_docs.md)

### `test_tokenization`

Occurrences: 1

Context: ...pu] += 1                          elif re.search("test_tokenization", line):                             matrix_job_r...

[View in documentation](notification_service.py_docs.md)

### `test_trainer`

Occurrences: 1

Context: ...pu] += 1                          elif re.search("test_trainer", line):                             matrix_job_r...

[View in documentation](notification_service.py_docs.md)

### `testing_utils`

Occurrences: 2

Context: ... `run_test_using_subprocess` in `src/transformers/testing_utils.py`                         if " - Failed: (subpr...

[View in documentation](notification_service.py_docs.md)

### `thread_ts`

Occurrences: 7

Context: ...tional_results = additional_results          self.thread_ts = None          if selected_warnings is None:    ...

[View in documentation](notification_service.py_docs.md)

### `time`

Occurrences: 7

Context: ...rt operator import os import re import sys import time from typing import Any  import requests from comp...

[View in documentation](notification_service.py_docs.md)

### `time_spent`

Occurrences: 20

Context: ...'`.     # Let always select the one with `s`.     time_spent = expressions[-1]     if "=" in time_spent:      ...

[View in documentation](notification_service.py_docs.md)

### `title_block`

Occurrences: 2

Context: ... setup_failed=False):         blocks = []         title_block = {"type": "header", "text": {"type": "plain_text...

[View in documentation](notification_service.py_docs.md)

### `to_truncate`

Occurrences: 8

Context: ...        reports=sorted_model_reports,             to_truncate=False,         )         file_path = os.path.join...

[View in documentation](notification_service.py_docs.md)

### `torch_pipeline`

Occurrences: 1

Context: ...P": "trainer_and_fsdp",     "PyTorch pipelines": "torch_pipeline",     "Examples directory": "example",     "DeepS...

[View in documentation](notification_service.py_docs.md)

### `total_secs`

Occurrences: 4

Context: ...       time_spent.extend(r["time_spent"])         total_secs = sum(time_spent)          hours, minutes, second...

[View in documentation](notification_service.py_docs.md)

### `total_stacktraces`

Occurrences: 2

Context: ... <path>:<line>: Error ...     # <empty line>      total_stacktraces = test_results.split("\n")[1:-1]     stacktraces ...

[View in documentation](notification_service.py_docs.md)

### `trainer_and_fsdp`

Occurrences: 1

Context: ...= {     "Models": "model",     "Trainer & FSDP": "trainer_and_fsdp",     "PyTorch pipelines": "torch_pipeline",     ...

[View in documentation](notification_service.py_docs.md)

### `typing`

Occurrences: 1

Context: ...r import os import re import sys import time from typing import Any  import requests from compare_test_run...

[View in documentation](notification_service.py_docs.md)

### `unclassified_model_failures`

Occurrences: 2

Context: ...}_test_reports" in available_artifacts     }      unclassified_model_failures = []      for matrix_name in matrix_job_results: ...

[View in documentation](notification_service.py_docs.md)

### `upload_file`

Occurrences: 6

Context: ...ob_name}/{filename}.txt")                 _ = api.upload_file(                     path_or_fileobj=file_path,  ...

[View in documentation](notification_service.py_docs.md)

### `warnings`

Occurrences: 6

Context: ...,             },         }      @property     def warnings(self) -> dict:         # If something goes wrong,...

[View in documentation](notification_service.py_docs.md)

### `warnings_in_ci`

Occurrences: 2

Context: ...     if job_name == "run_models_gpu":         if "warnings_in_ci" in available_artifacts:             directory = ...

[View in documentation](notification_service.py_docs.md)

### `with_header`

Occurrences: 3

Context: ...             prev_ci_artifacts=prev_ci_artifacts, with_header=False                 )              # To save th...

[View in documentation](notification_service.py_docs.md)

### `workflow_id`

Occurrences: 6

Context: ...run_created_time = workflow_run["created_at"]     workflow_id = workflow_run["workflow_id"]      report_repo_fo...

[View in documentation](notification_service.py_docs.md)

### `workflow_run`

Occurrences: 9

Context: ...found (`ci_title`), it means a `push` event or a `workflow_run` even (triggered by "                 "another `p...

[View in documentation](notification_service.py_docs.md)

### `workflow_run_created_time`

Occurrences: 2

Context: ...kflow_run_id=os.getenv("GITHUB_RUN_ID")     )     workflow_run_created_time = workflow_run["created_at"]     workflow_id = wo...

[View in documentation](notification_service.py_docs.md)

### `workflow_run_id`

Occurrences: 4

Context: ...t.")      github_actions_jobs = get_jobs(         workflow_run_id=os.environ["GITHUB_RUN_ID"], token=os.environ["AC...

[View in documentation](notification_service.py_docs.md)

