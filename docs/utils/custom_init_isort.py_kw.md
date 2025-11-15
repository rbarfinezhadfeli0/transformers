# Keywords: custom_init_isort.py

**File**: `utils/custom_init_isort.py`
**Keywords extracted**: 45

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--check_only", action=...

[View in documentation](custom_init_isort.py_docs.md)

### `Callable`

Occurrences: 5

Context: ...e import os import re from collections.abc import Callable from typing import Any   # Path is defined with t...

[View in documentation](custom_init_isort.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](custom_init_isort.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...t__.py")]     if len(failures) > 0:         raise ValueError(f"Would overwrite {len(failures)} files, run `mak...

[View in documentation](custom_init_isort.py_docs.md)

### `_inner`

Occurrences: 2

Context: ...owercase and ignore underscores.     """      def _inner(x):         return key(x).lower().replace("_", ""...

[View in documentation](custom_init_isort.py_docs.md)

### `_replace`

Occurrences: 3

Context: ... inner function sort imports between [ ].     def _replace(match):         imports = match.groups()[0]      ...

[View in documentation](custom_init_isort.py_docs.md)

### `add_argument`

Occurrences: 1

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--check_only", action="store_true", help="Whethe...

[View in documentation](custom_init_isort.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...custom_init_isort.py --check_only ``` """  import argparse import os import re from collections.abc import C...

[View in documentation](custom_init_isort.py_docs.md)

### `block_idx`

Occurrences: 3

Context: ...last block (everything after end_prompt).     for block_idx in range(1, len(main_blocks) - 1):         # Chec...

[View in documentation](custom_init_isort.py_docs.md)

### `block_lines`

Occurrences: 11

Context: ...t.         block = main_blocks[block_idx]         block_lines = block.split("\n")          # Get to the start o...

[View in documentation](custom_init_isort.py_docs.md)

### `blocks`

Occurrences: 14

Context: ...r]:     """     Split some code into its indented blocks, starting at a given level.      Args:         co...

[View in documentation](custom_init_isort.py_docs.md)

### `check_only`

Occurrences: 11

Context: ...run:  ```bash python utils/custom_init_isort.py --check_only ``` """  import argparse import os import re from...

[View in documentation](custom_init_isort.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...``` """  import argparse import os import re from collections.abc import Callable from typing import Any   # Path i...

[View in documentation](custom_init_isort.py_docs.md)

### `current_block`

Occurrences: 12

Context: ...e contains the block treated at a given time.     current_block = [lines[index]]     index += 1     # We split in...

[View in documentation](custom_init_isort.py_docs.md)

### `custom_init_isort`

Occurrences: 2

Context: ... the root of the repo with:  ```bash python utils/custom_init_isort.py ```  which will auto-sort the imports (used in...

[View in documentation](custom_init_isort.py_docs.md)

### `define_import_structure`

Occurrences: 1

Context: ...to do.     if "_import_structure" not in code or "define_import_structure" in code:         return      # Blocks of indent ...

[View in documentation](custom_init_isort.py_docs.md)

### `dummy`

Occurrences: 2

Context: ... not in block_lines[line_idx]:             # Skip dummy import blocks             if "import dummy" in bl...

[View in documentation](custom_init_isort.py_docs.md)

### `end_prompt`

Occurrences: 10

Context: ...level: str = "", start_prompt: str | None = None, end_prompt: str | None = None ) -> list[str]:     """     Sp...

[View in documentation](custom_init_isort.py_docs.md)

### `get_indent`

Occurrences: 5

Context: ...acket_content = re.compile(r"\[([^\]]+)\]")   def get_indent(line: str) -> str:     """Returns the indent in  ...

[View in documentation](custom_init_isort.py_docs.md)

### `ignore_underscore_and_lowercase`

Occurrences: 2

Context: ...\n".join(lines[index:]))      return blocks   def ignore_underscore_and_lowercase(key: Callable[[Any], str]) -> Callable[[Any], str...

[View in documentation](custom_init_isort.py_docs.md)

### `import_statement`

Occurrences: 6

Context: ...functions, key=key1)   def sort_objects_in_import(import_statement: str) -> str:     """     Sorts the imports in a ...

[View in documentation](custom_init_isort.py_docs.md)

### `indent_level`

Occurrences: 5

Context: ...def split_code_in_indented_blocks(     code: str, indent_level: str = "", start_prompt: str | None = None, end_p...

[View in documentation](custom_init_isort.py_docs.md)

### `internal_block_code`

Occurrences: 2

Context: ...d last line: they don't contain anything.         internal_block_code = "\n".join(block_lines[line_idx:-1])         ind...

[View in documentation](custom_init_isort.py_docs.md)

### `internal_blocks`

Occurrences: 5

Context: ...rnal block into blocks of indent level 1.         internal_blocks = split_code_in_indented_blocks(internal_block_co...

[View in documentation](custom_init_isort.py_docs.md)

### `keys_to_sort`

Occurrences: 4

Context: ...idx = 2 if lines[1].strip() == "[" else 1         keys_to_sort = [(i, _re_strip_line.search(line).groups()[0]) f...

[View in documentation](custom_init_isort.py_docs.md)

### `line_idx`

Occurrences: 9

Context: ...       # Get to the start of the imports.         line_idx = 0         while line_idx < len(block_lines) and...

[View in documentation](custom_init_isort.py_docs.md)

### `main_blocks`

Occurrences: 6

Context: ...       return      # Blocks of indent level 0     main_blocks = split_code_in_indented_blocks(         code, st...

[View in documentation](custom_init_isort.py_docs.md)

### `noop`

Occurrences: 4

Context: ...der.             If not provided, will default to noop (so a `key` must be provided if the `objects` are...

[View in documentation](custom_init_isort.py_docs.md)

### `only`

Occurrences: 5

Context: ... the imports (used in `make style`).  For a check only (as used in `make quality`) run:  ```bash python ...

[View in documentation](custom_init_isort.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...r to only check or fix style.")     args = parser.parse_args()      sort_imports_in_all_inits(check_only=args....

[View in documentation](custom_init_isort.py_docs.md)

### `reorderded_blocks`

Occurrences: 4

Context: ...e and reorder the rest.         count = 0         reorderded_blocks = []         for i in range(len(internal_blocks))...

[View in documentation](custom_init_isort.py_docs.md)

### `sort_imports`

Occurrences: 2

Context: ..._statement)         return import_statement   def sort_imports(file: str, check_only: bool = True):     """     ...

