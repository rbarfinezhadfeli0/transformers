# Documentation for `src/transformers/feature_extraction_utils.py`

## File Metadata

- **Full Path**: `src/transformers/feature_extraction_utils.py`
- **File Size**: 28,606 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# Copyright 2021 The HuggingFace Inc. team.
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
Feature extraction saving/loading class for common feature extractors.
"""

import copy
import json
import os
from collections import UserDict
from typing import TYPE_CHECKING, Any, Optional, TypeVar, Union

import numpy as np

from .dynamic_module_utils import custom_object_save
from .utils import (
    FEATURE_EXTRACTOR_NAME,
    PROCESSOR_NAME,
    PushToHubMixin,
    TensorType,
    copy_func,
    download_url,
    is_numpy_array,
    is_offline_mode,
    is_remote_url,
    is_torch_available,
    is_torch_device,
    is_torch_dtype,
    logging,
    requires_backends,
    safe_load_json_file,
)
from .utils.hub import cached_file


if TYPE_CHECKING:
    from .feature_extraction_sequence_utils import SequenceFeatureExtractor


logger = logging.get_logger(__name__)

PreTrainedFeatureExtractor = Union["SequenceFeatureExtractor"]

# type hinting: specifying the type of feature extractor class that inherits from FeatureExtractionMixin
SpecificFeatureExtractorType = TypeVar("SpecificFeatureExtractorType", bound="FeatureExtractionMixin")


class BatchFeature(UserDict):
    r"""
    Holds the output of the [`~SequenceFeatureExtractor.pad`] and feature extractor specific `__call__` methods.

    This class is derived from a python dictionary and can be used as a dictionary.

    Args:
        data (`dict`, *optional*):
            Dictionary of lists/arrays/tensors returned by the __call__/pad methods ('input_values', 'attention_mask',
            etc.).
        tensor_type (`Union[None, str, TensorType]`, *optional*):
            You can give a tensor_type here to convert the lists of integers in PyTorch/Numpy Tensors at
            initialization.
    """

    def __init__(self, data: Optional[dict[str, Any]] = None, tensor_type: Union[None, str, TensorType] = None):
        super().__init__(data)
        self.convert_to_tensors(tensor_type=tensor_type)

    def __getitem__(self, item: str) -> Any:
        """
        If the key is a string, returns the value of the dict associated to `key` ('input_values', 'attention_mask',
        etc.).
        """
        if isinstance(item, str):
            return self.data[item]
        else:
            raise KeyError("Indexing with integers is not available when using Python based feature extractors")

    def __getattr__(self, item: str):
        try:
            return self.data[item]
        except KeyError:
            raise AttributeError

    def __getstate__(self):
        return {"data": self.data}

    def __setstate__(self, state):
        if "data" in state:
            self.data = state["data"]

    def _get_is_as_tensor_fns(self, tensor_type: Optional[Union[str, TensorType]] = None):
        if tensor_type is None:
            return None, None

        # Convert to TensorType
        if not isinstance(tensor_type, TensorType):
            tensor_type = TensorType(tensor_type)

        if tensor_type == TensorType.PYTORCH:
            if not is_torch_available():
                raise ImportError("Unable to convert output to PyTorch tensors format, PyTorch is not installed.")
            import torch

            def as_tensor(value):
                if isinstance(value, (list, tuple)) and len(value) > 0:
                    if isinstance(value[0], np.ndarray):
                        value = np.array(value)
                    elif (
                        isinstance(value[0], (list, tuple))
                        and len(value[0]) > 0
                        and isinstance(value[0][0], np.ndarray)
                    ):
                        value = np.array(value)
                if isinstance(value, np.ndarray):
                    return torch.from_numpy(value)
                else:
                    return torch.tensor(value)

            is_tensor = torch.is_tensor
        else:

            def as_tensor(value, dtype=None):
                if isinstance(value, (list, tuple)) and isinstance(value[0], (list, tuple, np.ndarray)):
                    value_lens = [len(val) for val in value]
                    if len(set(value_lens)) > 1 and dtype is None:
                        # we have a ragged list so handle explicitly
                        value = as_tensor([np.asarray(val) for val in value], dtype=object)
                return np.asarray(value, dtype=dtype)

            is_tensor = is_numpy_array
        return is_tensor, as_tensor

    def convert_to_tensors(self, tensor_type: Optional[Union[str, TensorType]] = None):
        """
        Convert the inner content to tensors.

        Args:
            tensor_type (`str` or [`~utils.TensorType`], *optional*):
                The type of tensors to use. If `str`, should be one of the values of the enum [`~utils.TensorType`]. If
                `None`, no modification is done.
        """
        if tensor_type is None:
            return self

        is_tensor, as_tensor = self._get_is_as_tensor_fns(tensor_type)

        # Do the tensor conversion in batch
        for key, value in self.items():
            try:
                if not is_tensor(value):
                    tensor = as_tensor(value)

                    self[key] = tensor
            except:  # noqa E722
                if key == "overflowing_values":
                    raise ValueError("Unable to create tensor returning overflowing values of different lengths. ")
                raise ValueError(
                    "Unable to create tensor, you should probably activate padding "
                    "with 'padding=True' to have batched tensors with the same length."
                )

        return self

    def to(self, *args, **kwargs) -> "BatchFeature":
        """
        Send all values to device by calling `v.to(*args, **kwargs)` (PyTorch only). This should support casting in
        different `dtypes` and sending the `BatchFeature` to a different `device`.

        Args:
            args (`Tuple`):
                Will be passed to the `to(...)` function of the tensors.
            kwargs (`Dict`, *optional*):
                Will be passed to the `to(...)` function of the tensors.
                To enable asynchronous data transfer, set the `non_blocking` flag in `kwargs` (defaults to `False`).

        Returns:
            [`BatchFeature`]: The same instance after modification.
        """
        requires_backends(self, ["torch"])
        import torch

        device = kwargs.get("device")
        non_blocking = kwargs.get("non_blocking", False)
        # Check if the args are a device or a dtype
        if device is None and len(args) > 0:
            # device should be always the first argument
            arg = args[0]
            if is_torch_dtype(arg):
                # The first argument is a dtype
                pass
```

*Note: Showing first 200 lines of 643 total lines. See original file for complete content.*

## High-Level Overview

This file `feature_extraction_utils.py` is located at `src/transformers` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import copy`
- `import json`
- `import os`
- `from collections import UserDict`
- `from typing import TYPE_CHECKING, Any, Optional, TypeVar, Union`
- `import numpy`
- `from .dynamic_module_utils import custom_object_save`
- `from .utils import (`
- `from .utils.hub import cached_file`

These imports indicate dependencies on other modules and libraries.

### Classes Defined

This file defines the following classes:

- **`BatchFeature`**: A class implementing specific functionality
- **`FeatureExtractionMixin`**: A class implementing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from src.transformers.feature_extraction_utils import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `src/transformers/`

This location suggests it is part of the core library source code.

## Performance & Complexity

- **Lines of Code**: 643
- **File Size**: 28,606 bytes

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
4. Verify code coverage with: `pytest --cov=feature_extraction_utils`

## Related Files

- See `src/transformers/index.md` for an index of related files in this folder
- See `src/transformers/doc.md` for folder-level documentation
- See `src/transformers/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`feature_extraction_utils.py_kw.md`](./feature_extraction_utils.py_kw.md)
- **Original source**: `../../src/transformers/feature_extraction_utils.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
