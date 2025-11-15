# Keywords: create_circleci_config.py

**File**: `.circleci/create_circleci_config.py`
**Keywords extracted**: 99

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--fetcher_fol...

[View in documentation](create_circleci_config.py_docs.md)

### `ArthurZucker`

Occurrences: 1

Context: ...gface/transformers-examples-torch"}],     # TODO @ArthurZucker remove this once docker is easier to build     in...

[View in documentation](create_circleci_config.py_docs.md)

### `AssertionError`

Occurrences: 1

Context: ... "HTTPError",  # Also catches HfHubHTTPError     "AssertionError: Tensor-likes are not close!",  # `torch.testing....

[View in documentation](create_circleci_config.py_docs.md)

### `ConnectionError`

Occurrences: 1

Context: ...eout",  # Machine/connection transient error     "ConnectionError",  # Connection transient error     "FileNotFound...

[View in documentation](create_circleci_config.py_docs.md)

### `EmptyJob`

Occurrences: 3

Context: ...class ",     "TypeError: not a string", ]   class EmptyJob:     job_name = "empty"      def to_dict(self):  ...

[View in documentation](create_circleci_config.py_docs.md)

### `FileNotFoundError`

Occurrences: 1

Context: ...nectionError",  # Connection transient error     "FileNotFoundError",  # Raised by `datasets` on Hub failures     "PI...

[View in documentation](create_circleci_config.py_docs.md)

### `GitHub`

Occurrences: 1

Context: ...        # Only used to accept the parameters from GitHub Actions trigger             "GHA_Actor": {"type":...

