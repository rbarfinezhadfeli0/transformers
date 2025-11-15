# Keywords: test_single_node_gpu.py

**File**: `tests/sagemaker/test_single_node_gpu.py`
**Keywords extracted**: 45

---

## Keyword Index

### `HuggingFace`

Occurrences: 2

Context: ...obAnalytics     from sagemaker.huggingface import HuggingFace   @pytest.mark.skipif(     literal_eval(os.getenv...

[View in documentation](test_single_node_gpu.py_docs.md)

### `SageMaker`

Occurrences: 1

Context: ...al_loss"]["value"])         # get train time from SageMaker job, this includes starting, preprocessing, stopp...

[View in documentation](test_single_node_gpu.py_docs.md)

### `Session`

Occurrences: 2

Context: ..._sagemaker_available():     from sagemaker import Session, TrainingJobAnalytics     from sagemaker.huggingf...

[View in documentation](test_single_node_gpu.py_docs.md)

### `SingleNodeTest`

Occurrences: 1

Context: ... 0.6, "eval_loss": 0.9},         },     ] ) class SingleNodeTest(unittest.TestCase):     def setUp(self):         ...

[View in documentation](test_single_node_gpu.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...         },     ] ) class SingleNodeTest(unittest.TestCase):     def setUp(self):         subprocess.run(   ...

[View in documentation](test_single_node_gpu.py_docs.md)

### `TrainingJobAnalytics`

Occurrences: 3

Context: ...r_available():     from sagemaker import Session, TrainingJobAnalytics     from sagemaker.huggingface import HuggingFace...

[View in documentation](test_single_node_gpu.py_docs.md)

### `TrainingTimeInSeconds`

Occurrences: 1

Context: ...ning_job(estimator.latest_training_job.name).get("TrainingTimeInSeconds", 999999)         )          # assert kpis       ...

[View in documentation](test_single_node_gpu.py_docs.md)

### `base_job_name`

Occurrences: 2

Context: ...        image_uri=self.env.image_uri,             base_job_name=f"{self.env.base_job_name}-single",             i...

[View in documentation](test_single_node_gpu.py_docs.md)

### `create_estimator`

Occurrences: 2

Context: ...   )         assert hasattr(self, "env")      def create_estimator(self, instance_count=1):         # creates estima...

[View in documentation](test_single_node_gpu.py_docs.md)

### `debugger_hook_config`

Occurrences: 1

