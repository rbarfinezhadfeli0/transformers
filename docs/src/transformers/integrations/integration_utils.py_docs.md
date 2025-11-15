# Documentation for `src/transformers/integrations/integration_utils.py`

## File Metadata

- **Full Path**: `src/transformers/integrations/integration_utils.py`
- **File Size**: 105,396 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# Copyright 2020 The HuggingFace Team. All rights reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
"""
Integrations with other Python libraries.
"""

import copy
import functools
import importlib.metadata
import importlib.util
import json
import numbers
import os
import re
import shutil
import sys
import tempfile
from dataclasses import fields
from enum import Enum
from pathlib import Path
from typing import TYPE_CHECKING, Any, Literal, Optional, Union

import numpy as np
import packaging.version

from transformers.utils.import_utils import _is_package_available


if os.getenv("WANDB_MODE") == "offline":
    print("[INFO] Running in WANDB offline mode")

from .. import PreTrainedModel, TrainingArguments
from .. import __version__ as version
from ..utils import (
    PushToHubMixin,
    flatten_dict,
    is_datasets_available,
    is_pandas_available,
    is_torch_available,
    logging,
)


logger = logging.get_logger(__name__)


if is_torch_available():
    import torch
    import torch.distributed as dist

# comet_ml requires to be imported before any ML frameworks
_MIN_COMET_VERSION = "3.43.2"
try:
    _comet_version = importlib.metadata.version("comet_ml")
    _is_comet_installed = True

    _is_comet_recent_enough = packaging.version.parse(_comet_version) >= packaging.version.parse(_MIN_COMET_VERSION)

    # Check if the Comet API Key is set
    import comet_ml

    if comet_ml.config.get_config("comet.api_key") is not None:
        _is_comet_configured = True
    else:
        _is_comet_configured = False
except (importlib.metadata.PackageNotFoundError, ImportError, ValueError, TypeError, AttributeError, KeyError):
    _comet_version = None
    _is_comet_installed = False
    _is_comet_recent_enough = False
    _is_comet_configured = False

_has_neptune = (
    importlib.util.find_spec("neptune") is not None or importlib.util.find_spec("neptune-client") is not None
)
if TYPE_CHECKING and _has_neptune:
    try:
        _neptune_version = importlib.metadata.version("neptune")
        logger.info(f"Neptune version {_neptune_version} available.")
    except importlib.metadata.PackageNotFoundError:
        try:
            _neptune_version = importlib.metadata.version("neptune-client")
            logger.info(f"Neptune-client version {_neptune_version} available.")
        except importlib.metadata.PackageNotFoundError:
            _has_neptune = False

from .. import modelcard  # noqa: E402
from ..trainer_callback import ProgressCallback, TrainerCallback  # noqa: E402
from ..trainer_utils import PREFIX_CHECKPOINT_DIR, BestRun, IntervalStrategy  # noqa: E402
from ..training_args import ParallelMode  # noqa: E402
from ..utils import ENV_VARS_TRUE_VALUES, is_torch_xla_available  # noqa: E402


# Integration functions:
def is_wandb_available():
    if importlib.util.find_spec("wandb") is not None:
        import wandb

        # wandb might still be detected by find_spec after an uninstall (leftover files or metadata), but not actually
        # import correctly. To confirm it's fully installed and usable, we check for a key attribute like "run".
        return hasattr(wandb, "run")
    else:
        return False


def is_trackio_available():
    return importlib.util.find_spec("trackio") is not None


def is_clearml_available():
    return importlib.util.find_spec("clearml") is not None


def is_comet_available():
    if _is_comet_installed is False:
        return False

    if _is_comet_recent_enough is False:
        logger.warning(
            "comet_ml version %s is installed, but version %s or higher is required. "
            "Please update comet_ml to the latest version to enable Comet logging with pip install 'comet-ml>=%s'.",
            _comet_version,
            _MIN_COMET_VERSION,
            _MIN_COMET_VERSION,
        )
        return False

    if _is_comet_configured is False:
        logger.warning(
            "comet_ml is installed but the Comet API Key is not configured. "
            "Please set the `COMET_API_KEY` environment variable to enable Comet logging. "
            "Check out the documentation for other ways of configuring it: "
            "https://www.comet.com/docs/v2/guides/experiment-management/configure-sdk/#set-the-api-key"
        )
        return False

    return True


def is_tensorboard_available():
    return importlib.util.find_spec("tensorboard") is not None or importlib.util.find_spec("tensorboardX") is not None


def is_optuna_available():
    return importlib.util.find_spec("optuna") is not None


def is_ray_available():
    return importlib.util.find_spec("ray") is not None


def is_ray_tune_available():
    if not is_ray_available():
        return False
    return importlib.util.find_spec("ray.tune") is not None


def is_azureml_available():
    if importlib.util.find_spec("azureml") is None:
        return False
    if importlib.util.find_spec("azureml.core") is None:
        return False
    return importlib.util.find_spec("azureml.core.run") is not None


def is_mlflow_available():
    if os.getenv("DISABLE_MLFLOW_INTEGRATION", "FALSE").upper() == "TRUE":
        return False
    return importlib.util.find_spec("mlflow") is not None


