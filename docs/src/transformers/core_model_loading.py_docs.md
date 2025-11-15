# Documentation for `src/transformers/core_model_loading.py`

## File Metadata

- **Full Path**: `src/transformers/core_model_loading.py`
- **File Size**: 25,021 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# coding=utf-8
# Copyright 2025 The HuggingFace Inc. team. All rights reserved.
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
"""Core helpers for loading model checkpoints."""

from __future__ import annotations

import itertools
import os
import re
from abc import abstractmethod
from collections import defaultdict
from collections.abc import MutableMapping, MutableSet, Sequence
from concurrent.futures import Future, ThreadPoolExecutor
from contextlib import contextmanager
from dataclasses import dataclass, field
from functools import partial
from typing import TYPE_CHECKING, Any, Optional, Union

import torch

from .integrations.tensor_parallel import ALL_PARALLEL_STYLES, DTensor, Replicate, TensorParallelLayer
from .utils import is_torch_greater_or_equal, logging


_torch_distributed_available = torch.distributed.is_available()
_is_dtensor_available = _torch_distributed_available and is_torch_greater_or_equal("2.5")
if _is_dtensor_available:
    from torch.distributed.tensor import DTensor

if TYPE_CHECKING:
    from .modeling_utils import PreTrainedModel
    from .quantizers import HfQuantizer


logger = logging.get_logger(__name__)

str_to_torch_dtype = {
    "BOOL": torch.bool,
    "U8": torch.uint8,
    "I8": torch.int8,
    "I16": torch.int16,
    "F16": torch.float16,
    "BF16": torch.bfloat16,
    "I32": torch.int32,
    "F32": torch.float32,
    "F64": torch.float64,
    "I64": torch.int64,
    "F8_E4M3": torch.float8_e4m3fn,
    "F8_E5M2": torch.float8_e5m2,
}


logger = logging.get_logger(__name__)


def _glob_to_regex_src(glob: str, *, digits_only: bool = True) -> str:
    """
    Convert a glob with '*' into a regex *source* string. We don't use `glob.translate`
    '*' matches (\\d+) if digits_only else (.+). Inner groups are non-capturing.
    """
    star = r"(\d+)" if digits_only else r"(.+)"
    return glob.replace(r"\*", star)


def build_glob_alt(
    globs: list[str],
) -> tuple[re.Pattern, dict[str, str]]:
    r"""
    Build one compiled regex alternation with a named group per glob. This allows to run a single
    re.match and get the correct group name to finally get which pattern matched.
    Returns (compiled_regex, name->glob map).

    Example:

    ```py
    >>> reg, map_ = build_glob_alt(["mlp.*.w1", "mlp.*.w2"])
    >>> print(reg)
    (re.compile(r'(?P<g0>.*mlp\.(\d+)\.w1)|(?P<g1>.*mlp\.(\d+)\.w2)', re.UNICODE),
    >>> print(map_)
    {'g0': 'mlp.*.w1', 'g1': 'mlp.*.w2'})
    >>> match_ = reg.match("model.layers.0.mlp.0.w1.weight")
    >>> print(match_.lastgroup)
    'g0'
    >>> print(map_[match_.lastgroup])
    mlp.*.w1
    ```
    """
    name_map: dict[str, str] = {}
    parts: list[str] = []

    for i, g in enumerate(globs):
        name = f"g{i}"
        name_map[name] = g
        pat_src = _glob_to_regex_src(g)
        prefix_src = ""
        if pat_src.startswith("*"):
            prefix_src = "."
        elif not pat_src.startswith(r"\^") and not pat_src.startswith(r".*"):
            prefix_src = ".*"

        parts.append(f"(?P<{name}>{prefix_src}{pat_src}.*)")

    alt_src = "|".join(parts).replace("\\^", "^").replace("\\.", r"\.")
    try:
        reg = re.compile(alt_src)
    except re.error as e:
        logger.error(f"Error compiling regex for alternation: {alt_src}")
        raise e

    return reg, name_map


def match_glob(key: str, alt: re.Pattern, name_map: dict[str, str]) -> Optional[str]:
    """
    Match the key against the alternation; return the original glob string that matched.
    """
    m = alt.match(key)
    if not m:
        return None
    return name_map.get(m.lastgroup)


class ConversionOps:
    """Base class for weight conversion operations."""

    # The inverse operation class, will be used when saving the checkpoint
    reverse_op: type[ConversionOps]

    @abstractmethod
    def convert(
        self, value: Union[dict[str, torch.Tensor], Sequence[torch.Tensor], torch.Tensor], *args, **kwargs
    ) -> torch.Tensor:
        raise NotImplementedError


