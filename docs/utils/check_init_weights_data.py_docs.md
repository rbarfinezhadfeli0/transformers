# Documentation for `utils/check_init_weights_data.py`

## File Metadata

- **Full Path**: `utils/check_init_weights_data.py`
- **File Size**: 3,583 bytes
- **File Type**: .py
- **Purpose**: Source file in the Hugging Face Transformers repository

## Original Source

```py
#!/usr/bin/env python
# coding=utf-8
# Copyright 2024 The HuggingFace Inc. team.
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
Utility that ensures `_init_weights(self, module)` implementations do not use `.data`.

Direct `.data` access breaks the lazy-initialization safeguards handled by `HFParameter`, so the library forbids it.
"""

import ast
import sys
from pathlib import Path


MODELING_ROOT = Path("src/transformers/models")
MODELING_PATTERNS = ("modeling_*.py", "modular_*.py")


def iter_modeling_files():
    for pattern in MODELING_PATTERNS:
        yield from MODELING_ROOT.rglob(pattern)


def full_name(node):
    """
    Return full dotted name from an Attribute or Name node.
    """
    if isinstance(node, ast.Name):
        return node.id
    elif isinstance(node, ast.Attribute):
        return full_name(node.value) + "." + node.attr
    else:
        raise ValueError("Not a Name or Attribute node")


def function_has_forbidden_usage(fn: ast.FunctionDef) -> int | None:
    """
    Returns the first offending line number if we detect an in-place operation on a module's weight, otherwise `None`.
    """

    args = fn.args.args
    if len(args) < 2 or getattr(args[0], "arg", None) != "self" or getattr(args[1], "arg", None) != "module":
        return None

    for node in ast.walk(fn):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            is_inplace_ops = node.func.attr.endswith("_")
            # We allow in-place ops on tensors that are not part of the module itself (see e.g. modeling_qwen3_next.py L997)
            is_on_module_weight = isinstance(node.func.value, (ast.Name, ast.Attribute)) and "module." in full_name(
                node.func.value
            )
            if is_inplace_ops and is_on_module_weight:
                return node.lineno

    return None


def main() -> int:
    violations: list[str] = []

    for file_path in iter_modeling_files():
        try:
            text = file_path.read_text(encoding="utf-8")
            tree = ast.parse(text, filename=str(file_path))
        except Exception as exc:
            violations.append(f"{file_path}: failed to parse ({exc}).")
            continue

        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef) and node.name == "_init_weights":
                offending_line = function_has_forbidden_usage(node)
                if offending_line is not None:
                    violations.append(
                        f"{file_path}:{offending_line}: `_init_weights(self, module)` uses an in-place operation on a "
                        "module's weight. Please use the `init` functions primitives instead, usually imported as "
                        "`from ... import initialization as init`."
                    )
                    break

    if violations:
        print("Found forbidden usage inside `_init_weights(self, module)`:\n", file=sys.stderr)
        print("\n".join(violations), file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())

```

## High-Level Overview

This file `check_init_weights_data.py` is located at `utils` in the Hugging Face Transformers repository.

**File Type**: Python source code

This Python module is part of the Transformers library, which provides state-of-the-art machine learning models
for natural language processing, computer vision, audio processing, and multimodal tasks.

## Detailed Walkthrough

### Imports and Dependencies

The file imports the following modules:

- `import ast`
- `import sys`
- `from pathlib import Path`

These imports indicate dependencies on other modules and libraries.

### Functions Defined

This file defines the following functions:

- **`iter_modeling_files()`**: Function providing specific functionality
- **`full_name()`**: Function providing specific functionality
- **`function_has_forbidden_usage()`**: Function providing specific functionality
- **`main()`**: Function providing specific functionality

## Inline Code Examples

### Example Usage

To use components from this file in Python:

```python
# Import from this module
from utils.check_init_weights_data import *

# Use the imported functions/classes as needed
# (Specific usage depends on the exported interfaces)
```

## Design & Architecture

### Location in Project Structure

This file is located in: `utils/`

This file is part of the overall project infrastructure.

## Performance & Complexity

- **Lines of Code**: 102
- **File Size**: 3,583 bytes

For Python files, performance characteristics depend on:
- Algorithm complexity in functions
- Data structure choices
- External library dependencies
- I/O operations

Review specific functions for detailed complexity analysis.

## Security & Safety Considerations

No obvious security concerns detected in automated analysis.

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
4. Verify code coverage with: `pytest --cov=check_init_weights_data`

## Related Files

- See `utils/index.md` for an index of related files in this folder
- See `utils/doc.md` for folder-level documentation
- See `utils/sub.md` for keyword index of this folder

## Links

- **This file's keyword index**: [`check_init_weights_data.py_kw.md`](./check_init_weights_data.py_kw.md)
- **Original source**: `../../utils/check_init_weights_data.py`
- **Parent folder documentation**: [`../doc.md`](../doc.md)

---

*This documentation was automatically generated as part of a comprehensive repository documentation system.*
