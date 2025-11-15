# Keywords: set_cuda_devices_for_ci.py

**File**: `utils/set_cuda_devices_for_ci.py`
**Keywords extracted**: 8

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--test_folder...

[View in documentation](set_cuda_devices_for_ci.py_docs.md)

### `GitHub`

Occurrences: 1

Context: ...le script to set flexibly CUDA_VISIBLE_DEVICES in GitHub Actions CI workflow files."""  import argparse im...

[View in documentation](set_cuda_devices_for_ci.py_docs.md)

### `add_argument`

Occurrences: 1

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--test_folder",         type=str,      ...

[View in documentation](set_cuda_devices_for_ci.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...S in GitHub Actions CI workflow files."""  import argparse import os   if __name__ == "__main__":     parser...

[View in documentation](set_cuda_devices_for_ci.py_docs.md)

### `cuda_visible_devices`

Occurrences: 4

Context: ...  if args.test_folder == "models/cohere":         cuda_visible_devices = "0,1,2,3"     elif "CUDA_VISIBLE_DEVICES" in os...

[View in documentation](set_cuda_devices_for_ci.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ample, `models/cohere`.",     )     args = parser.parse_args()      # `test_eager_matches_sdpa_generate` for `...

[View in documentation](set_cuda_devices_for_ci.py_docs.md)

### `test_eager_matches_sdpa_generate`

Occurrences: 1

Context: ...`.",     )     args = parser.parse_args()      # `test_eager_matches_sdpa_generate` for `cohere` needs a lot of GPU memory!     # Th...

[View in documentation](set_cuda_devices_for_ci.py_docs.md)

### `test_folder`

Occurrences: 2

Context: ...umentParser()     parser.add_argument(         "--test_folder",         type=str,         default=None,        ...

[View in documentation](set_cuda_devices_for_ci.py_docs.md)