class Chunk(ConversionOps):
    """Split a tensor along ``dim`` into equally sized chunks or using explicit ``sizes``."""

    reverse_op: type[ConversionOps]

    def __init__(self, dim: int = 0, chunks: Optional[int] = None, sizes: Optional[Sequence[int]] = None):
        if chunks is None and sizes is None:
            raise ValueError("`chunks` or `sizes` must be provided for Chunk operations.")
        if chunks is not None and chunks <= 0:
            raise ValueError("`chunks` must be a strictly positive integer.")
        self.dim = dim
        self.chunks = chunks
        self.sizes = list(sizes) if sizes is not None else None
        self.reverse_op = Concatenate

    def convert(self, value: torch.Tensor, *args, **kwargs) -> list[torch.Tensor]:
        # chunk requires a single tensor input
        if len(value) != 1 or len(value[0]) != 1:
            raise ValueError("Chunk operation requires a single tensor input.")
        return list(torch.chunk(value[0][0], self.chunks, dim=self.dim))


class Concatenate(ConversionOps):
    """Concatenate tensors along `dim` using a reusable buffer."""

    reverse_op: type[ConversionOps]

    def __init__(self, dim: int = 0):
        self.dim = dim
        self.reverse_op = Chunk

    @torch.no_grad
    def convert(self, value: Sequence[torch.Tensor], *args, **kwargs) -> torch.Tensor:
        if isinstance(value[0], list):
            value = [v[0] for v in value]
        tensors = value
        if not tensors:
            raise ValueError("Fuse requires at least one tensor to concatenate.")

        return torch.cat(tuple(tensors), dim=self.dim)


class MergeModulelist(Concatenate):
    """
    Merge a list of tensors into a single tensor along the first dimension.
    We explicitly define this because for EP or TP you want to make sure you know what you are doing!

    """

    def __init__(self, dim: int = 0):
        super().__init__(dim=dim)
        self.reverse_op = SplitModulelist

```

*Note: Showing first 200 lines of 617 total lines. See original file for complete content.*

## High-Level Overview

This file `core_model_loading.py` is located at `src/transformers` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `from __future__ import annotations`
- `import itertools`
- `import os`
- `import re`
- `from abc import abstractmethod`
- `from collections import defaultdict`
- `from collections.abc import MutableMapping, MutableSet, Sequence`
- `from concurrent.futures import Future, ThreadPoolExecutor`
- `from contextlib import contextmanager`
- `from dataclasses import dataclass, field`
- `from functools import partial`
- `from typing import TYPE_CHECKING, Any, Optional, Union`
- `import torch`
- `from .integrations.tensor_parallel import ALL_PARALLEL_STYLES, DTensor, Replicate, TensorParallelLayer`
- `from .utils import is_torch_greater_or_equal, logging`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`ConversionOps`**: A class implementing specific functionality
- **`Chunk`**: A class implementing specific functionality
- **`Concatenate`**: A class implementing specific functionality
- **`MergeModulelist`**: A class implementing specific functionality
- **`SplitModulelist`**: A class implementing specific functionality
- **`PermuteForRope`**: A class implementing specific functionality
- **`WeightConverter`**: A class implementing specific functionality
- **`ConversionEntry`**: A class implementing specific functionality
- **`SkipLayer`**: A class implementing specific functionality

### Functions Defined

This file defines the following functions:

- **`_glob_to_regex_src()`**: Function providing specific functionality
- **`build_glob_alt()`**: Function providing specific functionality
- **`match_glob()`**: Function providing specific functionality
- **`_materialize_copy()`**: Function providing specific functionality
- **`spawn_materialize()`**: Function providing specific functionality
- **`spawn_tp_materialize()`**: Function providing specific functionality
- **`dot_natural_key()`**: Function providing specific functionality
- **`log_to_misc()`**: Function providing specific functionality
- **`set_param_for_module()`**: Function providing specific functionality
- **`convert_and_load_state_dict_in_model()`**: Function providing specific functionality
- **`revert_weight_conversion()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.core_model_loading import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 617
- **File Size**: 25,021 bytes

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
4. Verify code coverage with: `pytest --cov=core_model_loading`

## Related Files

- See `src/transformers/index.md` for an index of related files in this folder
- See `src/transformers/doc.md` for folder-level documentation
- See `src/transformers/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`core_model_loading.py_kw.md`](./core_model_loading.py_kw.md)
- **Original source**: `../../src/transformers/core_model_loading.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
