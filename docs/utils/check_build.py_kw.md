# Keywords: check_build.py

**File**: `utils/check_build.py`
**Keywords extracted**: 20

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--check_lib", action="...

[View in documentation](check_build.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](check_build.py_docs.md)

### `Path`

Occurrences: 3

Context: ...ort argparse import importlib from pathlib import Path   # Test all the extensions added in the setup FI...

[View in documentation](check_build.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...les_are_present(transformers_path):         raise ValueError("The built release does not contain the custom fi...

[View in documentation](check_build.py_docs.md)

### `add_argument`

Occurrences: 1

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--check_lib", action="store_true", help="Whether...

[View in documentation](check_build.py_docs.md)

### `algos_graphormer`

Occurrences: 1

Context: ...    "kernels/__init__.py",     "models/graphormer/algos_graphormer.pyx", ]   def test_custom_files_are_present(trans...

[View in documentation](check_build.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...sions and # limitations under the License. import argparse import importlib from pathlib import Path   # Tes...

[View in documentation](check_build.py_docs.md)

### `check_lib`

Occurrences: 2

Context: ...parse.ArgumentParser()     parser.add_argument("--check_lib", action="store_true", help="Whether to check the...

[View in documentation](check_build.py_docs.md)

### `falcon_mamba`

Occurrences: 2

Context: ....cu",     "kernels/rwkv/wkv_op.cpp",     "kernels/falcon_mamba/selective_scan_with_ln_interface.py",     "kernel...

[View in documentation](check_build.py_docs.md)

### `import_module`

Occurrences: 1

Context: ...heck_lib:         transformers_module = importlib.import_module("transformers")         transformers_path = Path(...

[View in documentation](check_build.py_docs.md)

### `importlib`

Occurrences: 2

Context: ...tations under the License. import argparse import importlib from pathlib import Path   # Test all the extensi...

[View in documentation](check_build.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... build or the actual package.")     args = parser.parse_args()     if args.check_lib:         transformers_mod...

[View in documentation](check_build.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...he License. import argparse import importlib from pathlib import Path   # Test all the extensions added in ...

[View in documentation](check_build.py_docs.md)

### `selective_scan_with_ln_interface`

Occurrences: 1

Context: ...rnels/rwkv/wkv_op.cpp",     "kernels/falcon_mamba/selective_scan_with_ln_interface.py",     "kernels/falcon_mamba/__init__.py",     ...

[View in documentation](check_build.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...()     parser.add_argument("--check_lib", action="store_true", help="Whether to check the build or the actual ...

[View in documentation](check_build.py_docs.md)

### `test_custom_files_are_present`

Occurrences: 2

Context: ..."models/graphormer/algos_graphormer.pyx", ]   def test_custom_files_are_present(transformers_path):     # Test all the extensions...

[View in documentation](check_build.py_docs.md)

### `transformers_module`

Occurrences: 2

Context: ...arser.parse_args()     if args.check_lib:         transformers_module = importlib.import_module("transformers")        ...

[View in documentation](check_build.py_docs.md)

### `transformers_path`

Occurrences: 5

Context: ...ormer.pyx", ]   def test_custom_files_are_present(transformers_path):     # Test all the extensions added in the setu...

[View in documentation](check_build.py_docs.md)

### `wkv_cuda`

Occurrences: 1

Context: ... in the setup FILES_TO_FIND = [     "kernels/rwkv/wkv_cuda.cu",     "kernels/rwkv/wkv_op.cpp",     "kernels/...

[View in documentation](check_build.py_docs.md)

### `wkv_op`

Occurrences: 1

Context: ...    "kernels/rwkv/wkv_cuda.cu",     "kernels/rwkv/wkv_op.cpp",     "kernels/falcon_mamba/selective_scan_wi...

[View in documentation](check_build.py_docs.md)

