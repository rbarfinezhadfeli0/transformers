# Keywords: setup.py

**File**: `setup.py`
**Keywords extracted**: 54

---

## Keyword Index

### `AllenNLP`

Occurrences: 1

Context: ...ns under the License.  """ Simple check list from AllenNLP repo: https://github.com/allenai/allennlp/blob/ma...

[View in documentation](setup.py_docs.md)

### `Command`

Occurrences: 2

Context: ... from pathlib import Path  from setuptools import Command, find_packages, setup   # Remove stale transforme...

[View in documentation](setup.py_docs.md)

### `DepsTableUpdateCommand`

Occurrences: 2

Context: ...):     return [deps[pkg] for pkg in pkgs]   class DepsTableUpdateCommand(Command):     """     A custom distutils command ...

[View in documentation](setup.py_docs.md)

### `GitPython`

Occurrences: 3

Context: ... "filelock",     "ftfy",     "fugashi>=1.0",     "GitPython<3.1.19",     "hf-doc-builder>=0.3.0",     "hf_xet...

[View in documentation](setup.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](setup.py_docs.md)

### `OpenTelemetry`

Occurrences: 1

Context: ...["benchmark"] = deps_list("optimum-benchmark")  # OpenTelemetry dependencies for metrics collection in continuous...

[View in documentation](setup.py_docs.md)

### `Path`

Occurrences: 2

