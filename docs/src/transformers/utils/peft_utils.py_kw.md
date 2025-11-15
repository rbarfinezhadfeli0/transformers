# Keywords: peft_utils.py

**File**: `src/transformers/utils/peft_utils.py`
**Keywords extracted**: 25

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](peft_utils.py_docs.md)

### `PathLike`

Occurrences: 2

Context: ..._file(     model_id: str,     cache_dir: str | os.PathLike | None = None,     force_download: bool = False, ...

[View in documentation](peft_utils.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ..."""     if not is_peft_available():         raise ValueError("PEFT is not installed. Please install it with `p...

[View in documentation](peft_utils.py_docs.md)

### `adapter_cached_filename`

Occurrences: 4

Context: ...        specify the folder name here.     """     adapter_cached_filename = None     if model_id is None:         return No...

[View in documentation](peft_utils.py_docs.md)

### `adapter_config`

Occurrences: 1

Context: ...import is_peft_available   ADAPTER_CONFIG_NAME = "adapter_config.json" ADAPTER_WEIGHTS_NAME = "adapter_model.bin" ...

[View in documentation](peft_utils.py_docs.md)

### `adapter_model`

Occurrences: 2

Context: ...E = "adapter_config.json" ADAPTER_WEIGHTS_NAME = "adapter_model.bin" ADAPTER_SAFE_WEIGHTS_NAME = "adapter_model.s...

[View in documentation](peft_utils.py_docs.md)

### `cache_dir`

Occurrences: 4

Context: ... find_adapter_config_file(     model_id: str,     cache_dir: str | os.PathLike | None = None,     force_downl...

[View in documentation](peft_utils.py_docs.md)

### `cached_file`

Occurrences: 2

Context: ...  from packaging import version  from .hub import cached_file from .import_utils import is_peft_available   ADA...

[View in documentation](peft_utils.py_docs.md)

### `check_peft_version`

Occurrences: 1

Context: ...      )      return adapter_cached_filename   def check_peft_version(min_version: str) -> None:     r"""     Checks if...

[View in documentation](peft_utils.py_docs.md)

### `find_adapter_config_file`

Occurrences: 1

Context: ..._WEIGHTS_NAME = "adapter_model.safetensors"   def find_adapter_config_file(     model_id: str,     cache_dir: str | os.PathL...

[View in documentation](peft_utils.py_docs.md)

### `force_download`

Occurrences: 4

Context: ...  cache_dir: str | os.PathLike | None = None,     force_download: bool = False,     proxies: dict[str, str] | None...

[View in documentation](peft_utils.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...mport version  from .hub import cached_file from .import_utils import is_peft_available   ADAPTER_CONFIG_NAME = ...

[View in documentation](peft_utils.py_docs.md)

### `importlib`

Occurrences: 2

Context: ...sions and # limitations under the License. import importlib import os  from packaging import version  from .h...

[View in documentation](peft_utils.py_docs.md)

### `is_peft_available`

Occurrences: 2

Context: ....hub import cached_file from .import_utils import is_peft_available   ADAPTER_CONFIG_NAME = "adapter_config.json" ADA...

[View in documentation](peft_utils.py_docs.md)

### `is_peft_version_compatible`

Occurrences: 2

Context: ... Please install it with `pip install peft`")      is_peft_version_compatible = version.parse(importlib.metadata.version("peft"...

[View in documentation](peft_utils.py_docs.md)

### `list_remote_files`

Occurrences: 2

Context: ...rn None     elif os.path.isdir(model_id):         list_remote_files = os.listdir(model_id)         if ADAPTER_CONFIG_...

[View in documentation](peft_utils.py_docs.md)

### `local`

Occurrences: 2

Context: ...ntifier of the model to look for, can be either a local path or an id to the repository on the Hub.      ...

[View in documentation](peft_utils.py_docs.md)

### `local_files_only`

Occurrences: 4

Context: ...None = None,     revision: str | None = None,     local_files_only: bool = False,     subfolder: str = "",     _comm...

[View in documentation](peft_utils.py_docs.md)

### `min_version`

Occurrences: 3

Context: ... adapter_cached_filename   def check_peft_version(min_version: str) -> None:     r"""     Checks if the version...

[View in documentation](peft_utils.py_docs.md)

### `model_id`

Occurrences: 7

Context: ....safetensors"   def find_adapter_config_file(     model_id: str,     cache_dir: str | os.PathLike | None = N...

[View in documentation](peft_utils.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...der the License. import importlib import os  from packaging import version  from .hub import cached_file from...

[View in documentation](peft_utils.py_docs.md)

### `pr_number`

Occurrences: 1

Context: ...made on the Hub, you can pass `revision="refs/pr/<pr_number>".              </Tip>          local_files_only ...

[View in documentation](peft_utils.py_docs.md)

### `version`

Occurrences: 10

Context: ...import importlib import os  from packaging import version  from .hub import cached_file from .import_utils ...

[View in documentation](peft_utils.py_docs.md)

