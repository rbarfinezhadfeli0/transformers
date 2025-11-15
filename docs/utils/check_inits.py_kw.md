# Keywords: check_inits.py

**File**: `utils/check_inits.py`
**Keywords extracted**: 44

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2020 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](check_inits.py_docs.md)

### `MyModel`

Occurrences: 1

Context: ...e with an object between quotes and a comma:     "MyModel", _re_quote_object = re.compile(r'^\s+"([^"]+)",'...

[View in documentation](check_inits.py_docs.md)

### `Path`

Occurrences: 6

Context: ...llections import os import re from pathlib import Path   # Path is set with the intent you should run th...

[View in documentation](check_inits.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...or module in module_not_registered)         raise ValueError(             "The following submodules are not pr...

[View in documentation](check_inits.py_docs.md)

### `analyze_results`

Occurrences: 1

Context: ...turn import_dict_objects, type_hint_objects   def analyze_results(import_dict_objects: dict[str, list[str]], type_h...

[View in documentation](check_inits.py_docs.md)

### `anything`

Occurrences: 1

Context: ...erences all submodules, even if it doesn't import anything from them: every submodule should be defined as a...

[View in documentation](check_inits.py_docs.md)

### `branches`

Occurrences: 1

Context: ...     continue             # Ignore leftovers from branches (empty folders apart from pycache)             if...

[View in documentation](check_inits.py_docs.md)

### `check_inits`

Occurrences: 1

Context: ... the root of the repo with:  ```bash python utils/check_inits.py ```  for a check that will error in case of in...

[View in documentation](check_inits.py_docs.md)

### `check_submodules`

Occurrences: 1

Context: ...   "kernels.falcon_mamba",     "kernels", ]   def check_submodules():     """     Check all submodules of Transforme...

[View in documentation](check_inits.py_docs.md)

### `collections`

Occurrences: 2

Context: ...s no auto-fix possible here sadly :-( """  import collections import os import re from pathlib import Path   # ...

[View in documentation](check_inits.py_docs.md)

### `direct_transformers_import`

Occurrences: 2

Context: ...e in the repo.     from transformers.utils import direct_transformers_import      transformers = direct_transformers_import(PA...

[View in documentation](check_inits.py_docs.md)

### `duplicate_imports`

Occurrences: 3

Context: ...         # Duplicate imports in any half.         duplicate_imports = find_duplicates(import_dict_objects[key])      ...

[View in documentation](check_inits.py_docs.md)

### `duplicate_type_hints`

Occurrences: 3

Context: ...re definitions for: {duplicate_imports}")         duplicate_type_hints = find_duplicates(type_hint_objects[key])        ...

[View in documentation](check_inits.py_docs.md)

### `falcon_mamba`

Occurrences: 1

Context: ...,     "modeling_gguf_pytorch_utils",     "kernels.falcon_mamba",     "kernels", ]   def check_submodules():     ...

[View in documentation](check_inits.py_docs.md)

### `find_backend`

Occurrences: 5

Context: ...h else: _re_else = re.compile(r"^\s*else:")   def find_backend(line: str) -> str | None:     """     Find one (o...

[View in documentation](check_inits.py_docs.md)

### `find_duplicates`

Occurrences: 3

Context: ...ors corresponding to mismatches.     """      def find_duplicates(seq):         return [k for k, v in collections.C...

[View in documentation](check_inits.py_docs.md)

### `get_transformers_submodules`

Occurrences: 2

Context: ...e but not in TYPE_HINT.")     return errors   def get_transformers_submodules() -> list[str]:     """     Returns the list of T...

[View in documentation](check_inits.py_docs.md)

### `import_dict_objects`

Occurrences: 11

Context: ...      # Those are stored with the key "none".     import_dict_objects = {"none": objects}      # Let's continue with ba...

[View in documentation](check_inits.py_docs.md)

### `import_structure`

Occurrences: 1

Context: ...    import_structure_keys.update(set(re.findall(r"import_structure\[\"([^\"]*)\"\]", init_content)))      module_not...

[View in documentation](check_inits.py_docs.md)

### `import_structure_keys`

Occurrences: 3

Context: ...ct_transformers_import(PATH_TO_TRANSFORMERS)      import_structure_keys = set(transformers._import_structure.keys())     ...

[View in documentation](check_inits.py_docs.md)

### `init_content`

Occurrences: 2

Context: ..._TRANSFORMERS, "__init__.py"), "r") as f:         init_content = f.read()     import_structure_keys.update(set(r...

[View in documentation](check_inits.py_docs.md)

### `init_file`

Occurrences: 4

Context: ...   return "_and_".join(backends)   def parse_init(init_file) -> tuple[dict[str, list[str]], dict[str, list[st...

[View in documentation](check_inits.py_docs.md)

### `is_backend_available`

Occurrences: 2

Context: ...PE_CHECKING"):         # If the line is an if not is_backend_available, we grab all objects associated.         backend ...

[View in documentation](check_inits.py_docs.md)

### `is_foo_available`

Occurrences: 1

Context: ...s+"\S*":\s+\[([^\]]*)\]') # Catches a line if not is_foo_available _re_test_backend = re.compile(r"^\s*if\s+not\s+is...

[View in documentation](check_inits.py_docs.md)

### `is_xxx_available`

Occurrences: 2

Context: ..._TO_TRANSFORMERS = "src/transformers"   # Matches is_xxx_available() _re_backend = re.compile(r"is\_([a-z_]*)_availa...

[View in documentation](check_inits.py_docs.md)

### `is_yyy_available`

Occurrences: 1

Context: ...line         contains `if is_xxx_available() and `is_yyy_available()`) returns all backends joined on `_and_` (so   ...

[View in documentation](check_inits.py_docs.md)

### `line_index`

Occurrences: 39

Context: ... # Get the to `_import_structure` definition.     line_index = 0     while line_index < len(lines) and not lin...

[View in documentation](check_inits.py_docs.md)

### `list_of_modules`

Occurrences: 2

Context: ...]      if len(module_not_registered) > 0:         list_of_modules = "\n".join(f"- {module}" for module in module_no...

[View in documentation](check_inits.py_docs.md)

### `modeling_attn_mask_utils`

Occurrences: 1

Context: ...nt_to_tf2",     "models.esm.openfold_utils",     "modeling_attn_mask_utils",     "safetensors_conversion",     "modeling_ggu...

[View in documentation](check_inits.py_docs.md)

### `modeling_gguf_pytorch_utils`

Occurrences: 1

Context: ...n_mask_utils",     "safetensors_conversion",     "modeling_gguf_pytorch_utils",     "kernels.falcon_mamba",     "kernels", ]   ...

[View in documentation](check_inits.py_docs.md)

### `module_not_registered`

Occurrences: 3

Context: ..._structure\[\"([^\"]*)\"\]", init_content)))      module_not_registered = [         module         for module in get_tran...

[View in documentation](check_inits.py_docs.md)

### `openfold_utils`

Occurrences: 1

Context: ...nvert_pytorch_checkpoint_to_tf2",     "models.esm.openfold_utils",     "modeling_attn_mask_utils",     "safetensor...

[View in documentation](check_inits.py_docs.md)

### `parse_init`

Occurrences: 1

Context: ...ds.sort()     return "_and_".join(backends)   def parse_init(init_file) -> tuple[dict[str, list[str]], dict[st...

[View in documentation](check_inits.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ... """  import collections import os import re from pathlib import Path   # Path is set with the intent you s...

[View in documentation](check_inits.py_docs.md)

### `pycache`

Occurrences: 1

Context: ...leftovers from branches (empty folders apart from pycache)             if len(list((Path(path) / folder).gl...

[View in documentation](check_inits.py_docs.md)

### `relative_to`

Occurrences: 2

Context: ...           short_path = str((Path(path) / folder).relative_to(PATH_TO_TRANSFORMERS))             submodule = sh...

[View in documentation](check_inits.py_docs.md)

### `safetensors_conversion`

Occurrences: 1

Context: ...fold_utils",     "modeling_attn_mask_utils",     "safetensors_conversion",     "modeling_gguf_pytorch_utils",     "kernels...

[View in documentation](check_inits.py_docs.md)

### `short_path`

Occurrences: 4

Context: ...py"))) == 0:                 continue             short_path = str((Path(path) / folder).relative_to(PATH_TO_T...

[View in documentation](check_inits.py_docs.md)

### `single_line_import_search`

Occurrences: 9

Context: ...     line_index += 1             continue         single_line_import_search = _re_import_struct_key_value.search(line)       ...

[View in documentation](check_inits.py_docs.md)

### `them`

Occurrences: 3

Context: ...bmodules, even if it doesn't import anything from them: every submodule should be defined as a key of `_...

[View in documentation](check_inits.py_docs.md)

### `transformers`

Occurrences: 6

Context: ...ing all models, which would make the line `import transformers` very slow when the user has all optional depende...

[View in documentation](check_inits.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ... module imported is the one in the repo.     from transformers.utils import direct_transformers_import      transforme...

[View in documentation](check_inits.py_docs.md)

### `type_hint_objects`

Occurrences: 10

Context: ...s.append(line[8:-2])         line_index += 1      type_hint_objects = {"none": objects}      # Let's continue with ba...

[View in documentation](check_inits.py_docs.md)

### `xxx_and_yyy`

Occurrences: 1

Context: ...turns all backends joined on `_and_` (so         `xxx_and_yyy` for instance).     """     if _re_test_backend.s...

[View in documentation](check_inits.py_docs.md)