Context: ... """  import re import shutil from pathlib import Path  from setuptools import Command, find_packages, s...

[View in documentation](setup.py_docs.md)

### `PyPA`

Occurrences: 1

Context: ...numpy"],     deps["packaging"],  # utilities from PyPA to e.g., compare versions     deps["pyyaml"],  # ...

[View in documentation](setup.py_docs.md)

### `RELEASE.md`

Occurrences: 1

Context: ...ad dist/* -r pypi  9. Copy the release notes from RELEASE.md to the tag in github once everything is looking h...

[View in documentation](setup.py_docs.md)

### `author_email`

Occurrences: 1

Context: ...ggingface/transformers/graphs/contributors)",     author_email="transformers@huggingface.co",     description="T...

[View in documentation](setup.py_docs.md)

### `chat_template`

Occurrences: 2

Context: ...n"] = deps_list("mistral-common[opencv]") extras["chat_template"] = deps_list("jinja2", "jmespath") extras["testi...

[View in documentation](setup.py_docs.md)

### `check_build`

Occurrences: 1

Context: ...n -c "from transformers import *"    python utils/check_build.py --check_lib     If making a patch release, dou...

[View in documentation](setup.py_docs.md)

### `check_lib`

Occurrences: 1

Context: ...ormers import *"    python utils/check_build.py --check_lib     If making a patch release, double check the b...

[View in documentation](setup.py_docs.md)

### `console_scripts`

Occurrences: 1

Context: ...se,     extras_require=extras,     entry_points={"console_scripts": ["transformers=transformers.cli.transformers:ma...

[View in documentation](setup.py_docs.md)

### `dependency_versions_check`

Occurrences: 1

Context: ...lowing list, make sure to update src/transformers/dependency_versions_check.py install_requires = [     deps["filelock"],  # ...

[View in documentation](setup.py_docs.md)

### `dependency_versions_table`

Occurrences: 6

Context: ...ake deps_table_update` to update src/transformers/dependency_versions_table.py _deps = [     "Pillow>=10.0.1,<=15.0",     "ac...

[View in documentation](setup.py_docs.md)

### `deps`

Occurrences: 19

Context: ...f the values are versioned whereas others aren't. deps = {b: a for a, b in (re.findall(r"^(([^!=<>~ ]+)(...

[View in documentation](setup.py_docs.md)

### `deps_list`

Occurrences: 43

Context: ... in sys.argv[1:]]))' tokenizers datasets) #   def deps_list(*pkgs):     return [deps[pkg] for pkg in pkgs]   ...

[View in documentation](setup.py_docs.md)

### `deps_table_update`

Occurrences: 4

Context: ...equirements if any # 2. once modified, run: `make deps_table_update` to update src/transformers/dependency_versions_t...

[View in documentation](setup.py_docs.md)

### `entry_points`

Occurrences: 1

Context: ...   zip_safe=False,     extras_require=extras,     entry_points={"console_scripts": ["transformers=transformers.c...

[View in documentation](setup.py_docs.md)

### `extras_require`

Occurrences: 1

Context: ..."**/*.pyx", "py.typed"]},     zip_safe=False,     extras_require=extras,     entry_points={"console_scripts": ["tr...

[View in documentation](setup.py_docs.md)

### `finalize_options`

Occurrences: 1

Context: ...f initialize_options(self):         pass      def finalize_options(self):         pass      def run(self):         e...

[View in documentation](setup.py_docs.md)

### `find_packages`

Occurrences: 2

Context: ...hlib import Path  from setuptools import Command, find_packages, setup   # Remove stale transformers.egg-info dir...

[View in documentation](setup.py_docs.md)

### `hf_xet`

Occurrences: 3

Context: ...Python<3.1.19",     "hf-doc-builder>=0.3.0",     "hf_xet",     "huggingface-hub>=1.0.0,<2.0",     "importl...

[View in documentation](setup.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...I utilities. In practice, already a dependency of huggingface_hub     deps["safetensors"],     deps["tqdm"],  # pro...

[View in documentation](setup.py_docs.md)

### `importlib_metadata`

Occurrences: 2

Context: ..."hf_xet",     "huggingface-hub>=1.0.0,<2.0",     "importlib_metadata",     "ipadic>=1.0.0,<2.0",     "jinja2>=3.1.0", ...

[View in documentation](setup.py_docs.md)

### `include_package_data`

Occurrences: 1

Context: ...": "src"},     packages=find_packages("src"),     include_package_data=True,     package_data={"": ["**/*.cu", "**/*.cpp...

[View in documentation](setup.py_docs.md)

### `initialize_options`

Occurrences: 1

Context: ...rs/dependency_versions_table.py"),     ]      def initialize_options(self):         pass      def finalize_options(sel...

[View in documentation](setup.py_docs.md)

### `install_requires`

Occurrences: 3

Context: ...ate src/transformers/dependency_versions_check.py install_requires = [     deps["filelock"],  # filesystem locks, e....

[View in documentation](setup.py_docs.md)

### `installing`

Occurrences: 1

Context: ...\n"         "but it may prevent transformers from installing in editable mode.\n\n"         "This directory is...

[View in documentation](setup.py_docs.md)

### `long_description`

Occurrences: 1

Context: ...al models, for both inference and training.",     long_description=open("README.md", "r", encoding="utf-8").read(), ...

[View in documentation](setup.py_docs.md)

### `long_description_content_type`

Occurrences: 1

Context: ...n("README.md", "r", encoding="utf-8").read(),     long_description_content_type="text/markdown",     keywords="machine-learning n...

[View in documentation](setup.py_docs.md)

### `package_data`

Occurrences: 1

Context: ...ckages("src"),     include_package_data=True,     package_data={"": ["**/*.cu", "**/*.cpp", "**/*.cuh", "**/*.h"...

[View in documentation](setup.py_docs.md)

### `package_dir`

Occurrences: 1

Context: ...https://github.com/huggingface/transformers",     package_dir={"": "src"},     packages=find_packages("src"),  ...

[View in documentation](setup.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...ing hunky-dory. """  import re import shutil from pathlib import Path  from setuptools import Command, find...

[View in documentation](setup.py_docs.md)

### `pipeline`

Occurrences: 2

Context: ... commands:    python -c "from transformers import pipeline; classifier = pipeline('text-classification'); pr...

[View in documentation](setup.py_docs.md)

### `python_requires`

Occurrences: 1