def is_dagshub_available():
    return None not in [importlib.util.find_spec("dagshub"), importlib.util.find_spec("mlflow")]


def is_neptune_available():
    return _has_neptune


def is_codecarbon_available():
    return importlib.util.find_spec("codecarbon") is not None


def is_flytekit_available():
    return importlib.util.find_spec("flytekit") is not None


def is_flyte_deck_standard_available():
    if not is_flytekit_available():
        return False
```

*Note: Showing first 200 lines of 2375 total lines. See original file for complete content.*

## High-Level Overview

This file `integration_utils.py` is located at `src/transformers/integrations` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import copy`
- `import functools`
- `import importlib.metadata`
- `import importlib.util`
- `import json`
- `import numbers`
- `import os`
- `import re`
- `import shutil`
- `import sys`
- `import tempfile`
- `from dataclasses import fields`
- `from enum import Enum`
- `from pathlib import Path`
- `from typing import TYPE_CHECKING, Any, Literal, Optional, Union`
- `import numpy`
- `import packaging.version`
- `from transformers.utils.import_utils import _is_package_available`
- `from .. import PreTrainedModel, TrainingArguments`
- `from .. import __version__ as version`

*...and 6 more imports*

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`TensorBoardCallback`**: A class implementing specific functionality
- **`WandbLogModel`**: A class implementing specific functionality
- **`WandbCallback`**: A class implementing specific functionality
- **`TrackioCallback`**: A class implementing specific functionality
- **`CometCallback`**: A class implementing specific functionality
- **`AzureMLCallback`**: A class implementing specific functionality
- **`MLflowCallback`**: A class implementing specific functionality
- **`DagsHubCallback`**: A class implementing specific functionality
- **`NeptuneMissingConfiguration`**: A class implementing specific functionality
- **`NeptuneCallback`**: A class implementing specific functionality
- **`CodeCarbonCallback`**: A class implementing specific functionality
- **`ClearMLCallback`**: A class implementing specific functionality
- **`FlyteCallback`**: A class implementing specific functionality
- **`DVCLiveCallback`**: A class implementing specific functionality
- **`SwanLabCallback`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`is_wandb_available()`**: Function providing specific functionality
- **`is_trackio_available()`**: Function providing specific functionality
- **`is_clearml_available()`**: Function providing specific functionality
- **`is_comet_available()`**: Function providing specific functionality
- **`is_tensorboard_available()`**: Function providing specific functionality
- **`is_optuna_available()`**: Function providing specific functionality
- **`is_ray_available()`**: Function providing specific functionality
- **`is_ray_tune_available()`**: Function providing specific functionality
- **`is_azureml_available()`**: Function providing specific functionality
- **`is_mlflow_available()`**: Function providing specific functionality
- **`is_dagshub_available()`**: Function providing specific functionality
- **`is_neptune_available()`**: Function providing specific functionality
- **`is_codecarbon_available()`**: Function providing specific functionality
- **`is_flytekit_available()`**: Function providing specific functionality
- **`is_flyte_deck_standard_available()`**: Function providing specific functionality
- **`is_dvclive_available()`**: Function providing specific functionality
- **`is_swanlab_available()`**: Function providing specific functionality
- **`hp_params()`**: Function providing specific functionality
- **`run_hp_search_optuna()`**: Function providing specific functionality
- **`run_hp_search_ray()`**: Function providing specific functionality
- **`run_hp_search_wandb()`**: Function providing specific functionality
- **`get_available_reporting_integrations()`**: Function providing specific functionality
- **`rewrite_logs()`**: Function providing specific functionality
- **`default_logdir()`**: Function providing specific functionality
- **`save_model_architecture_to_file()`**: Function providing specific functionality
- **`get_reporting_integration_callbacks()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.integrations.integration_utils import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/integrations/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 2,375
- **File Size**: 105,396 bytes

For Python files, performance characteristics depend on:
- Algorithm complexity in functions
- Data structure choices
- External library dependencies
- I/O operations

Review specific functions for detailed complexity analysis.

## Security & Safety Considerations

**Potential security considerations found:**

- Use of pickle - potential arbitrary code execution risk
- Potential sensitive data handling

*Note: These are potential concerns that should be reviewed in context.*

## Alternatives & Variants

This Python implementation could potentially be rewritten using:
- Different algorithmic approaches for better performance
- Alternative libraries or frameworks
- Different design patterns (OOP, functional, etc.)
- Type hints and modern Python features for better maintainability

## Testing & Usage Notes

To test this module:

1. Write unit tests covering all functions and classes
2. Use pytest or unittest framework
3. Run tests with: `pytest tests/` (if test files exist)
4. Verify code coverage with: `pytest --cov=integration_utils`

## Related Files

- See `src/transformers/integrations/index.md` for an index of related files in this folder
- See `src/transformers/integrations/doc.md` for folder-level documentation
- See `src/transformers/integrations/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`integration_utils.py_kw.md`](./integration_utils.py_kw.md)
- **Original source**: `../../src/transformers/integrations/integration_utils.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
