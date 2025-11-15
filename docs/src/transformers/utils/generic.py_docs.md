# Documentation for `src/transformers/utils/generic.py`

## File Metadata

- **Full Path**: `src/transformers/utils/generic.py`
- **File Size**: 38,242 bytes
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
Generic utilities
"""

import inspect
import json
import os
import tempfile
import warnings
from collections import OrderedDict, UserDict, defaultdict
from collections.abc import Callable, Iterable, MutableMapping
from contextlib import AbstractContextManager, ExitStack, contextmanager
from dataclasses import dataclass, fields, is_dataclass
from enum import Enum
from functools import partial, wraps
from typing import Any, Optional, TypedDict

import numpy as np

from ..utils import logging
from .import_utils import is_mlx_available, is_torch_available, is_torch_fx_proxy, requires


_CAN_RECORD_REGISTRY = {}


logger = logging.get_logger(__name__)

_is_torch_available = False
if is_torch_available():
    # required for @can_return_tuple decorator to work with torchdynamo
    import torch

    from ..model_debugging_utils import model_addition_debugger_context

    _is_torch_available = True


# vendored from distutils.util
def strtobool(val):
    """Convert a string representation of truth to true (1) or false (0).

    True values are 'y', 'yes', 't', 'true', 'on', and '1'; false values are 'n', 'no', 'f', 'false', 'off', and '0'.
    Raises ValueError if 'val' is anything else.
    """
    val = val.lower()
    if val in {"y", "yes", "t", "true", "on", "1"}:
        return 1
    if val in {"n", "no", "f", "false", "off", "0"}:
        return 0
    raise ValueError(f"invalid truth value {val!r}")


def infer_framework_from_repr(x):
    """
    Tries to guess the framework of an object `x` from its repr (brittle but will help in `is_tensor` to try the
    frameworks in a smart order, without the need to import the frameworks).
    """
    representation = str(type(x))
    if representation.startswith("<class 'torch."):
        return "pt"
    elif representation.startswith("<class 'numpy."):
        return "np"
    elif representation.startswith("<class 'mlx."):
        return "mlx"


def _get_frameworks_and_test_func(x):
    """
    Returns an (ordered since we are in Python 3.7+) dictionary framework to test function, which places the framework
    we can guess from the repr first, then Numpy, then the others.
    """
    framework_to_test = {
        "pt": is_torch_tensor,
        "np": is_numpy_array,
        "mlx": is_mlx_array,
    }
    preferred_framework = infer_framework_from_repr(x)
    # We will test this one first, then numpy, then the others.
    frameworks = [] if preferred_framework is None else [preferred_framework]
    if preferred_framework != "np":
        frameworks.append("np")
    frameworks.extend([f for f in framework_to_test if f not in [preferred_framework, "np"]])
    return {f: framework_to_test[f] for f in frameworks}


def is_tensor(x):
    """
    Tests if `x` is a `torch.Tensor`, `np.ndarray` or `mlx.array` in the order defined by `infer_framework_from_repr`
    """
    # This gives us a smart order to test the frameworks with the corresponding tests.
    framework_to_test_func = _get_frameworks_and_test_func(x)
    for test_func in framework_to_test_func.values():
        if test_func(x):
            return True

    # Tracers
    if is_torch_fx_proxy(x):
        return True

    return False


def is_numpy_array(x):
    """
    Tests if `x` is a numpy array or not.
    """
    return isinstance(x, np.ndarray)


def is_torch_tensor(x):
    """
    Tests if `x` is a torch tensor or not. Safe to call even if torch is not installed.
    """
    return _is_torch_available and isinstance(x, torch.Tensor)


def is_torch_device(x):
    """
    Tests if `x` is a torch device or not. Safe to call even if torch is not installed.
    """
    return _is_torch_available and isinstance(x, torch.device)


def is_torch_dtype(x):
    """
    Tests if `x` is a torch dtype or not. Safe to call even if torch is not installed.
    """
    if not _is_torch_available:
        return False
    if isinstance(x, str):
        if hasattr(torch, x):
            x = getattr(torch, x)
        else:
            return False
    return isinstance(x, torch.dtype)


def _is_mlx(x):
    import mlx.core as mx

    return isinstance(x, mx.array)


def is_mlx_array(x):
    """
    Tests if `x` is a mlx array or not. Safe to call even when mlx is not installed.
    """
    return False if not is_mlx_available() else _is_mlx(x)


def to_py_obj(obj):
    """
    Convert a PyTorch tensor, Numpy array or python list to a python list.
    """
    if isinstance(obj, (int, float)):
        return obj
    elif isinstance(obj, (dict, UserDict)):
        return {k: to_py_obj(v) for k, v in obj.items()}
    elif isinstance(obj, (list, tuple)):
        try:
            arr = np.array(obj)
            if np.issubdtype(arr.dtype, np.integer) or np.issubdtype(arr.dtype, np.floating):
                return arr.tolist()
        except Exception:
            pass
        return [to_py_obj(o) for o in obj]

    framework_to_py_obj = {
        "pt": lambda obj: obj.tolist(),
        "np": lambda obj: obj.tolist(),
    }

    # This gives us a smart order to test the frameworks with the corresponding tests.
    framework_to_test_func = _get_frameworks_and_test_func(obj)
    for framework, test_func in framework_to_test_func.items():
        if test_func(obj):
            return framework_to_py_obj[framework](obj)

    # tolist also works on 0d np arrays
    if isinstance(obj, np.number):
        return obj.tolist()
    else:
        return obj


def to_numpy(obj):
```

*Note: Showing first 200 lines of 1026 total lines. See original file for complete content.*

## High-Level Overview

This file `generic.py` is located at `src/transformers/utils` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import inspect`
- `import json`
- `import os`
- `import tempfile`
- `import warnings`
- `from collections import OrderedDict, UserDict, defaultdict`
- `from collections.abc import Callable, Iterable, MutableMapping`
- `from contextlib import AbstractContextManager, ExitStack, contextmanager`
- `from dataclasses import dataclass, fields, is_dataclass`
- `from enum import Enum`
- `from functools import partial, wraps`
- `from typing import Any, Optional, TypedDict`
- `import numpy`
- `from ..utils import logging`
- `from .import_utils import is_mlx_available, is_torch_available, is_torch_fx_proxy, requires`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`ModelOutput`**: A class implementing specific functionality
- **`ExplicitEnum`**: A class implementing specific functionality
- **`PaddingStrategy`**: A class implementing specific functionality
- **`TensorType`**: A class implementing specific functionality
- **`ContextManagers`**: A class implementing specific functionality
- **`TransformersKwargs`**: A class implementing specific functionality
- **`OutputRecorder`**: A class implementing specific functionality
- **`GeneralInterface`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`strtobool()`**: Function providing specific functionality
- **`infer_framework_from_repr()`**: Function providing specific functionality
- **`_get_frameworks_and_test_func()`**: Function providing specific functionality
- **`is_tensor()`**: Function providing specific functionality
- **`is_numpy_array()`**: Function providing specific functionality
- **`is_torch_tensor()`**: Function providing specific functionality
- **`is_torch_device()`**: Function providing specific functionality
- **`is_torch_dtype()`**: Function providing specific functionality
- **`_is_mlx()`**: Function providing specific functionality
- **`is_mlx_array()`**: Function providing specific functionality
- **`to_py_obj()`**: Function providing specific functionality
- **`to_numpy()`**: Function providing specific functionality
- **`safe_load_json_file()`**: Function providing specific functionality
- **`can_return_loss()`**: Function providing specific functionality
- **`find_labels()`**: Function providing specific functionality
- **`flatten_dict()`**: Function providing specific functionality
- **`working_or_temp_dir()`**: Function providing specific functionality
- **`transpose()`**: Function providing specific functionality
- **`reshape()`**: Function providing specific functionality
- **`squeeze()`**: Function providing specific functionality
- **`expand_dims()`**: Function providing specific functionality
- **`tensor_size()`**: Function providing specific functionality
- **`torch_int()`**: Function providing specific functionality
- **`torch_float()`**: Function providing specific functionality
- **`filter_out_non_signature_kwargs()`**: Function providing specific functionality
- **`is_timm_config_dict()`**: Function providing specific functionality
- **`is_timm_local_checkpoint()`**: Function providing specific functionality
- **`set_attribute_for_modules()`**: Function providing specific functionality
- **`del_attribute_from_modules()`**: Function providing specific functionality
- **`can_return_tuple()`**: Function providing specific functionality

*...and 1 more functions*

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.utils.generic import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/utils/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 1,026
- **File Size**: 38,242 bytes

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
4. Verify code coverage with: `pytest --cov=generic`

## Related Files

- See `src/transformers/utils/index.md` for an index of related files in this folder
- See `src/transformers/utils/doc.md` for folder-level documentation
- See `src/transformers/utils/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`generic.py_kw.md`](./generic.py_kw.md)
- **Original source**: `../../src/transformers/utils/generic.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