Context: ...ormers=transformers.cli.transformers:main"]},     python_requires=">=3.10.0",     install_requires=list(install_req...

[View in documentation](setup.py_docs.md)

### `run_translation`

Occurrences: 2

Context: ... in the     # `Trainer` tests (see references to `run_translation.py`).     "sacrebleu>=1.4.12,<2.0.0",     "sacrem...

[View in documentation](setup.py_docs.md)

### `setuptools`

Occurrences: 1

Context: ...t re import shutil from pathlib import Path  from setuptools import Command, find_packages, setup   # Remove s...

[View in documentation](setup.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...hing is looking hunky-dory. """  import re import shutil from pathlib import Path  from setuptools import ...

[View in documentation](setup.py_docs.md)

### `stale_egg_info`

Occurrences: 4

Context: ... to avoid https://github.com/pypa/pip/issues/5466 stale_egg_info = Path(__file__).parent / "transformers.egg-info"...

[View in documentation](setup.py_docs.md)

### `sudachidict_core`

Occurrences: 2

Context: ...2",     "starlette",     "sudachipy>=0.6.6",     "sudachidict_core>=20220729",     "tensorboard",     "timeout-decor...

[View in documentation](setup.py_docs.md)

### `tests_custom_tokenizers`

Occurrences: 1

Context: ...ras["tests_examples_torch"] = deps_list() extras["tests_custom_tokenizers"] = deps_list() extras["tests_exotic_models"] = d...

[View in documentation](setup.py_docs.md)

### `tests_examples_torch`

Occurrences: 1

Context: ...as["tests_pipelines_torch"] = deps_list() extras["tests_examples_torch"] = deps_list() extras["tests_custom_tokenizers"]...

[View in documentation](setup.py_docs.md)

### `tests_exotic_models`

Occurrences: 1

Context: ...["tests_custom_tokenizers"] = deps_list() extras["tests_exotic_models"] = deps_list() extras["consistency"] = deps_list...

[View in documentation](setup.py_docs.md)

### `tests_hub`

Occurrences: 1

Context: ...}, )  extras["tests_torch"] = deps_list() extras["tests_hub"] = deps_list() extras["tests_pipelines_torch"] =...

[View in documentation](setup.py_docs.md)

### `tests_pipelines_torch`

Occurrences: 1

Context: ..._list() extras["tests_hub"] = deps_list() extras["tests_pipelines_torch"] = deps_list() extras["tests_examples_torch"] = ...

[View in documentation](setup.py_docs.md)

### `tests_torch`

Occurrences: 1

Context: ...able_update": DepsTableUpdateCommand}, )  extras["tests_torch"] = deps_list() extras["tests_hub"] = deps_list()...

[View in documentation](setup.py_docs.md)

### `this`

Occurrences: 9

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](setup.py_docs.md)

### `transformers`

Occurrences: 23

Context: ...:    pip install -i https://test.pypi.org/simple/ transformers     Check you can run the following commands:    ...

[View in documentation](setup.py_docs.md)

### `transformers.dependency_versions_table`

Occurrences: 2

Context: ...o so easily with: # # python -c 'import sys; from transformers.dependency_versions_table import deps; \ # print(" ".join([ deps[x] for x i...

[View in documentation](setup.py_docs.md)

### `unidic_lite`

Occurrences: 2

Context: ....27",     "typer-slim",     "unidic>=1.0.2",     "unidic_lite>=1.0.7",     "urllib3<2.0.0",     "uvicorn",     ...

[View in documentation](setup.py_docs.md)

### `user_options`

Occurrences: 1

Context: ...escription = "build runtime dependency table"     user_options = [         # format: (long option, short option,...

[View in documentation](setup.py_docs.md)

### `zip_safe`

Occurrences: 1

Context: ...*/*.cuh", "**/*.h", "**/*.pyx", "py.typed"]},     zip_safe=False,     extras_require=extras,     entry_point...

[View in documentation](setup.py_docs.md)