[View in documentation](create_circleci_config.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](create_circleci_config.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...ype",     "Converting from Tiktoken failed",     "KeyError: <class ",     "TypeError: not a string", ]   cla...

[View in documentation](create_circleci_config.py_docs.md)

### `NoneType`

Occurrences: 2

Context: ...r: expected str, bytes or os.PathLike object, not NoneType",     "TypeError: stat: path should be string, by...

[View in documentation](create_circleci_config.py_docs.md)

### `PathLike`

Occurrences: 2

Context: ...essage.     "TypeError: expected str, bytes or os.PathLike object, not NoneType",     "TypeError: stat: path...

[View in documentation](create_circleci_config.py_docs.md)

### `Tiktoken`

Occurrences: 1

Context: ...e or integer, not NoneType",     "Converting from Tiktoken failed",     "KeyError: <class ",     "TypeError:...

[View in documentation](create_circleci_config.py_docs.md)

### `TypeError`

Occurrences: 3

Context: ...nd handle     # them under a single message.     "TypeError: expected str, bytes or os.PathLike object, not N...

[View in documentation](create_circleci_config.py_docs.md)

### `UnidentifiedImageError`

Occurrences: 1

Context: ...  # Raised by `datasets` on Hub failures     "PIL.UnidentifiedImageError",  # Raised by `PIL.Image.open` on connection iss...

[View in documentation](create_circleci_config.py_docs.md)

### `__post_init__`

Occurrences: 1

Context: ...   command_timeout: Optional[int] = None      def __post_init__(self):         # Deal with defaults for mutable a...

[View in documentation](create_circleci_config.py_docs.md)

### `add_argument`

Occurrences: 1

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--fetcher_folder", type=str, default=No...

[View in documentation](create_circleci_config.py_docs.md)

### `additional_env`

Occurrences: 9

Context: ...  @dataclass class CircleCIJob:     name: str     additional_env: dict[str, Any] = None     docker_image: list[dic...

[View in documentation](create_circleci_config.py_docs.md)

### `all_options`

Occurrences: 2

Context: ...["resource_class"] = self.resource_class          all_options = {**COMMON_PYTEST_OPTIONS, **self.pytest_options...

[View in documentation](create_circleci_config.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ions and # limitations under the License.  import argparse import copy import os from dataclasses import dat...

[View in documentation](create_circleci_config.py_docs.md)

### `assert_close`

Occurrences: 1

Context: ...: Tensor-likes are not close!",  # `torch.testing.assert_close`, we might have unlucky random values     # TODO:...

[View in documentation](create_circleci_config.py_docs.md)

### `attach_workspace`

Occurrences: 1

Context: ...  steps = [             "checkout",             {"attach_workspace": {"at": "test_preparation"}},             {"run"...

[View in documentation](create_circleci_config.py_docs.md)

### `class`

Occurrences: 3

Context: ...Converting from Tiktoken failed",     "KeyError: <class ",     "TypeError: not a string", ]   class Empty...

[View in documentation](create_circleci_config.py_docs.md)

### `collection_job`

Occurrences: 6

Context: ... [{"run": 'ls -la'}]         if self.job_name == "collection_job":             steps.extend(                 [    ...

[View in documentation](create_circleci_config.py_docs.md)

### `command_timeout`

Occurrences: 4

Context: ...  # This should be only used for doctest job!     command_timeout: Optional[int] = None      def __post_init__(self...

[View in documentation](create_circleci_config.py_docs.md)

### `copy`

Occurrences: 6

Context: ...n compliance with the License. # You may obtain a copy of the License at # #     http://www.apache.org/l...

[View in documentation](create_circleci_config.py_docs.md)

### `create_circleci_config`

Occurrences: 2

Context: ...ers_job] + [exotic_models_job]  # fmt: skip   def create_circleci_config(folder=None):     if folder is None:         fold...

[View in documentation](create_circleci_config.py_docs.md)

### `custom_tokenizers`

Occurrences: 1

Context: ...m=4, )  custom_tokenizers_job = CircleCIJob(     "custom_tokenizers",     additional_env={"RUN_CUSTOM_TOKENIZERS": Tr...

[View in documentation](create_circleci_config.py_docs.md)

### `custom_tokenizers_job`

Occurrences: 2

Context: ... marker="is_pipeline_test",     parallelism=4, )  custom_tokenizers_job = CircleCIJob(     "custom_tokenizers",     addit...

[View in documentation](create_circleci_config.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ...rse import copy import os from dataclasses import dataclass from typing import Any, Optional  import yaml   C...

[View in documentation](create_circleci_config.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...ense.  import argparse import copy import os from dataclasses import dataclass from typing import Any, Optional...

[View in documentation](create_circleci_config.py_docs.md)

### `default_flow_style`

Occurrences: 1

Context: ...       f.write(yaml.dump(config, sort_keys=False, default_flow_style=False).replace("' << pipeline", " << pipeline").r...

[View in documentation](create_circleci_config.py_docs.md)

### `doc_test_job`

Occurrences: 2

Context: ...py_command}""" > pr_documentation_tests_temp.txt' doc_test_job = CircleCIJob(     "pr_documentation_tests",     ...

[View in documentation](create_circleci_config.py_docs.md)

### `docker_image`

Occurrences: 19

Context: ...str     additional_env: dict[str, Any] = None     docker_image: list[dict[str, str]] = None     install_steps: l...

[View in documentation](create_circleci_config.py_docs.md)

### `examples_torch`

Occurrences: 1

Context: ...ers"}], )  examples_torch_job = CircleCIJob(     "examples_torch",     additional_env={"OMP_NUM_THREADS": 8},     ...

[View in documentation](create_circleci_config.py_docs.md)

### `examples_torch_job`

Occurrences: 2

Context: ...huggingface/transformers-custom-tokenizers"}], )  examples_torch_job = CircleCIJob(     "examples_torch",     addition...

[View in documentation](create_circleci_config.py_docs.md)

### `exotic_models`

Occurrences: 1

Context: ...medium", )  exotic_models_job = CircleCIJob(     "exotic_models",     docker_image=[{"image":"huggingface/transfo...

[View in documentation](create_circleci_config.py_docs.md)

### `exotic_models_job`

Occurrences: 2

Context: ...st_num_workers=2,     resource_class="medium", )  exotic_models_job = CircleCIJob(     "exotic_models",     docker_im...

[View in documentation](create_circleci_config.py_docs.md)

### `expanded_tests`

Occurrences: 3

Context: ...   with open(test_file) as f:                     expanded_tests = f.read().strip().split("\n")                 se...

[View in documentation](create_circleci_config.py_docs.md)

### `fetch_hub_objects_for_ci`

Occurrences: 1

Context: .../test_data/* . 2>/dev/null || true; python3 utils/fetch_hub_objects_for_ci.py"}},             {"run": {"name": "download and...

[View in documentation](create_circleci_config.py_docs.md)

### `fetcher_folder`

Occurrences: 2

Context: ...umentParser()     parser.add_argument(         "--fetcher_folder", type=str, default=None, help="Only test that al...

[View in documentation](create_circleci_config.py_docs.md)

### `from`

Occurrences: 7

Context: ...e License.  import argparse import copy import os from dataclasses import dataclass from typing import A...

[View in documentation](create_circleci_config.py_docs.md)

### `generate_job`

Occurrences: 2

Context: ...     marker="not generate",     parallelism=6, )  generate_job = CircleCIJob(     "generate",     docker_image=[...

[View in documentation](create_circleci_config.py_docs.md)

### `generated_config`

Occurrences: 1

Context: ... j in jobs]}}     with open(os.path.join(folder, "generated_config.yml"), "w") as f:         f.write(yaml.dump(confi...

[View in documentation](create_circleci_config.py_docs.md)

### `get_doctest_files`

Occurrences: 2

Context: ...n.) py_command = 'from utils.tests_fetcher import get_doctest_files; to_test = get_doctest_files() + ["dummy.py"]; to...

[View in documentation](create_circleci_config.py_docs.md)

### `hf_hub_cache`

Occurrences: 1

Context: ...tps://huggingface.co/datasets/hf-internal-testing/hf_hub_cache/resolve/main/huggingface-cache.tar.gz && apt-get ...

[View in documentation](create_circleci_config.py_docs.md)

### `hub_job`

Occurrences: 2

Context: ..._requirements.txt"],     pytest_num_workers=4, )  hub_job = CircleCIJob(     "hub",     additional_env={"HU...

[View in documentation](create_circleci_config.py_docs.md)

### `install_steps`

Occurrences: 10

Context: ...    docker_image: list[dict[str, str]] = None     install_steps: list[str] = None     marker: Optional[str] = Non...

[View in documentation](create_circleci_config.py_docs.md)

### `is_flaky`

Occurrences: 1

Context: ...fmt: on          # Do not run tests decorated by @is_flaky on pull requests         env['RUN_FLAKY'] = os.en...

[View in documentation](create_circleci_config.py_docs.md)

### `is_pipeline_test`

Occurrences: 1

Context: ...gingface/transformers-torch-light"}],     marker="is_pipeline_test",     parallelism=4, )  custom_tokenizers_job = C...

[View in documentation](create_circleci_config.py_docs.md)

### `is_staging_test`

Occurrences: 1

Context: ...nfig --global user.name "ci"',     ],     marker="is_staging_test",     pytest_num_workers=2,     resource_class="m...

[View in documentation](create_circleci_config.py_docs.md)

### `job_name`

Occurrences: 18

Context: ...TypeError: not a string", ]   class EmptyJob:     job_name = "empty"      def to_dict(self):         steps =...

[View in documentation](create_circleci_config.py_docs.md)

### `joined_flaky_patterns`

Occurrences: 2

Context: ...xunit1 --junitxml=test-results/junit.xml"         joined_flaky_patterns = "|".join(FLAKY_TEST_FAILURE_PATTERNS)         r...

[View in documentation](create_circleci_config.py_docs.md)

### `junit_family`

Occurrences: 1

Context: ... else ""         junit_flags = " -p no:warning -o junit_family=xunit1 --junitxml=test-results/junit.xml"        ...

[View in documentation](create_circleci_config.py_docs.md)

### `junit_flags`

Occurrences: 2

Context: ...ker}'" if self.marker is not None else ""         junit_flags = " -p no:warning -o junit_family=xunit1 --junitx...

[View in documentation](create_circleci_config.py_docs.md)

### `marker_cmd`

Occurrences: 2

Context: ...imeout} " if self.command_timeout else ""         marker_cmd = f"-m '{self.marker}'" if self.marker is not Non...

[View in documentation](create_circleci_config.py_docs.md)

### `nltk`

Occurrences: 2

Context: ...load NLTK files", "command": """python -c "import nltk; nltk.download('punkt', quiet=True)" """} if "exa...

[View in documentation](create_circleci_config.py_docs.md)

### `non_model`

Occurrences: 1

Context: ...ass="large", )  non_model_job = CircleCIJob(     "non_model",     docker_image=[{"image": "huggingface/transf...

[View in documentation](create_circleci_config.py_docs.md)

### `non_model_job`

Occurrences: 2

Context: ...est_num_workers=4,     resource_class="large", )  non_model_job = CircleCIJob(     "non_model",     docker_image=...

[View in documentation](create_circleci_config.py_docs.md)

### `num_test_files_per_worker`

Occurrences: 1

Context: ...     tests_to_run: Optional[list[str]] = None     num_test_files_per_worker: Optional[int] = 10     # This should be only use...

[View in documentation](create_circleci_config.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...dules are accounted for."     )     args = parser.parse_args()      create_circleci_config(args.fetcher_folder...

[View in documentation](create_circleci_config.py_docs.md)

### `parse_test_outputs`

Occurrences: 3

Context: ..., "when": "always", "command": "python3 .circleci/parse_test_outputs.py --file tests_output.txt --skip"}},            ...

[View in documentation](create_circleci_config.py_docs.md)

### `pipelines_torch`

Occurrences: 1

Context: ...ism=8, )  pipelines_torch_job = CircleCIJob(     "pipelines_torch",     additional_env={"RUN_PIPELINE_TESTS": True}...

[View in documentation](create_circleci_config.py_docs.md)

### `pipelines_torch_job`

Occurrences: 2

Context: ...ransformers-torch-light"}],     parallelism=8, )  pipelines_torch_job = CircleCIJob(     "pipelines_torch",     additio...

[View in documentation](create_circleci_config.py_docs.md)

### `pr_documentation`

Occurrences: 1

Context: ...ples" in self.name or "pipeline" in self.name or "pr_documentation" in self.name) else f"tests_{self.name}"   # JOBS...

[View in documentation](create_circleci_config.py_docs.md)

### `pr_documentation_tests`

Occurrences: 3

Context: ...r "Circle-Token: $CIRCLE_TOKEN"' if self.name != "pr_documentation_tests" else 'echo "Skipped"'}},                        ...

[View in documentation](create_circleci_config.py_docs.md)

### `pr_documentation_tests_temp`

Occurrences: 3

Context: ...command}')" command = f'echo """{py_command}""" > pr_documentation_tests_temp.txt' doc_test_job = CircleCIJob(     "pr_document...

[View in documentation](create_circleci_config.py_docs.md)

### `pr_documentation_tests_test_list`

Occurrences: 1

Context: ...  "tail -n1 pr_documentation_tests_temp.txt | tee pr_documentation_tests_test_list.txt"     ],     tests_to_run="$(cat pr_documentat...

[View in documentation](create_circleci_config.py_docs.md)

### `process_circleci_workflow_test_reports`

Occurrences: 1

Context: ...ue"""},                     {"run": 'python utils/process_circleci_workflow_test_reports.py --workflow_id $CIRCLE_WORKFLOW_ID || true'},  ...

[View in documentation](create_circleci_config.py_docs.md)

### `processor_job`

Occurrences: 2

Context: ...ransformers-torch-light"}],     parallelism=8, )  processor_job = CircleCIJob(     "processors",     docker_image...

[View in documentation](create_circleci_config.py_docs.md)

### `py_command`

Occurrences: 4

Context: ...we have to remove # the bash output redirection.) py_command = 'from utils.tests_fetcher import get_doctest_fi...

[View in documentation](create_circleci_config.py_docs.md)

### `pytest_flags`

Occurrences: 3

Context: ...ON_PYTEST_OPTIONS, **self.pytest_options}         pytest_flags = [f"--{key}={value}" if (value is not None or ke...

[View in documentation](create_circleci_config.py_docs.md)

### `pytest_num_workers`

Occurrences: 6

Context: ...tr] = None     parallelism: Optional[int] = 0     pytest_num_workers: int = 8     pytest_options: dict[str, Any] = Non...

[View in documentation](create_circleci_config.py_docs.md)

### `pytest_options`

Occurrences: 6

Context: ...onal[int] = 0     pytest_num_workers: int = 8     pytest_options: dict[str, Any] = None     resource_class: Option...

[View in documentation](create_circleci_config.py_docs.md)

### `repeat_on_failure_flags`

Occurrences: 2

Context: ...s = "|".join(FLAKY_TEST_FAILURE_PATTERNS)         repeat_on_failure_flags = f"--reruns 5 --reruns-delay 2 --only-rerun '({j...

[View in documentation](create_circleci_config.py_docs.md)

### `repo_utils`

Occurrences: 1

Context: ...ons": 100}, )  repo_utils_job = CircleCIJob(     "repo_utils",     docker_image=[{"image":"huggingface/transfo...

[View in documentation](create_circleci_config.py_docs.md)

### `repo_utils_job`

Occurrences: 2

Context: ...lism=4,     pytest_options={"durations": 100}, )  repo_utils_job = CircleCIJob(     "repo_utils",     docker_image...

[View in documentation](create_circleci_config.py_docs.md)

### `resource_class`

Occurrences: 7

Context: ...copy.deepcopy(DEFAULT_DOCKER_IMAGE),             "resource_class": "small",             "steps": steps,         } ...

[View in documentation](create_circleci_config.py_docs.md)

### `run_tests`

Occurrences: 2

Context: ...on)         config["workflows"] = {"version": 2, "run_tests": {"jobs": [{j.job_name: {"context": ["TRANSFORME...

[View in documentation](create_circleci_config.py_docs.md)

### `sort_keys`

Occurrences: 1

Context: ...l"), "w") as f:         f.write(yaml.dump(config, sort_keys=False, default_flow_style=False).replace("' << pi...

[View in documentation](create_circleci_config.py_docs.md)

### `splitted_tests`

Occurrences: 4

Context: ...s {self.job_name}_test_list.txt) && echo $TESTS > splitted_tests.txt && echo $TESTS | tr ' ' '\n'" if self.paralle...

[View in documentation](create_circleci_config.py_docs.md)

### `store_artifacts`

Occurrences: 6

Context: ...RCLE_WORKFLOW_ID || true'},                     {"store_artifacts": {"path": "outputs"}},                     {"run...

[View in documentation](create_circleci_config.py_docs.md)

### `store_test_results`

Occurrences: 1

Context: ...-file tests_output.txt --errors"}},             {"store_test_results": {"path": "test-results"}},             {"store_...

[View in documentation](create_circleci_config.py_docs.md)

### `test_data`

Occurrences: 2

Context: ...one already, the files are inside the directory `/test_data/`.             {"run": {"name": "fetch hub object...

[View in documentation](create_circleci_config.py_docs.md)

### `test_file`

Occurrences: 4

Context: ...n = [self.tests_to_run]         else:             test_file = os.path.join("test_preparation" , f"{self.job_n...

[View in documentation](create_circleci_config.py_docs.md)

### `test_preparation`

Occurrences: 3

Context: ...      else:             test_file = os.path.join("test_preparation" , f"{self.job_name}_test_list.txt")             ...

[View in documentation](create_circleci_config.py_docs.md)

### `test_preparation_dir`

Occurrences: 1

Context: ...one:         folder = os.getcwd()     os.environ["test_preparation_dir"] = folder     jobs = [k for k in ALL_TESTS if os...

[View in documentation](create_circleci_config.py_docs.md)

### `tests_fetcher`

Occurrences: 1

Context: ...ash output redirection.) py_command = 'from utils.tests_fetcher import get_doctest_files; to_test = get_doctest_f...

[View in documentation](create_circleci_config.py_docs.md)

### `tests_hub`

Occurrences: 1

Context: ...ENV_VARIABLES.copy()         if self.job_name != "tests_hub":             # fmt: off             # not critic...

[View in documentation](create_circleci_config.py_docs.md)

### `tests_output`

Occurrences: 7

Context: ...in(pytest_flags)} $(cat splitted_tests.txt) | tee tests_output.txt)"}             },             {"run":        ...

[View in documentation](create_circleci_config.py_docs.md)

### `tests_to_run`

Occurrences: 8

Context: ...     resource_class: Optional[str] = "xlarge"     tests_to_run: Optional[list[str]] = None     num_test_files_pe...

[View in documentation](create_circleci_config.py_docs.md)

### `timeout_cmd`

Occurrences: 2

Context: ...es in advance to avoid cuncurrency issues         timeout_cmd = f"timeout {self.command_timeout} " if self.comm...

[View in documentation](create_circleci_config.py_docs.md)

### `to_dict`

Occurrences: 4

Context: ...STS": False,     # will be adjust in `CircleCIJob.to_dict`.     "RUN_FLAKY": True,     "DISABLE_SAFETENSORS...

[View in documentation](create_circleci_config.py_docs.md)

### `to_test`

Occurrences: 4

Context: ...rom utils.tests_fetcher import get_doctest_files; to_test = get_doctest_files() + ["dummy.py"]; to_test = "...

[View in documentation](create_circleci_config.py_docs.md)

### `tokenization_job`

Occurrences: 2

Context: ...."],     marker="generate",     parallelism=6, )  tokenization_job = CircleCIJob(     "tokenization",     docker_ima...

[View in documentation](create_circleci_config.py_docs.md)

### `torch_job`

Occurrences: 2

Context: ... in self.name) else f"tests_{self.name}"   # JOBS torch_job = CircleCIJob(     "torch",     docker_image=[{"i...

[View in documentation](create_circleci_config.py_docs.md)

### `typing`

Occurrences: 1

Context: ... import os from dataclasses import dataclass from typing import Any, Optional  import yaml   COMMON_ENV_VA...

[View in documentation](create_circleci_config.py_docs.md)

### `utils.tests_fetcher`

Occurrences: 1

Context: ... the bash output redirection.) py_command = 'from utils.tests_fetcher import get_doctest_files; to_test = get_doctest_f...

[View in documentation](create_circleci_config.py_docs.md)

### `workflow_id`

Occurrences: 1

Context: ...utils/process_circleci_workflow_test_reports.py --workflow_id $CIRCLE_WORKFLOW_ID || true'},                   ...

[View in documentation](create_circleci_config.py_docs.md)

### `yaml`

Occurrences: 2

Context: ...ataclass from typing import Any, Optional  import yaml   COMMON_ENV_VARIABLES = {     "OMP_NUM_THREADS":...

[View in documentation](create_circleci_config.py_docs.md)

