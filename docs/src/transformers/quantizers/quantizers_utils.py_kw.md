# Keywords: quantizers_utils.py

**File**: `src/transformers/quantizers/quantizers_utils.py`
**Keywords extracted**: 6

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2024 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](quantizers_utils.py_docs.md)

### `get_module_from_name`

Occurrences: 1

Context: ...s under the License. from typing import Any   def get_module_from_name(module, tensor_name: str) -> tuple[Any, str]:    ...

[View in documentation](quantizers_utils.py_docs.md)

### `get_submodule`

Occurrences: 1

Context: ...ensor_name.rsplit(".", 1)         module = module.get_submodule(module_name)     return module, tensor_name ...

[View in documentation](quantizers_utils.py_docs.md)

### `module_name`

Occurrences: 2

Context: ...ple[Any, str]:     if "." in tensor_name:         module_name, tensor_name = tensor_name.rsplit(".", 1)        ...

[View in documentation](quantizers_utils.py_docs.md)

### `tensor_name`

Occurrences: 5

Context: ...ing import Any   def get_module_from_name(module, tensor_name: str) -> tuple[Any, str]:     if "." in tensor_na...

[View in documentation](quantizers_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Any   def get_module_from_name(module, ten...

[View in documentation](quantizers_utils.py_docs.md)

