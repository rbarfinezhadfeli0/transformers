# Keywords: check_init_weights_data.py

**File**: `utils/check_init_weights_data.py`
**Keywords extracted**: 15

---

## Keyword Index

### `FunctionDef`

Occurrences: 2

Context: ...node")   def function_has_forbidden_usage(fn: ast.FunctionDef) -> int | None:     """     Returns the first off...

[View in documentation](check_init_weights_data.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...in/env python # coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](check_init_weights_data.py_docs.md)

### `MODELING_ROOT.rglob`

Occurrences: 1

Context: ... pattern in MODELING_PATTERNS:         yield from MODELING_ROOT.rglob(pattern)   def full_name(node):     """     Retur...

[View in documentation](check_init_weights_data.py_docs.md)

### `Path`

Occurrences: 2

Context: ...t. """  import ast import sys from pathlib import Path   MODELING_ROOT = Path("src/transformers/models")...

[View in documentation](check_init_weights_data.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ....value) + "." + node.attr     else:         raise ValueError("Not a Name or Attribute node")   def function_ha...

[View in documentation](check_init_weights_data.py_docs.md)

### `file_path`

Occurrences: 5

Context: ...) -> int:     violations: list[str] = []      for file_path in iter_modeling_files():         try:           ...

[View in documentation](check_init_weights_data.py_docs.md)

### `full_name`

Occurrences: 3

Context: ...    yield from MODELING_ROOT.rglob(pattern)   def full_name(node):     """     Return full dotted name from a...

[View in documentation](check_init_weights_data.py_docs.md)

### `function_has_forbidden_usage`

Occurrences: 2

Context: ... ValueError("Not a Name or Attribute node")   def function_has_forbidden_usage(fn: ast.FunctionDef) -> int | None:     """     R...

[View in documentation](check_init_weights_data.py_docs.md)

### `initialization`

Occurrences: 2

Context: ...e `.data`.  Direct `.data` access breaks the lazy-initialization safeguards handled by `HFParameter`, so the libra...

[View in documentation](check_init_weights_data.py_docs.md)

### `is_inplace_ops`

Occurrences: 2

Context: ...isinstance(node.func, ast.Attribute):             is_inplace_ops = node.func.attr.endswith("_")             # We a...

[View in documentation](check_init_weights_data.py_docs.md)

### `is_on_module_weight`

Occurrences: 2

Context: ...see e.g. modeling_qwen3_next.py L997)             is_on_module_weight = isinstance(node.func.value, (ast.Name, ast.Attr...

[View in documentation](check_init_weights_data.py_docs.md)

### `iter_modeling_files`

Occurrences: 2

Context: ...ATTERNS = ("modeling_*.py", "modular_*.py")   def iter_modeling_files():     for pattern in MODELING_PATTERNS:         ...

[View in documentation](check_init_weights_data.py_docs.md)

### `offending_line`

Occurrences: 3

Context: ...and node.name == "_init_weights":                 offending_line = function_has_forbidden_usage(node)             ...

[View in documentation](check_init_weights_data.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...brary forbids it. """  import ast import sys from pathlib import Path   MODELING_ROOT = Path("src/transform...

[View in documentation](check_init_weights_data.py_docs.md)

### `read_text`

Occurrences: 1

Context: ...iles():         try:             text = file_path.read_text(encoding="utf-8")             tree = ast.parse(te...

[View in documentation](check_init_weights_data.py_docs.md)

