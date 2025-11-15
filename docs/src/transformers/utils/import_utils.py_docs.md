# Documentation for `src/transformers/utils/import_utils.py`

## File Metadata

- **Full Path**: `src/transformers/utils/import_utils.py`
- **File Size**: 90,030 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# Copyright 2022 The HuggingFace Team. All rights reserved.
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
Import utilities: Utilities related to imports and our lazy inits.
"""

import importlib.machinery
import importlib.metadata
import importlib.util
import json
import operator
import os
import re
import shutil
import subprocess
import sys
from collections import OrderedDict
from collections.abc import Callable
from enum import Enum
from functools import lru_cache
from itertools import chain
from types import ModuleType
from typing import Any

from packaging import version

from . import logging


logger = logging.get_logger(__name__)  # pylint: disable=invalid-name


PACKAGE_DISTRIBUTION_MAPPING = importlib.metadata.packages_distributions()


def _is_package_available(pkg_name: str, return_version: bool = False) -> tuple[bool, str] | bool:
    """Check if `pkg_name` exist, and optionally try to get its version"""
    spec = importlib.util.find_spec(pkg_name)
    package_exists = spec is not None
    package_version = "N/A"
    if package_exists and return_version:
        try:
            # importlib.metadata works with the distribution package, which may be different from the import
            # name (e.g. `PIL` is the import name, but `pillow` is the distribution name)
            distributions = PACKAGE_DISTRIBUTION_MAPPING[pkg_name]
            # In most cases, the packages are well-behaved and both have the same name. If it's not the case, we
            # pick the first item of the list as best guess (it's almost always a list of length 1 anyway)
            distribution_name = pkg_name if pkg_name in distributions else distributions[0]
            package_version = importlib.metadata.version(distribution_name)
        except (importlib.metadata.PackageNotFoundError, KeyError):
            # If we cannot find the metadata (because of editable install for example), try to import directly.
            # Note that this branch will almost never be run, so we do not import packages for nothing here
            package = importlib.import_module(pkg_name)
            package_version = getattr(package, "__version__", "N/A")
        logger.debug(f"Detected {pkg_name} version: {package_version}")
    if return_version:
        return package_exists, package_version
    else:
        return package_exists


ENV_VARS_TRUE_VALUES = {"1", "ON", "YES", "TRUE"}
ENV_VARS_TRUE_AND_AUTO_VALUES = ENV_VARS_TRUE_VALUES.union({"AUTO"})

# Try to run a native pytorch job in an environment with TorchXLA installed by setting this value to 0.
USE_TORCH_XLA = os.environ.get("USE_TORCH_XLA", "1").upper()

ACCELERATE_MIN_VERSION = "1.1.0"
BITSANDBYTES_MIN_VERSION = "0.46.1"
SCHEDULEFREE_MIN_VERSION = "1.2.6"
FSDP_MIN_VERSION = "1.12.0"
GGUF_MIN_VERSION = "0.10.0"
XLA_FSDPV2_MIN_VERSION = "2.2.0"
HQQ_MIN_VERSION = "0.2.1"
VPTQ_MIN_VERSION = "0.0.4"
TORCHAO_MIN_VERSION = "0.4.0"
AUTOROUND_MIN_VERSION = "0.5.0"
TRITON_MIN_VERSION = "1.0.0"
KERNELS_MIN_VERSION = "0.9.0"


@lru_cache
def is_torch_available() -> bool:
    is_available, torch_version = _is_package_available("torch", return_version=True)
    if is_available and version.parse(torch_version) < version.parse("2.2.0"):
        logger.warning_once(f"Disabling PyTorch because PyTorch >= 2.2 is required but found {torch_version}")
    return is_available and version.parse(torch_version) >= version.parse("2.2.0")


@lru_cache
def get_torch_version() -> str:
    _, torch_version = _is_package_available("torch", return_version=True)
    return torch_version


@lru_cache
def is_torch_greater_or_equal(library_version: str, accept_dev: bool = False) -> bool:
    """
    Accepts a library version and returns True if the current version of the library is greater than or equal to the
    given version. If `accept_dev` is True, it will also accept development versions (e.g. 2.7.0.dev20250320 matches
    2.7.0).
    """
    if not is_torch_available():
        return False

    if accept_dev:
        return version.parse(version.parse(get_torch_version()).base_version) >= version.parse(library_version)
    else:
        return version.parse(get_torch_version()) >= version.parse(library_version)


@lru_cache
def is_torch_less_or_equal(library_version: str, accept_dev: bool = False) -> bool:
    """
    Accepts a library version and returns True if the current version of the library is less than or equal to the
    given version. If `accept_dev` is True, it will also accept development versions (e.g. 2.7.0.dev20250320 matches
    2.7.0).
    """
    if not is_torch_available():
        return False

    if accept_dev:
        return version.parse(version.parse(get_torch_version()).base_version) <= version.parse(library_version)
    else:
        return version.parse(get_torch_version()) <= version.parse(library_version)


@lru_cache
def is_torch_accelerator_available() -> bool:
    if is_torch_available():
        import torch

        return hasattr(torch, "accelerator")

    return False


@lru_cache
def is_torch_cuda_available() -> bool:
    if is_torch_available():
        import torch

        return torch.cuda.is_available()
    return False


@lru_cache
def is_cuda_platform() -> bool:
    if is_torch_available():
        import torch

        return torch.version.cuda is not None
    return False


@lru_cache
def is_rocm_platform() -> bool:
    if is_torch_available():
        import torch

        return torch.version.hip is not None
    return False


@lru_cache
def is_habana_gaudi1() -> bool:
    if not is_torch_hpu_available():
        return False

    import habana_frameworks.torch.utils.experimental as htexp

    # Check if the device is Gaudi1 (vs Gaudi2, Gaudi3)
    return htexp._get_device_type() == htexp.synDeviceType.synDeviceGaudi


@lru_cache
def is_torch_mps_available(min_version: str | None = None) -> bool:
    if is_torch_available():
        import torch

        if hasattr(torch.backends, "mps"):
            backend_available = torch.backends.mps.is_available() and torch.backends.mps.is_built()
            if min_version is not None:
                flag = version.parse(get_torch_version()) >= version.parse(min_version)
                backend_available = backend_available and flag
            return backend_available
    return False


```

*Note: Showing first 200 lines of 2522 total lines. See original file for complete content.*

## High-Level Overview

This file `import_utils.py` is located at `src/transformers/utils` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import importlib.machinery`
- `import importlib.metadata`
- `import importlib.util`
- `import json`
- `import operator`
- `import os`
- `import re`
- `import shutil`
- `import subprocess`
- `import sys`
- `from collections import OrderedDict`
- `from collections.abc import Callable`
- `from enum import Enum`
- `from functools import lru_cache`
- `from itertools import chain`
- `from types import ModuleType`
- `from typing import Any`
- `from packaging import version`
- `from . import logging`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`DummyObject`**: A class implementing specific functionality
- **`_LazyModule`**: A class implementing specific functionality
- **`OptionalDependencyNotAvailable`**: A class implementing specific functionality
- **`VersionComparison`**: A class implementing specific functionality
- **`Backend`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`_is_package_available()`**: Function providing specific functionality
- **`is_torch_available()`**: Function providing specific functionality
- **`get_torch_version()`**: Function providing specific functionality
- **`is_torch_greater_or_equal()`**: Function providing specific functionality
- **`is_torch_less_or_equal()`**: Function providing specific functionality
- **`is_torch_accelerator_available()`**: Function providing specific functionality
- **`is_torch_cuda_available()`**: Function providing specific functionality
- **`is_cuda_platform()`**: Function providing specific functionality
- **`is_rocm_platform()`**: Function providing specific functionality
- **`is_habana_gaudi1()`**: Function providing specific functionality
- **`is_torch_mps_available()`**: Function providing specific functionality
- **`is_torch_npu_available()`**: Function providing specific functionality
- **`is_torch_xpu_available()`**: Function providing specific functionality
- **`is_torch_mlu_available()`**: Function providing specific functionality
- **`is_torch_musa_available()`**: Function providing specific functionality
- **`is_torch_xla_available()`**: Function providing specific functionality
- **`is_torch_hpu_available()`**: Function providing specific functionality
- **`is_torch_bf16_gpu_available()`**: Function providing specific functionality
- **`is_torch_fp16_available_on_device()`**: Function providing specific functionality
- **`is_torch_bf16_available_on_device()`**: Function providing specific functionality
- **`is_torch_tf32_available()`**: Function providing specific functionality
- **`is_torch_flex_attn_available()`**: Function providing specific functionality
- **`is_kenlm_available()`**: Function providing specific functionality
- **`is_kernels_available()`**: Function providing specific functionality
- **`is_cv2_available()`**: Function providing specific functionality
- **`is_yt_dlp_available()`**: Function providing specific functionality
- **`is_libcst_available()`**: Function providing specific functionality
- **`is_accelerate_available()`**: Function providing specific functionality
- **`is_triton_available()`**: Function providing specific functionality
- **`is_hadamard_available()`**: Function providing specific functionality

*...and 131 more functions*

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.utils.import_utils import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/utils/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 2,522
- **File Size**: 90,030 bytes

For Python files, performance characteristics depend on:
- Algorithm complexity in functions
- Data structure choices
- External library dependencies
- I/O operations

Review specific functions for detailed complexity analysis.

## Security & Safety Considerations

**Potential security considerations found:**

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
4. Verify code coverage with: `pytest --cov=import_utils`

## Related Files

- See `src/transformers/utils/index.md` for an index of related files in this folder
- See `src/transformers/utils/doc.md` for folder-level documentation
- See `src/transformers/utils/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`import_utils.py_kw.md`](./import_utils.py_kw.md)
- **Original source**: `../../src/transformers/utils/import_utils.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