Context: ...    instance_type=self.instance_type,             debugger_hook_config=False,             hyperparameters={**self.env.hy...

[View in documentation](test_single_node_gpu.py_docs.md)

### `describe_training_job`

Occurrences: 1

Context: ...g         train_runtime = (             Session().describe_training_job(estimator.latest_training_job.name).get("Training...

[View in documentation](test_single_node_gpu.py_docs.md)

### `entry_point`

Occurrences: 1

Context: ...estimator         return HuggingFace(             entry_point=self.script,             source_dir=self.env.test...

[View in documentation](test_single_node_gpu.py_docs.md)

### `eval_accuracy`

Occurrences: 7

Context: ...",             "results": {"train_runtime": 650, "eval_accuracy": 0.6, "eval_loss": 0.9},         },     ] ) clas...

[View in documentation](test_single_node_gpu.py_docs.md)

### `eval_loss`

Occurrences: 7

Context: ...s": {"train_runtime": 650, "eval_accuracy": 0.6, "eval_loss": 0.9},         },     ] ) class SingleNodeTest(u...

[View in documentation](test_single_node_gpu.py_docs.md)

### `export_csv`

Occurrences: 1

Context: ...job_name):         TrainingJobAnalytics(job_name).export_csv(f"{self.env.test_path}/{job_name}_metrics.csv")  ...

[View in documentation](test_single_node_gpu.py_docs.md)

### `from`

Occurrences: 6

Context: ... json import os import subprocess import unittest from ast import literal_eval  import pytest from param...

[View in documentation](test_single_node_gpu.py_docs.md)

### `image_uri`

Occurrences: 2

Context: ...path,             role=self.env.role,             image_uri=self.env.image_uri,             base_job_name=f"{...

[View in documentation](test_single_node_gpu.py_docs.md)

### `instance_count`

Occurrences: 3

Context: ...attr(self, "env")      def create_estimator(self, instance_count=1):         # creates estimator         return Hu...

[View in documentation](test_single_node_gpu.py_docs.md)

### `instance_type`

Occurrences: 3

Context: ... "distilbert/distilbert-base-cased",             "instance_type": "ml.g4dn.xlarge",             "results": {"trai...

[View in documentation](test_single_node_gpu.py_docs.md)

### `is_sagemaker_available`

Occurrences: 2

Context: ...terized import parameterized_class  from . import is_sagemaker_available   if is_sagemaker_available():     from sagemaker...

[View in documentation](test_single_node_gpu.py_docs.md)

### `job_name`

Occurrences: 3

Context: ...36",         )      def save_results_as_csv(self, job_name):         TrainingJobAnalytics(job_name).export_c...

[View in documentation](test_single_node_gpu.py_docs.md)

### `json`

Occurrences: 4

Context: ...import json import os import subprocess import unittest from ...

[View in documentation](test_single_node_gpu.py_docs.md)

### `latest_training_job`

Occurrences: 3

Context: ...esult_metrics_df = TrainingJobAnalytics(estimator.latest_training_job.name).dataframe()          # extract kpis        ...

[View in documentation](test_single_node_gpu.py_docs.md)

### `literal_eval`

Occurrences: 2

Context: ...import subprocess import unittest from ast import literal_eval  import pytest from parameterized import paramete...

[View in documentation](test_single_node_gpu.py_docs.md)

### `metric_definitions`

Occurrences: 2

Context: ...e_or_path": self.model_name_or_path},             metric_definitions=self.env.metric_definitions,             py_versi...

[View in documentation](test_single_node_gpu.py_docs.md)

### `metric_name`

Occurrences: 2

Context: ...curacy = list(result_metrics_df[result_metrics_df.metric_name == "eval_accuracy"]["value"])         eval_loss =...

[View in documentation](test_single_node_gpu.py_docs.md)

### `model_name_or_path`

Occurrences: 3

Context: ...            "script": "run_glue.py",             "model_name_or_path": "distilbert/distilbert-base-cased",            ...

[View in documentation](test_single_node_gpu.py_docs.md)

### `parameterized`

Occurrences: 1

Context: ... from ast import literal_eval  import pytest from parameterized import parameterized_class  from . import is_sage...

[View in documentation](test_single_node_gpu.py_docs.md)

### `parameterized_class`

Occurrences: 2

Context: ...ral_eval  import pytest from parameterized import parameterized_class  from . import is_sagemaker_available   if is_sag...

[View in documentation](test_single_node_gpu.py_docs.md)

### `py_version`

Occurrences: 1

Context: ...initions=self.env.metric_definitions,             py_version="py36",         )      def save_results_as_csv(se...

[View in documentation](test_single_node_gpu.py_docs.md)

### `pytest`

Occurrences: 3

Context: ...ort unittest from ast import literal_eval  import pytest from parameterized import parameterized_class  fr...

[View in documentation](test_single_node_gpu.py_docs.md)

### `result_metrics_df`

Occurrences: 5

Context: ...timator.fit()          # result dataframe         result_metrics_df = TrainingJobAnalytics(estimator.latest_training_...

[View in documentation](test_single_node_gpu.py_docs.md)

### `run_glue`

Occurrences: 3

Context: ...zed_class(     [         {             "script": "run_glue.py",             "model_name_or_path": "distilber...

[View in documentation](test_single_node_gpu.py_docs.md)

### `sagemaker`

Occurrences: 2

Context: ...available   if is_sagemaker_available():     from sagemaker import Session, TrainingJobAnalytics     from sag...

[View in documentation](test_single_node_gpu.py_docs.md)

### `sagemaker.huggingface`

Occurrences: 1

Context: ...ker import Session, TrainingJobAnalytics     from sagemaker.huggingface import HuggingFace   @pytest.mark.skipif(     lit...

[View in documentation](test_single_node_gpu.py_docs.md)

### `save_results_as_csv`

Occurrences: 1

Context: ...            py_version="py36",         )      def save_results_as_csv(self, job_name):         TrainingJobAnalytics(job...

[View in documentation](test_single_node_gpu.py_docs.md)

### `setUp`

Occurrences: 1

Context: ... class SingleNodeTest(unittest.TestCase):     def setUp(self):         subprocess.run(             f"cp ....

[View in documentation](test_single_node_gpu.py_docs.md)

### `sm_env`

Occurrences: 1

Context: ...ransformers version", ) @pytest.mark.usefixtures("sm_env") @parameterized_class(     [         {          ...

[View in documentation](test_single_node_gpu.py_docs.md)

### `source_dir`

Occurrences: 1

Context: ...             entry_point=self.script,             source_dir=self.env.test_path,             role=self.env.rol...

[View in documentation](test_single_node_gpu.py_docs.md)

### `subprocess`

Occurrences: 2

Context: ...import json import os import subprocess import unittest from ast import literal_eval  imp...

[View in documentation](test_single_node_gpu.py_docs.md)

### `test_glue`

Occurrences: 1

Context: ....env.test_path}/{job_name}_metrics.csv")      def test_glue(self):         # create estimator         estimat...

[View in documentation](test_single_node_gpu.py_docs.md)

### `test_path`

Occurrences: 3

Context: ...pytorch/text-classification/run_glue.py {self.env.test_path}/run_glue.py".split(),             encoding="utf-...

[View in documentation](test_single_node_gpu.py_docs.md)

### `train_runtime`

Occurrences: 5

Context: ...type": "ml.g4dn.xlarge",             "results": {"train_runtime": 650, "eval_accuracy": 0.6, "eval_loss": 0.9},  ...

[View in documentation](test_single_node_gpu.py_docs.md)

### `train_time`

Occurrences: 1

Context: ...}.json", "w") as outfile:             json.dump({"train_time": train_runtime, "eval_accuracy": eval_accuracy, ...

[View in documentation](test_single_node_gpu.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...import json import os import subprocess import unittest from ast import literal_eval  import pytest from ...

[View in documentation](test_single_node_gpu.py_docs.md)

