# Keywords: conftest.py

**File**: `tests/sagemaker/conftest.py`
**Keywords extracted**: 25

---

## Keyword Index

### `SageMakerTestEnvironment`

Occurrences: 2

Context: ..."us-east-1"  # defaults region   @dataclass class SageMakerTestEnvironment:     role = "arn:aws:iam::558105141721:role/sagem...

[View in documentation](conftest.py_docs.md)

### `attr`

Occurrences: 1

Context: ...ts name from tests  import os  import pytest from attr import dataclass   os.environ["AWS_DEFAULT_REGION...

[View in documentation](conftest.py_docs.md)

### `base_job_name`

Occurrences: 1

Context: ...s.*=\D*(.*?)$"},         ]      @property     def base_job_name(self) -> str:         return "pytorch-transformer...

[View in documentation](conftest.py_docs.md)

### `class`

Occurrences: 2

Context: ...N"] = "us-east-1"  # defaults region   @dataclass class SageMakerTestEnvironment:     role = "arn:aws:iam...

[View in documentation](conftest.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ... tests  import os  import pytest from attr import dataclass   os.environ["AWS_DEFAULT_REGION"] = "us-east-1" ...

[View in documentation](conftest.py_docs.md)

### `distributed_hyperparameters`

Occurrences: 1

Context: ...teps": 500,         "save_steps": 5500,     }     distributed_hyperparameters = {**hyperparameters, "max_steps": 1000}      @pr...

[View in documentation](conftest.py_docs.md)

### `do_eval`

Occurrences: 1

Context: ...tch_size": 16,         "do_train": True,         "do_eval": True,         "do_predict": True,         "outp...

[View in documentation](conftest.py_docs.md)

### `do_predict`

Occurrences: 1

Context: ...o_train": True,         "do_eval": True,         "do_predict": True,         "output_dir": "/opt/ml/model",   ...

[View in documentation](conftest.py_docs.md)

### `do_train`

Occurrences: 1

Context: ...       "per_device_eval_batch_size": 16,         "do_train": True,         "do_eval": True,         "do_pred...

[View in documentation](conftest.py_docs.md)

### `eval_accuracy`

Occurrences: 2

Context: ...rain_runtime.*=\D*(.*?)$"},             {"Name": "eval_accuracy", "Regex": r"eval_accuracy.*=\D*(.*?)$"},        ...

[View in documentation](conftest.py_docs.md)

### `eval_loss`

Occurrences: 2

Context: ...val_accuracy.*=\D*(.*?)$"},             {"Name": "eval_loss", "Regex": r"eval_loss.*=\D*(.*?)$"},         ]  ...

[View in documentation](conftest.py_docs.md)

### `image_uri`

Occurrences: 1

Context: ...sagemaker/scripts/pytorch"      @property     def image_uri(self) -> str:         return "763104351884.dkr.ec...

[View in documentation](conftest.py_docs.md)

### `max_steps`

Occurrences: 2

Context: ...,         "output_dir": "/opt/ml/model",         "max_steps": 500,         "save_steps": 5500,     }     dist...

[View in documentation](conftest.py_docs.md)

### `metric_definitions`

Occurrences: 1

Context: ...meters, "max_steps": 1000}      @property     def metric_definitions(self) -> str:         return [             {"Name...

[View in documentation](conftest.py_docs.md)

### `output_dir`

Occurrences: 1

Context: ...eval": True,         "do_predict": True,         "output_dir": "/opt/ml/model",         "max_steps": 500,     ...

[View in documentation](conftest.py_docs.md)

### `per_device_eval_batch_size`

Occurrences: 1

Context: ...      "per_device_train_batch_size": 16,         "per_device_eval_batch_size": 16,         "do_train": True,         "do_eval"...

[View in documentation](conftest.py_docs.md)

### `per_device_train_batch_size`

Occurrences: 1

Context: ...ameters = {         "task_name": "mnli",         "per_device_train_batch_size": 16,         "per_device_eval_batch_size": 16,  ...

[View in documentation](conftest.py_docs.md)

### `pytest`

Occurrences: 2

Context: ...eferencing its name from tests  import os  import pytest from attr import dataclass   os.environ["AWS_DEFA...

[View in documentation](conftest.py_docs.md)

### `sagemaker_execution_role`

Occurrences: 1

Context: ...nment:     role = "arn:aws:iam::558105141721:role/sagemaker_execution_role"     hyperparameters = {         "task_name": "mn...

[View in documentation](conftest.py_docs.md)

### `save_steps`

Occurrences: 1

Context: ...opt/ml/model",         "max_steps": 500,         "save_steps": 5500,     }     distributed_hyperparameters = {...

[View in documentation](conftest.py_docs.md)

### `sm_env`

Occurrences: 1

Context: ...ubuntu18.04"   @pytest.fixture(scope="class") def sm_env(request):     request.cls.env = SageMakerTestEnvi...

[View in documentation](conftest.py_docs.md)

### `task_name`

Occurrences: 1

Context: ..._execution_role"     hyperparameters = {         "task_name": "mnli",         "per_device_train_batch_size": ...

[View in documentation](conftest.py_docs.md)

### `test_path`

Occurrences: 1

Context: ...pytorch-transformers-test"      @property     def test_path(self) -> str:         return "./tests/sagemaker/s...

[View in documentation](conftest.py_docs.md)

### `tests`

Occurrences: 2

Context: ... it will be "used" by # referencing its name from tests  import os  import pytest from attr import datacl...

[View in documentation](conftest.py_docs.md)

### `train_runtime`

Occurrences: 2

Context: ...f) -> str:         return [             {"Name": "train_runtime", "Regex": r"train_runtime.*=\D*(.*?)$"},        ...

[View in documentation](conftest.py_docs.md)

