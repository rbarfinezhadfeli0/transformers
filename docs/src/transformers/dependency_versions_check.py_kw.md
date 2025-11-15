# Keywords: dependency_versions_check.py

**File**: `src/transformers/dependency_versions_check.py`
**Keywords extracted**: 16

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](dependency_versions_check.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...te is hard dep of             # Transformers with PyTorch             if not is_accelerate_available():    ...

[View in documentation](dependency_versions_check.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...e_version_core(deps[pkg])     else:         raise ValueError(f"can't find {pkg} in {deps.keys()}, check depend...

[View in documentation](dependency_versions_check.py_docs.md)

### `dep_version_check`

Occurrences: 1

Context: ...ys()}, check dependency_versions_table.py")   def dep_version_check(pkg, hint=None):     require_version(deps[pkg], h...

[View in documentation](dependency_versions_check.py_docs.md)

### `dependency_versions_table`

Occurrences: 2

Context: ...sions and # limitations under the License.  from .dependency_versions_table import deps from .utils.versions import require_v...

[View in documentation](dependency_versions_check.py_docs.md)

### `deps`

Occurrences: 5

Context: ... License.  from .dependency_versions_table import deps from .utils.versions import require_version, requ...

[View in documentation](dependency_versions_check.py_docs.md)

### `install_requires`

Occurrences: 1

Context: ...check at run time # (usually the ones defined in `install_requires` in setup.py) # # order specific notes: # - tqdm ...

[View in documentation](dependency_versions_check.py_docs.md)

### `is_accelerate_available`

Occurrences: 2

Context: ...qdm check may fail             from .utils import is_accelerate_available              # Maybe switch to is_torch_available...

[View in documentation](dependency_versions_check.py_docs.md)

### `is_tokenizers_available`

Occurrences: 2

Context: ...qdm check may fail             from .utils import is_tokenizers_available              if not is_tokenizers_available():   ...

[View in documentation](dependency_versions_check.py_docs.md)

### `is_torch_available`

Occurrences: 1

Context: ...celerate_available              # Maybe switch to is_torch_available in the future here so that Accelerate is hard dep...

[View in documentation](dependency_versions_check.py_docs.md)

### `pkgs_to_check_at_runtime`

Occurrences: 2

Context: ...otes: # - tqdm must be checked before tokenizers  pkgs_to_check_at_runtime = [     "python",     "tqdm",     "regex",     "r...

[View in documentation](dependency_versions_check.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...ons_table import deps from .utils.versions import require_version, require_version_core   # define which module ver...

[View in documentation](dependency_versions_check.py_docs.md)

### `require_version_core`

Occurrences: 2

Context: ...deps from .utils.versions import require_version, require_version_core   # define which module versions we always want t...

[View in documentation](dependency_versions_check.py_docs.md)

