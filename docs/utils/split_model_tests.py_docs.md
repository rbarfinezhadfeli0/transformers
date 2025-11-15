# Documentation for `utils/split_model_tests.py`

## File Metadata

- **Full Path**: `utils/split_model_tests.py`
- **File Size**: 3,202 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
# Copyright 2024 The HuggingFace Team. All rights reserved.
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
This script is used to get the list of folders under `tests/models` and split the list into `NUM_SLICES` splits.
The main use case is a GitHub Actions workflow file calling this script to get the (nested) list of folders allowing it
to split the list of jobs to run into multiple slices each containing a smaller number of jobs. This way, we can bypass
the maximum of 256 jobs in a matrix.

See the `setup` and `run_models_gpu` jobs defined in the workflow file `.github/workflows/self-scheduled.yml` for more
details.

Usage:

This script is required to be run under `tests` folder of `transformers` root directory.

Assume we are under `transformers` root directory:
```bash
cd tests
python ../utils/split_model_tests.py --num_splits 64
```
"""

import argparse
import ast
import os


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--subdirs",
        type=str,
        default="",
        help="the list of pre-computed model names (directory names under `tests/models`) or directory names under `tests` (except `models`).",
    )
    parser.add_argument(
        "--num_splits",
        type=int,
        default=1,
        help="the number of splits into which the (flat) list of folders will be split.",
    )
    args = parser.parse_args()

    tests = os.getcwd()
    model_tests = os.listdir(os.path.join(tests, "models"))
    d1 = sorted(filter(os.path.isdir, os.listdir(tests)))
    d2 = sorted(filter(os.path.isdir, [f"models/{x}" for x in model_tests]))
    d1.remove("models")
    d = d2 + d1

    if args.subdirs != "":
        model_tests = ast.literal_eval(args.subdirs)
        # We handle both cases with and without prefix because `push-important-models.yml` returns the list without
        # the prefix (i.e. `models`) but `utils/pr_slow_ci_models.py` (called by `self-comment-ci.yml`) returns the
        # list with the prefix (`models`) and some directory names under `tests`.
        d = []
        for x in model_tests:
            if os.path.isdir(x):
                d.append(x)
            if os.path.isdir(f"models/{x}"):
                d.append(f"models/{x}")
        d = sorted(d)

    num_jobs = len(d)
    num_jobs_per_splits = num_jobs // args.num_splits

    model_splits = []
    end = 0
    for idx in range(args.num_splits):
        start = end
        end = start + num_jobs_per_splits + (1 if idx < num_jobs % args.num_splits else 0)
        # Only add the slice if it is not an empty list
        if len(d[start:end]) > 0:
            model_splits.append(d[start:end])

    print(model_splits)

```

## High-Level Overview

This file `split_model_tests.py` is located at `utils` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import argparse`
- `import ast`
- `import os`

These imports indicate dependencies on other modules and libraries.

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from utils.split_model_tests import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `utils/`

This file is part of the overall project infrastructure.

## Performance & Complexity

- **Lines of Code**: 89
- **File Size**: 3,202 bytes

For Python files, performance characteristics depend on:
- Algorithm complexity in functions
- Data structure choices
- External library dependencies
- I/O operations

Review specific functions for detailed complexity analysis.

## Security & Safety Considerations

**Potential security considerations found:**

- Use of eval() - potential code injection risk

*Note: These are potential concerns that should be reviewed in context.*

## Alternatives & Variants

This Python implementation could potentially be rewritten using:
- Different algorithmic approaches for better performance
- Alternative libraries or frameworks
- Different design patterns (OOP, functional, etc.)
- Type hints and modern Python features for better maintainability

## Testing & Usage Notes

This file appears to be a test file. To run tests:

```bash
pytest utils/split_model_tests.py
```

## Related Files

- See `utils/index.md` for an index of related files in this folder
- See `utils/doc.md` for folder-level documentation
- See `utils/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`split_model_tests.py_kw.md`](./split_model_tests.py_kw.md)
- **Original source**: `../../utils/split_model_tests.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
