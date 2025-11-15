# Keywords: modular_integrations.py

**File**: `utils/modular_integrations.py`
**Keywords extracted**: 46

---

## Keyword Index

### `AbsoluteImportTransformer`

Occurrences: 1

Context: ...ges(module=new_module, relative=relative)   class AbsoluteImportTransformer(cst.CSTTransformer):     def __init__(self, relat...

[View in documentation](modular_integrations.py_docs.md)

### `BaseExpression`

Occurrences: 2

Context: ...orted (if any)     def flatten_module(module: cst.BaseExpression | None) -> list[str]:         if not module:     ...

[View in documentation](modular_integrations.py_docs.md)

### `ImportFrom`

Occurrences: 16

Context: ...relative_import_to_absolute(     import_node: cst.ImportFrom,     file_path: str,     package_name: str | None...

[View in documentation](modular_integrations.py_docs.md)

### `RelativeImportTransformer`

Occurrences: 1

Context: ...ackage_name=self.source_library         )   class RelativeImportTransformer(cst.CSTTransformer):     def __init__(self, relat...

[View in documentation](modular_integrations.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ... if package_name not in file_parts:         raise ValueError(f"Package name '{package_name}' not found in file...

[View in documentation](modular_integrations.py_docs.md)

### `__init__`

Occurrences: 4

Context: ...uteImportTransformer(cst.CSTTransformer):     def __init__(self, relative_path: str, source_library: str):  ...

[View in documentation](modular_integrations.py_docs.md)

### `base_parts`

Occurrences: 2

Context: ...el ({rel_level}) goes beyond package root.")      base_parts = module_parts[:-rel_level]      # Flatten the mo...

[View in documentation](modular_integrations.py_docs.md)

### `comes`

Occurrences: 1

Context: ...parts      # Handle special case where the import comes from a namespace package (e.g. optimum with `opti...

[View in documentation](modular_integrations.py_docs.md)

### `convert_relative_import_to_absolute`

Occurrences: 2

Context: ...deling_all_models", "type": "modeling"}], }   def convert_relative_import_to_absolute(     import_node: cst.ImportFrom,     file_path: ...

[View in documentation](modular_integrations.py_docs.md)

### `convert_to_relative_import`

Occurrences: 2

Context: ..._changes(module=dotted_module, relative=[])   def convert_to_relative_import(import_node: cst.ImportFrom, file_path: str, pack...

[View in documentation](modular_integrations.py_docs.md)

### `dotted_module`

Occurrences: 5

Context: ...ull_parts      # Build the dotted module path     dotted_module: cst.BaseExpression | None = None     for part in...

[View in documentation](modular_integrations.py_docs.md)

### `external`

Occurrences: 1

Context: ...import os  import libcst as cst   # Files from external libraries that should not be tracked # E.g. for h...

[View in documentation](modular_integrations.py_docs.md)

### `file_parts`

Occurrences: 7

Context: ...e_path_no_ext = file_path.removesuffix(".py")     file_parts = file_path_no_ext.split(os.path.sep)      # Ensu...

[View in documentation](modular_integrations.py_docs.md)

### `file_path`

Occurrences: 10

Context: ...to_absolute(     import_node: cst.ImportFrom,     file_path: str,     package_name: str | None = "transformer...

[View in documentation](modular_integrations.py_docs.md)

### `file_path_no_ext`

Occurrences: 2

Context: ...  # Strip file extension and split into parts     file_path_no_ext = file_path.removesuffix(".py")     file_parts = ...

[View in documentation](modular_integrations.py_docs.md)

### `flatten_module`

Occurrences: 2

Context: ...latten the module being imported (if any)     def flatten_module(module: cst.BaseExpression | None) -> list[str]: ...

[View in documentation](modular_integrations.py_docs.md)

### `full_parts`

Occurrences: 4

Context: ... Combine to get the full absolute import path     full_parts = [package_name] + base_parts + import_parts     ...

[View in documentation](modular_integrations.py_docs.md)

### `get_module_name`

Occurrences: 2

Context: ...xtract module name string from ImportFrom     def get_module_name(module):         if isinstance(module, cst.Name):...

[View in documentation](modular_integrations.py_docs.md)

### `helper`

Occurrences: 1

Context: ...A relative import node (e.g. `from ..utils import helper`)         file_path: Path to the file containing ...

[View in documentation](modular_integrations.py_docs.md)

### `import`

Occurrences: 14

Context: ...import os  import libcst as cst   # Files from external ...

[View in documentation](modular_integrations.py_docs.md)

### `import_node`

Occurrences: 16

Context: ... }   def convert_relative_import_to_absolute(     import_node: cst.ImportFrom,     file_path: str,     package_...

[View in documentation](modular_integrations.py_docs.md)

### `import_parts`

Occurrences: 2

Context: ...)             return parts         return []      import_parts = flatten_module(import_node.module)      # Combi...

[View in documentation](modular_integrations.py_docs.md)

### `leave_ImportFrom`

Occurrences: 2

Context: ...    self.source_library = source_library      def leave_ImportFrom(self, original_node: cst.ImportFrom, updated_node...

[View in documentation](modular_integrations.py_docs.md)

### `level`

Occurrences: 3

Context: ...solute or relative)         package_name: The top-level package name (e.g. 'myproject')      Returns:    ...

[View in documentation](modular_integrations.py_docs.md)

### `libcst`

Occurrences: 2

Context: ...import os  import libcst as cst   # Files from external libraries that sho...

[View in documentation](modular_integrations.py_docs.md)

### `modeling_all_models`

Occurrences: 2

Context: ...na, we don't want to track the dependencies from `modeling_all_models.py` as it is not part of the transformers library...

[View in documentation](modular_integrations.py_docs.md)

### `module`

Occurrences: 32

Context: ...ule_parts = file_parts[pkg_index + 1 :]  # e.g. ['module', 'submodule', 'foo']     if len(module_parts) < ...

[View in documentation](modular_integrations.py_docs.md)

### `module_name`

Occurrences: 7

Context: ...".join(parts), parts         return "", None      module_name, submodule_list = get_module_name(import_node.mod...

[View in documentation](modular_integrations.py_docs.md)

### `module_parts`

Occurrences: 3

Context: ...   pkg_index = file_parts.index(package_name)     module_parts = file_parts[pkg_index + 1 :]  # e.g. ['module', ...

[View in documentation](modular_integrations.py_docs.md)

### `name_parts`

Occurrences: 3

Context: ...= "":         new_module = None     else:         name_parts = stripped_name.split(".")[i:]         new_module...

[View in documentation](modular_integrations.py_docs.md)

### `new_module`

Occurrences: 5

Context: ...w module node     if stripped_name == "":         new_module = None     else:         name_parts = stripped_na...

[View in documentation](modular_integrations.py_docs.md)

### `node`

Occurrences: 8

Context: ...     """     Convert a relative libcst.ImportFrom node into an absolute one,     using the file path and...

[View in documentation](modular_integrations.py_docs.md)

### `norm_file_path`

Occurrences: 2

Context: ... Locate the package root inside the file path     norm_file_path = os.path.normpath(file_path)     parts = norm_fi...

[View in documentation](modular_integrations.py_docs.md)

### `original_node`

Occurrences: 2

Context: ... = source_library      def leave_ImportFrom(self, original_node: cst.ImportFrom, updated_node: cst.ImportFrom) ->...

[View in documentation](modular_integrations.py_docs.md)

### `package_name`

Occurrences: 18

Context: ...ort_node: cst.ImportFrom,     file_path: str,     package_name: str | None = "transformers", ) -> cst.ImportFrom...

[View in documentation](modular_integrations.py_docs.md)

### `path`

Occurrences: 14

Context: ...rom node into an absolute one,     using the file path and package name.      Args:         import_node:...

[View in documentation](modular_integrations.py_docs.md)

### `pkg_index`

Occurrences: 7

Context: ...ice file_parts starting from the package name     pkg_index = file_parts.index(package_name)     module_parts...

[View in documentation](modular_integrations.py_docs.md)

### `rel_level`

Occurrences: 4

Context: ...e      file_path = os.path.abspath(file_path)     rel_level = len(import_node.relative)      # Strip file ext...

[View in documentation](modular_integrations.py_docs.md)

### `relative_path`

Occurrences: 8

Context: ...ormer(cst.CSTTransformer):     def __init__(self, relative_path: str, source_library: str):         super().__ini...

[View in documentation](modular_integrations.py_docs.md)

### `source_library`

Occurrences: 8

Context: ...rmer):     def __init__(self, relative_path: str, source_library: str):         super().__init__()         self.re...

[View in documentation](modular_integrations.py_docs.md)

### `stripped_name`

Occurrences: 4

Context: ...rtswith("optimum." + package_name + "."):         stripped_name = module_name[len("optimum." + package_name) :].l...

[View in documentation](modular_integrations.py_docs.md)

### `submodule_list`

Occurrences: 2

Context: ..., parts         return "", None      module_name, submodule_list = get_module_name(import_node.module)      # Chec...

[View in documentation](modular_integrations.py_docs.md)

### `target`

Occurrences: 2

Context: ...import_node.module)      # Check if it's from the target package     if (         not (module_name.startsw...

[View in documentation](modular_integrations.py_docs.md)

### `updated_node`

Occurrences: 4

Context: ...e_ImportFrom(self, original_node: cst.ImportFrom, updated_node: cst.ImportFrom) -> cst.ImportFrom:         retur...

[View in documentation](modular_integrations.py_docs.md)

### `with_changes`

Occurrences: 2

Context: ... node with absolute import     return import_node.with_changes(module=dotted_module, relative=[])   def convert_...

[View in documentation](modular_integrations.py_docs.md)

