# Keywords: create_dependency_mapping.py

**File**: `utils/create_dependency_mapping.py`
**Keywords extracted**: 25

---

## Keyword Index

### `ImportFrom`

Occurrences: 1

Context: ...n ast.walk(tree):         if isinstance(node, ast.ImportFrom):             if is_model_import(node.module):   ...

[View in documentation](create_dependency_mapping.py_docs.md)

### `collections`

Occurrences: 1

Context: ...import ast import re from collections import defaultdict   # Function to perform topolo...

[View in documentation](create_dependency_mapping.py_docs.md)

### `defaultdict`

Occurrences: 2

Context: ...import ast import re from collections import defaultdict   # Function to perform topological sorting def t...

[View in documentation](create_dependency_mapping.py_docs.md)

### `dep_names`

Occurrences: 2

Context: ...plit("modular_", 1)[1].replace(".py", "")         dep_names = {dep.split(".")[-2] for dep in deps}         de...

[View in documentation](create_dependency_mapping.py_docs.md)

### `extract_model_imports_from_file`

Occurrences: 2

Context: ...":             return True     return False   def extract_model_imports_from_file(file_path):     """From a python file `file_path`...

[View in documentation](create_dependency_mapping.py_docs.md)

### `feature_extraction`

Occurrences: 1

Context: ... "image_processing",     "video_processing",     "feature_extraction", )   def is_model_import(module: str | None) -> ...

[View in documentation](create_dependency_mapping.py_docs.md)

### `file_path`

Occurrences: 7

Context: ...eturn False   def extract_model_imports_from_file(file_path):     """From a python file `file_path`, extract ...

[View in documentation](create_dependency_mapping.py_docs.md)

### `find_priority_list`

Occurrences: 1

Context: ...imports.add(node.module)     return imports   def find_priority_list(modular_files: list[str]) -> tuple[list[list[str]...

[View in documentation](create_dependency_mapping.py_docs.md)

### `image_processing`

Occurrences: 1

Context: ...tion",     "tokenization",     "processing",     "image_processing",     "video_processing",     "feature_extraction...

[View in documentation](create_dependency_mapping.py_docs.md)

### `initialization`

Occurrences: 1

Context: ... for fully relative import, i.e. `from ... import initialization as init`     if module is None:         return Fa...

[View in documentation](create_dependency_mapping.py_docs.md)

### `is_model_import`

Occurrences: 2

Context: ...eo_processing",     "feature_extraction", )   def is_model_import(module: str | None) -> bool:     """Check whether...

[View in documentation](create_dependency_mapping.py_docs.md)

### `leaf_nodes`

Occurrences: 4

Context: ...       # Find the nodes with 0 out-degree         leaf_nodes = {node for node in graph if len(graph[node]) == ...

[View in documentation](create_dependency_mapping.py_docs.md)

### `match_object`

Occurrences: 4

Context: ...)     regex = rf"(\w+)\.(?:{patterns})_(\w+)"     match_object = re.search(regex, module)     if match_object is...

[View in documentation](create_dependency_mapping.py_docs.md)

### `model_name`

Occurrences: 3

Context: ... module)     if match_object is not None:         model_name = match_object.group(1)         if model_name in ...

[View in documentation](create_dependency_mapping.py_docs.md)

### `models`

Occurrences: 14

Context: ...tral and gemma do not depend on any other modular models, while llama4 and gemma2         depend on the mo...

[View in documentation](create_dependency_mapping.py_docs.md)

### `modular_files`

Occurrences: 3

Context: ...dule)     return imports   def find_priority_list(modular_files: list[str]) -> tuple[list[list[str]], dict[str, s...

[View in documentation](create_dependency_mapping.py_docs.md)

### `modular_gemma`

Occurrences: 2

Context: ...      [             ["../modular_mistral.py", "../modular_gemma.py"],  # level 0             ["../modular_llama4....

[View in documentation](create_dependency_mapping.py_docs.md)

### `modular_mistral`

Occurrences: 2

Context: ...ist of lists might be:         [             ["../modular_mistral.py", "../modular_gemma.py"],  # level 0          ...

[View in documentation](create_dependency_mapping.py_docs.md)

### `name_mapping`

Occurrences: 3

Context: ...ore (as they are a dependency)     graph = {}     name_mapping = {}     for node, deps in dependencies.items(): ...

[View in documentation](create_dependency_mapping.py_docs.md)

### `node_name`

Occurrences: 4

Context: ...  for node, deps in dependencies.items():         node_name = node.rsplit("modular_", 1)[1].replace(".py", ""...

[View in documentation](create_dependency_mapping.py_docs.md)

### `ordered_file`

Occurrences: 1

Context: ...ple `ordered_files` and `dependencies`.          `ordered_file` is a list of lists consisting of the models at e...

[View in documentation](create_dependency_mapping.py_docs.md)

### `ordered_files`

Occurrences: 3

Context: ...the modular files.      Returns:         A tuple `ordered_files` and `dependencies`.          `ordered_file` is a...

[View in documentation](create_dependency_mapping.py_docs.md)

### `sorting_list`

Occurrences: 3

Context: ...ncies         name_mapping[node_name] = node      sorting_list = []     while len(graph) > 0:         # Find the...

[View in documentation](create_dependency_mapping.py_docs.md)

### `topological_sort`

Occurrences: 2

Context: ...t   # Function to perform topological sorting def topological_sort(dependencies: dict) -> list[list[str]]:     """Gi...

[View in documentation](create_dependency_mapping.py_docs.md)

### `video_processing`

Occurrences: 1

Context: ...",     "processing",     "image_processing",     "video_processing",     "feature_extraction", )   def is_model_impo...

[View in documentation](create_dependency_mapping.py_docs.md)