[View in documentation](custom_init_isort.py_docs.md)

### `sort_imports_in_all_inits`

Occurrences: 2

Context: ...            f.write("\n".join(main_blocks))   def sort_imports_in_all_inits(check_only=True):     """     Sort the imports de...

[View in documentation](custom_init_isort.py_docs.md)

### `sort_objects`

Occurrences: 4

Context: ...lower().replace("_", "")      return _inner   def sort_objects(objects: list[Any], key: Callable[[Any], str] | N...

[View in documentation](custom_init_isort.py_docs.md)

### `sort_objects_in_import`

Occurrences: 2

Context: ...es, key=key1) + sorted(functions, key=key1)   def sort_objects_in_import(import_statement: str) -> str:     """     Sorts ...

[View in documentation](custom_init_isort.py_docs.md)

### `sorted_indices`

Occurrences: 4

Context: ...or i, line in enumerate(lines[idx:-idx])]         sorted_indices = sort_objects(keys_to_sort, key=lambda x: x[1]) ...

[View in documentation](custom_init_isort.py_docs.md)

### `sorted_lines`

Occurrences: 2

Context: ...objects(keys_to_sort, key=lambda x: x[1])         sorted_lines = [lines[x[0] + idx] for x in sorted_indices]    ...

[View in documentation](custom_init_isort.py_docs.md)

### `split_code_in_indented_blocks`

Occurrences: 3

Context: ..." if search is None else search.groups()[0]   def split_code_in_indented_blocks(     code: str, indent_level: str = "", start_pro...

[View in documentation](custom_init_isort.py_docs.md)

### `start_index`

Occurrences: 1

Context: ...    # Let's split the code into lines and move to start_index.     index = 0     lines = code.split("\n")     i...

[View in documentation](custom_init_isort.py_docs.md)

### `start_prompt`

Occurrences: 7

Context: ...ed_blocks(     code: str, indent_level: str = "", start_prompt: str | None = None, end_prompt: str | None = None...

[View in documentation](custom_init_isort.py_docs.md)

### `statement`

Occurrences: 2

Context: ...     """     Sorts the imports in a single import statement.      Args:         import_statement (`str`): The...

[View in documentation](custom_init_isort.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...)     parser.add_argument("--check_only", action="store_true", help="Whether to only check or fix style.")    ...

[View in documentation](custom_init_isort.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...ing all models, which would make the line `import transformers` very slow when the user has all optional depende...

[View in documentation](custom_init_isort.py_docs.md)

### `typing`

Occurrences: 1

Context: ...port re from collections.abc import Callable from typing import Any   # Path is defined with the intent yo...

[View in documentation](custom_init_isort.py_docs.md)

