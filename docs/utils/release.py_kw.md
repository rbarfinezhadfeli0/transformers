# Keywords: release.py

**File**: `utils/release.py`
**Keywords extracted**: 35

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--post_release", actio...

[View in documentation](release.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](release.py_docs.md)

### `Path`

Occurrences: 4

Context: ... argparse import os import re from pathlib import Path  import packaging.version   # All paths are defin...

[View in documentation](release.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ... and default_version.is_devrelease:         raise ValueError("Can't create a patch version from the dev branch...

[View in documentation](release.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--post_release", action="store_true", help="Whet...

[View in documentation](release.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ease ```  or use `make post-release`. """  import argparse import os import re from pathlib import Path  imp...

[View in documentation](release.py_docs.md)

### `base_version`

Occurrences: 2

Context: ...elease:         default_version = default_version.base_version     elif patch:         default_version = f"{defa...

[View in documentation](release.py_docs.md)

### `check_min_version`

Occurrences: 2

Context: ...PLACE_PATTERNS = {     "examples": (re.compile(r'^check_min_version\("[^"]+"\)\s*$', re.MULTILINE), 'check_min_versio...

[View in documentation](release.py_docs.md)

### `conversion_script`

Occurrences: 2

Context: ... """     model_dir = Path(PATH_TO_MODELS)     for conversion_script in list(model_dir.glob("**/convert*.py")):       ...

[View in documentation](release.py_docs.md)

### `current_version`

Occurrences: 5

Context: ..."""     # First let's get the current version     current_version = get_version()     dev_version = f"{current_vers...

[View in documentation](release.py_docs.md)

### `default_version`

Occurrences: 16

Context: ...S["init"], "r") as f:         code = f.read()     default_version = REPLACE_PATTERNS["init"][0].search(code).groups...

[View in documentation](release.py_docs.md)

### `dev_version`

Occurrences: 3

Context: ...t version     current_version = get_version()     dev_version = f"{current_version.major}.{current_version.mino...

[View in documentation](release.py_docs.md)

### `file_type`

Occurrences: 5

Context: ... update_version_in_file(fname: str, version: str, file_type: str):     """     Update the version of Transfor...

[View in documentation](release.py_docs.md)

### `get_version`

Occurrences: 3

Context: ...LS) / "modular_model_detector.py").unlink()   def get_version() -> packaging.version.Version:     """     Reads...

[View in documentation](release.py_docs.md)

### `global_version_update`

Occurrences: 3

Context: ...der, fname), version, file_type="examples")   def global_version_update(version: str, patch: bool = False):     """     U...

[View in documentation](release.py_docs.md)

### `is_devrelease`

Occurrences: 2

Context: ... = get_version()     if patch and default_version.is_devrelease:         raise ValueError("Can't create a patch v...

[View in documentation](release.py_docs.md)

### `model_dir`

Occurrences: 2

Context: ... users with strict security policies.     """     model_dir = Path(PATH_TO_MODELS)     for conversion_script ...

[View in documentation](release.py_docs.md)

### `modular_model_detector`

Occurrences: 1

Context: ...rity reasons.     """     (Path(PATH_TO_UTILS) / "modular_model_detector.py").unlink()   def get_version() -> packaging.ve...

[View in documentation](release.py_docs.md)

### `older`

Occurrences: 1

Context: ..."     Delete the scripts that convert models from older, unsupported formats. We don't want to include th...

[View in documentation](release.py_docs.md)

### `packaging.version`

Occurrences: 3

Context: ...ort os import re from pathlib import Path  import packaging.version   # All paths are defined with the intent that th...

[View in documentation](release.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... not this is a patch release.")     args = parser.parse_args()     if not args.post_release:         pre_relea...

[View in documentation](release.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...e`. """  import argparse import os import re from pathlib import Path  import packaging.version   # All pat...

[View in documentation](release.py_docs.md)

### `post_release`

Occurrences: 3

Context: ...he main branch with:  ```bash python release.py --post_release ```  or use `make post-release`. """  import argp...

[View in documentation](release.py_docs.md)

### `post_release_work`

Occurrences: 2

Context: ...rsion_scripts()     remove_internal_utils()   def post_release_work():     """     Do all the necessary post-release ...

[View in documentation](release.py_docs.md)

### `pre_release_work`

Occurrences: 2

Context: ...rn packaging.version.parse(default_version)   def pre_release_work(patch: bool = False):     """     Do all the nece...

[View in documentation](release.py_docs.md)

### `re_pattern`

Occurrences: 2

Context: ..., newline="\n") as f:         code = f.read()     re_pattern, replace = REPLACE_PATTERNS[file_type]     replac...

[View in documentation](release.py_docs.md)

### `read_text`

Occurrences: 1

Context: ...       if UV_SCRIPT_MARKER in Path(folder, fname).read_text():                     # Update the dependencies ...

[View in documentation](release.py_docs.md)

### `remove_conversion_scripts`

Occurrences: 2

Context: ...e_version_in_examples(version, patch=patch)   def remove_conversion_scripts():     """     Delete the scripts that convert mo...

[View in documentation](release.py_docs.md)

### `remove_internal_utils`

Occurrences: 2

Context: ...*.py")):         conversion_script.unlink()   def remove_internal_utils():     """     Delete internal utils that should ...

[View in documentation](release.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...    parser.add_argument("--post_release", action="store_true", help="Whether this is pre or post release.")   ...

[View in documentation](release.py_docs.md)

### `update_version_in_examples`

Occurrences: 2

Context: ..., newline="\n") as f:         f.write(code)   def update_version_in_examples(version: str, patch: bool = False):     """     U...

[View in documentation](release.py_docs.md)

### `update_version_in_file`

Occurrences: 4

Context: ...EADME.md" UV_SCRIPT_MARKER = "# /// script"   def update_version_in_file(fname: str, version: str, file_type: str):     ""...

[View in documentation](release.py_docs.md)

### `uv_script_dev`

Occurrences: 2

Context: ...#     "transformers\g<1>==VERSION",',     ),     "uv_script_dev": (         re.compile(r'^#     "transformers(\[....

[View in documentation](release.py_docs.md)

### `uv_script_file_type`

Occurrences: 2

Context: ...he dependencies in UV scripts                     uv_script_file_type = "uv_script_dev" if ".dev" in version else "uv_s...

[View in documentation](release.py_docs.md)

### `uv_script_release`

Occurrences: 2

Context: ...,', re.MULTILINE), r'\1version="VERSION",'),     "uv_script_release": (         re.compile(r'^#     "transformers(\[....

[View in documentation](release.py_docs.md)

