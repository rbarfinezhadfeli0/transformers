# Keywords: dynamic_module_utils.py

**File**: `src/transformers/dynamic_module_utils.py`
**Keywords extracted**: 145

---

## Keyword Index

### `.utils`

Occurrences: 3

Context: ... imported_modules = set()      import transformers.utils      def recursive_look_for_imports(node):       ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `.utils.import_utils`

Occurrences: 2

Context: ...")                         or hasattr(transformers.utils.import_utils, check_function)                     ):          ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](dynamic_module_utils.py_docs.md)

### `ImportError`

Occurrences: 4

Context: ...      importlib.import_module(imp)         except ImportError as exception:             logger.warning(f"Encoun...

[View in documentation](dynamic_module_utils.py_docs.md)

### `ImportFrom`

Occurrences: 1

Context: ...add(top_module)         elif isinstance(node, ast.ImportFrom):             # Handle 'from x import y' statemen...

[View in documentation](dynamic_module_utils.py_docs.md)

### `ModuleType`

Occurrences: 3

Context: ...eading from pathlib import Path from types import ModuleType from typing import Any, Optional, Union  from hug...

[View in documentation](dynamic_module_utils.py_docs.md)

### `MyBertModel`

Occurrences: 4

Context: ... huggingface.co and cache then extract the class `MyBertModel` from this     # module.     cls = get_class_from...

[View in documentation](dynamic_module_utils.py_docs.md)

### `PackageNotFoundError`

Occurrences: 1

Context: ...ckage_name)             except importlib.metadata.PackageNotFoundError:                 failed.append(f"{requirement} (i...

[View in documentation](dynamic_module_utils.py_docs.md)

### `Path`

Occurrences: 18

Context: ...l import sys import threading from pathlib import Path from types import ModuleType from typing import A...

[View in documentation](dynamic_module_utils.py_docs.md)

### `PathLike`

Occurrences: 23

Context: ...)   def create_dynamic_module(name: Union[str, os.PathLike]) -> None:     """     Creates a dynamic module i...

[View in documentation](dynamic_module_utils.py_docs.md)

### `PreTrainedConfig`

Occurrences: 1

Context: ...ike`): The folder where to save.         config (`PreTrainedConfig` or dictionary, `optional`):             A config...

[View in documentation](dynamic_module_utils.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 2

Context: ...nfiguration file saved using the               [`~PreTrainedTokenizer.save_pretrained`] method, e.g., `./my_model_direc...

[View in documentation](dynamic_module_utils.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...ef _raise_timeout_error(signum, frame):     raise ValueError(         "Loading this model requires you to exec...

[View in documentation](dynamic_module_utils.py_docs.md)

### `VersionComparison`

Occurrences: 2

Context: ...e,     logging, ) from .utils.import_utils import VersionComparison, split_package_version   logger = logging.get_log...

[View in documentation](dynamic_module_utils.py_docs.md)

### `_raise_timeout_error`

Occurrences: 3

Context: ...result.append(dest_file)      return result   def _raise_timeout_error(signum, frame):     raise ValueError(         "Lo...

[View in documentation](dynamic_module_utils.py_docs.md)

### `_sanitize_module_name`

Occurrences: 4

Context: ...r(__name__)  # pylint: disable=invalid-name   def _sanitize_module_name(name: str) -> str:     r"""     Tries to sanitize...

[View in documentation](dynamic_module_utils.py_docs.md)

### `_set_auto_map_in_config`

Occurrences: 3

Context: ...     "the Hub."         )         return      def _set_auto_map_in_config(_config):         module_name = obj.__class__.__m...

[View in documentation](dynamic_module_utils.py_docs.md)

### `all_relative_imports`

Occurrences: 4

Context: ...ge = False     files_to_check = [module_file]     all_relative_imports = []      # Let's recurse through all relative im...

[View in documentation](dynamic_module_utils.py_docs.md)

### `auto_map`

Occurrences: 10

Context: ...`):             A config in which to register the auto_map corresponding to this custom object.      Returns...

[View in documentation](dynamic_module_utils.py_docs.md)

### `cache_dir`

Occurrences: 12

Context: ...nion[str, os.PathLike],     module_file: str,     cache_dir: Optional[Union[str, os.PathLike]] = None,     fo...

[View in documentation](dynamic_module_utils.py_docs.md)

### `cached_file`

Occurrences: 4

Context: ..._CACHE,     TRANSFORMERS_DYNAMIC_MODULE_NAME,     cached_file,     extract_commit_hash,     is_offline_mode,   ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `cached_module`

Occurrences: 5

Context: ...            importlib.invalidate_caches()         cached_module: Optional[ModuleType] = sys.modules.get(name)    ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `check_function`

Occurrences: 4

Context: ...ce(condition_node, ast.Call):                     check_function = getattr(condition_node.func, "id", "")         ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `check_imports`

Occurrences: 2

Context: ...(tree)      return sorted(imported_modules)   def check_imports(filename: Union[str, os.PathLike]) -> list[str]: ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `check_python_requirements`

Occurrences: 1

Context: ...n."         )      return trust_remote_code   def check_python_requirements(path_or_repo_id, requirements_file="requirements....

[View in documentation](dynamic_module_utils.py_docs.md)

### `class_name`

Occurrences: 6

Context: ..._imports(filename)   def get_class_in_module(     class_name: str,     module_path: Union[str, os.PathLike],  ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `class_reference`

Occurrences: 8

Context: ...le_file)   def get_class_from_dynamic_module(     class_reference: str,     pretrained_model_name_or_path: Union[st...

[View in documentation](dynamic_module_utils.py_docs.md)

### `code_revision`

Occurrences: 5

Context: ...= False,     repo_type: Optional[str] = None,     code_revision: Optional[str] = None,     **kwargs, ) -> type:  ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `commit_hash`

Occurrences: 4

Context: ...)     else:         # Get the commit hash         commit_hash = extract_commit_hash(resolved_module_file, _comm...

[View in documentation](dynamic_module_utils.py_docs.md)

### `condition_node`

Occurrences: 3

Context: ...If):             test = node.test             for condition_node in ast.walk(test):                 if isinstance(...

[View in documentation](dynamic_module_utils.py_docs.md)

### `create_dynamic_module`

Occurrences: 4

Context: ...uch()         importlib.invalidate_caches()   def create_dynamic_module(name: Union[str, os.PathLike]) -> None:     """  ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `custom_object_save`

Occurrences: 1

Context: ... final_module, force_reload=force_download)   def custom_object_save(obj: Any, folder: Union[str, os.PathLike], config...

[View in documentation](dynamic_module_utils.py_docs.md)

### `deprecated_kwargs`

Occurrences: 1

Context: ...ne,     _commit_hash: Optional[str] = None,     **deprecated_kwargs, ) -> str:     """     Prepares Downloads a modul...

[View in documentation](dynamic_module_utils.py_docs.md)

### `dest_file`

Occurrences: 6

Context: ...t_file = sys.modules[obj.__module__].__file__     dest_file = Path(folder) / (Path(object_file).name)     shu...

[View in documentation](dynamic_module_utils.py_docs.md)

### `dynamic_module_path`

Occurrences: 5

Context: ...dule to create.     """     init_hf_modules()     dynamic_module_path = (Path(HF_MODULES_CACHE) / name).resolve()     #...

[View in documentation](dynamic_module_utils.py_docs.md)

### `error_message`

Occurrences: 9

Context: ...ode, model_name, has_local_code, has_remote_code, error_message=None, upstream_repo=None ):     """     Resolves ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `exec_module`

Occurrences: 1

Context: ...") != module_hash:             module_spec.loader.exec_module(module)             module.__transformers_module_...

[View in documentation](dynamic_module_utils.py_docs.md)

### `exist_ok`

Occurrences: 3

Context: ..._MODULES_CACHE)     os.makedirs(HF_MODULES_CACHE, exist_ok=True)     init_path = Path(HF_MODULES_CACHE) / "_...

[View in documentation](dynamic_module_utils.py_docs.md)

### `extract_commit_hash`

Occurrences: 2

Context: ...FORMERS_DYNAMIC_MODULE_NAME,     cached_file,     extract_commit_hash,     is_offline_mode,     logging, ) from .utils....

[View in documentation](dynamic_module_utils.py_docs.md)

### `fast_tokenizer_class`

Occurrences: 3

Context: ...          slow_tokenizer_class = None             fast_tokenizer_class = None             if obj.__class__.__name__.ends...

[View in documentation](dynamic_module_utils.py_docs.md)

### `file`

Occurrences: 27

Context: ...rsion 2.0 (the "License"); # you may not use this file except in compliance with the License. # You may ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `filecmp`

Occurrences: 3

Context: ... load objects from the Hub."""  import ast import filecmp import hashlib import importlib import importlib....

[View in documentation](dynamic_module_utils.py_docs.md)

### `files_to_check`

Occurrences: 5

Context: ...n module needs.     """     no_change = False     files_to_check = [module_file]     all_relative_imports = []    ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `final_module`

Occurrences: 2

Context: ...get the class inside our newly created module     final_module = get_cached_module_file(         repo_id,       ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `flash_attn_available`

Occurrences: 1

Context: ...                         # Don't recurse into "if flash_attn_available()" or any "if library_available" blocks          ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `force_download`

Occurrences: 11

Context: ...ir: Optional[Union[str, os.PathLike]] = None,     force_download: bool = False,     proxies: Optional[dict[str, st...

[View in documentation](dynamic_module_utils.py_docs.md)

### `force_reload`

Occurrences: 4

Context: ... module_path: Union[str, os.PathLike],     *,     force_reload: bool = False, ) -> type:     """     Import a mo...

[View in documentation](dynamic_module_utils.py_docs.md)

### `from`

Occurrences: 28

Context: ...License. """Utilities to dynamically load objects from the Hub."""  import ast import filecmp import has...

[View in documentation](dynamic_module_utils.py_docs.md)

### `from_string`

Occurrences: 1

Context: ...                 is_satisfied = VersionComparison.from_string(delimiter)(                     version.parse(loc...

[View in documentation](dynamic_module_utils.py_docs.md)

### `full_name`

Occurrences: 6

Context: ... last_module = module_name.split(".")[-1]         full_name = f"{last_module}.{obj.__class__.__name__}"      ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `full_submodule`

Occurrences: 7

Context: ...the module inside our cached dynamic modules.     full_submodule = TRANSFORMERS_DYNAMIC_MODULE_NAME + os.path.sep ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `full_submodule_module_file_path`

Occurrences: 2

Context: ...ull_submodule + os.path.sep + commit_hash         full_submodule_module_file_path = os.path.join(full_submodule, module_file)      ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `get_cached_module_file`

Occurrences: 3

Context: ...         return getattr(module, class_name)   def get_cached_module_file(     pretrained_model_name_or_path: Union[str, os...

[View in documentation](dynamic_module_utils.py_docs.md)

### `get_class_from_dynamic_module`

Occurrences: 3

Context: ...n os.path.join(full_submodule, module_file)   def get_class_from_dynamic_module(     class_reference: str,     pretrained_model_n...

[View in documentation](dynamic_module_utils.py_docs.md)

### `get_class_in_module`

Occurrences: 2

Context: ...      return get_relative_imports(filename)   def get_class_in_module(     class_name: str,     module_path: Union[str,...

[View in documentation](dynamic_module_utils.py_docs.md)

### `get_imports`

Occurrences: 2

Context: ..._to_check)      return all_relative_imports   def get_imports(filename: Union[str, os.PathLike]) -> list[str]: ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...parison, split_package_version   logger = logging.get_logger(__name__)  # pylint: disable=invalid-name   def _...

[View in documentation](dynamic_module_utils.py_docs.md)

### `get_relative_import_files`

Occurrences: 3

Context: ...-ify     return list(set(relative_imports))   def get_relative_import_files(module_file: Union[str, os.PathLike]) -> list[str...

[View in documentation](dynamic_module_utils.py_docs.md)

### `get_relative_imports`

Occurrences: 3

Context: ...file.         importlib.invalidate_caches()   def get_relative_imports(module_file: Union[str, os.PathLike]) -> list[str...

[View in documentation](dynamic_module_utils.py_docs.md)

### `has_local_code`

Occurrences: 4

Context: ...t_remote_code(     trust_remote_code, model_name, has_local_code, has_remote_code, error_message=None, upstream_re...

[View in documentation](dynamic_module_utils.py_docs.md)

### `has_remote_code`

Occurrences: 5

Context: ...   trust_remote_code, model_name, has_local_code, has_remote_code, error_message=None, upstream_repo=None ):     ""...

[View in documentation](dynamic_module_utils.py_docs.md)

### `hashlib`

Occurrences: 2

Context: ...rom the Hub."""  import ast import filecmp import hashlib import importlib import importlib.metadata import...

[View in documentation](dynamic_module_utils.py_docs.md)

### `huggingface.co`

Occurrences: 9

Context: ...ation hosted inside a model repo on               huggingface.co.             - a path to a *directory* containing...

[View in documentation](dynamic_module_utils.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...ype from typing import Any, Optional, Union  from huggingface_hub import try_to_load_from_cache from packaging impo...

[View in documentation](dynamic_module_utils.py_docs.md)

### `import_module`

Occurrences: 1

Context: ...mp in imports:         try:             importlib.import_module(imp)         except ImportError as exception:    ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `import_utils`

Occurrences: 3

Context: ...,     is_offline_mode,     logging, ) from .utils.import_utils import VersionComparison, split_package_version  ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `imported_modules`

Occurrences: 4

Context: ...ing="utf-8") as f:         content = f.read()     imported_modules = set()      import transformers.utils      def r...

[View in documentation](dynamic_module_utils.py_docs.md)

### `importlib`

Occurrences: 14

Context: ...  import ast import filecmp import hashlib import importlib import importlib.metadata import importlib.util i...

[View in documentation](dynamic_module_utils.py_docs.md)

### `importlib.metadata`

Occurrences: 3

Context: ...rt filecmp import hashlib import importlib import importlib.metadata import importlib.util import keyword import os im...

[View in documentation](dynamic_module_utils.py_docs.md)

### `importlib.util`

Occurrences: 3

Context: ...import importlib import importlib.metadata import importlib.util import keyword import os import re import shutil ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `init_hf_modules`

Occurrences: 2

Context: ...e   _HF_REMOTE_CODE_LOCK = threading.Lock()   def init_hf_modules():     """     Creates the cache directory for mo...

[View in documentation](dynamic_module_utils.py_docs.md)

### `init_path`

Occurrences: 6

Context: ... os.makedirs(HF_MODULES_CACHE, exist_ok=True)     init_path = Path(HF_MODULES_CACHE) / "__init__.py"     if n...

[View in documentation](dynamic_module_utils.py_docs.md)

### `inside`

Occurrences: 7

Context: ...cal folder or a distant repo and returns its path inside the cached     Transformers module.      Args:   ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `invalidate_caches`

Occurrences: 7

Context: ...ts():         init_path.touch()         importlib.invalidate_caches()   def create_dynamic_module(name: Union[str, os...

[View in documentation](dynamic_module_utils.py_docs.md)

### `is_flash_attn`

Occurrences: 1

Context: ...                   and check_function.startswith("is_flash_attn")                         or hasattr(transformers...

[View in documentation](dynamic_module_utils.py_docs.md)

### `is_local`

Occurrences: 3

Context: ..._or_path = str(pretrained_model_name_or_path)     is_local = os.path.isdir(pretrained_model_name_or_path)   ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `is_offline_mode`

Occurrences: 2

Context: ...ME,     cached_file,     extract_commit_hash,     is_offline_mode,     logging, ) from .utils.import_utils import V...

[View in documentation](dynamic_module_utils.py_docs.md)

### `is_satisfied`

Occurrences: 3

Context: ...e and version_number is not None:                 is_satisfied = VersionComparison.from_string(delimiter)(      ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `iter_child_nodes`

Occurrences: 1

Context: ...ively visit all children         for child in ast.iter_child_nodes(node):             recursive_look_for_imports(chi...

[View in documentation](dynamic_module_utils.py_docs.md)

### `keyword`

Occurrences: 4

Context: ...t importlib.metadata import importlib.util import keyword import os import re import shutil import signal i...

[View in documentation](dynamic_module_utils.py_docs.md)

### `last_module`

Occurrences: 4

Context: ...   module_name = obj.__class__.__module__         last_module = module_name.split(".")[-1]         full_name = ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `last_slow_tok_module`

Occurrences: 2

Context: ...e = slow_tokenizer.__module__                     last_slow_tok_module = slow_tok_module_name.split(".")[-1]            ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `library_available`

Occurrences: 1

Context: ...curse into "if flash_attn_available()" or any "if library_available" blocks                         # that appears in...

[View in documentation](dynamic_module_utils.py_docs.md)

### `local`

Occurrences: 10

Context: ...r:     """     Prepares Downloads a module from a local folder or a distant repo and returns its path ins...

[View in documentation](dynamic_module_utils.py_docs.md)

### `local_files_only`

Occurrences: 13

Context: ...] = None,     revision: Optional[str] = None,     local_files_only: bool = False,     repo_type: Optional[str] = Non...

[View in documentation](dynamic_module_utils.py_docs.md)

### `local_package_version`

Occurrences: 3

Context: ...er = None, None              try:                 local_package_version = importlib.metadata.version(package_name)       ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `looked`

Occurrences: 1

Context: ...d.      Returns:         `typing.Type`: The class looked for.     """     name = os.path.normpath(module_p...

[View in documentation](dynamic_module_utils.py_docs.md)

### `missing_packages`

Occurrences: 5

Context: ....     """     imports = get_imports(filename)     missing_packages = []     for imp in imports:         try:        ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `model_name`

Occurrences: 11

Context: ...resolve_trust_remote_code(     trust_remote_code, model_name, has_local_code, has_remote_code, error_message=N...

[View in documentation](dynamic_module_utils.py_docs.md)

### `module_file`

Occurrences: 32

Context: ...ib.invalidate_caches()   def get_relative_imports(module_file: Union[str, os.PathLike]) -> list[str]:     """  ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `module_files`

Occurrences: 2

Context: ... imports to check if we need to reload it         module_files: list[Path] = [module_file] + sorted(map(Path, ge...

[View in documentation](dynamic_module_utils.py_docs.md)

### `module_from_spec`

Occurrences: 1

Context: ...dule is None:             module = importlib.util.module_from_spec(module_spec)             # insert it into sys.mod...

[View in documentation](dynamic_module_utils.py_docs.md)

### `module_hash`

Occurrences: 3

Context: ... get_relative_import_files(module_file)))         module_hash: str = hashlib.sha256(b"".join(bytes(f) + f.read_...

[View in documentation](dynamic_module_utils.py_docs.md)

### `module_name`

Occurrences: 2

Context: ...    def _set_auto_map_in_config(_config):         module_name = obj.__class__.__module__         last_module = ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `module_needed`

Occurrences: 11

Context: ...        importlib.invalidate_caches()         for module_needed in modules_needed:             module_needed = Pa...

[View in documentation](dynamic_module_utils.py_docs.md)

### `module_needed_file`

Occurrences: 3

Context: ..._file).parent / f"{module_needed}.py"             module_needed_file = os.path.join(pretrained_model_name_or_path, mod...

[View in documentation](dynamic_module_utils.py_docs.md)

### `module_path`

Occurrences: 6

Context: ..._imports.extend(get_relative_imports(f))          module_path = Path(module_file).parent         new_import_fil...

[View in documentation](dynamic_module_utils.py_docs.md)

### `module_spec`

Occurrences: 3

Context: ...ional[ModuleType] = sys.modules.get(name)         module_spec = importlib.util.spec_from_file_location(name, lo...

[View in documentation](dynamic_module_utils.py_docs.md)

### `modules_needed`

Occurrences: 3

Context: ... have all the requirements in our environment     modules_needed = check_imports(resolved_module_file)      # Now ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `my_model_directory`

Occurrences: 2

Context: ...ainedTokenizer.save_pretrained`] method, e.g., `./my_model_directory/`.          module_file (`str`):             The ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `needed_file`

Occurrences: 3

Context: ...ly and make sure they are copied as well.     for needed_file in get_relative_import_files(object_file):       ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `new_files`

Occurrences: 7

Context: ...=_commit_hash, repo_type=repo_type         )      new_files = []     try:         # Load from URL or cache if...

[View in documentation](dynamic_module_utils.py_docs.md)

### `new_import_files`

Occurrences: 2

Context: ...   module_path = Path(module_file).parent         new_import_files = [f"{str(module_path / m)}.py" for m in new_impo...

[View in documentation](dynamic_module_utils.py_docs.md)

### `new_imports`

Occurrences: 3

Context: ...relative imports     while not no_change:         new_imports = []         for f in files_to_check:            ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `new_name`

Occurrences: 10

Context: ... expected behavior if name collisions happen.     new_name = name.replace(".", "_dot_").replace("-", "_hyphe...

[View in documentation](dynamic_module_utils.py_docs.md)

### `no_change`

Occurrences: 3

Context: ...of module files a given module needs.     """     no_change = False     files_to_check = [module_file]     al...

[View in documentation](dynamic_module_utils.py_docs.md)

### `object_file`

Occurrences: 4

Context: ...     # Copy module file to the output folder.     object_file = sys.modules[obj.__module__].__file__     dest_f...

[View in documentation](dynamic_module_utils.py_docs.md)

### `package_name`

Occurrences: 3

Context: ...h>2.6.0" -> "torch", ">", "2.6.0"                 package_name, delimiter, version_number = split_package_versio...

[View in documentation](dynamic_module_utils.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...uggingface_hub import try_to_load_from_cache from packaging import version  from .utils import (     HF_MODUL...

[View in documentation](dynamic_module_utils.py_docs.md)

### `path_or_repo_id`

Occurrences: 5

Context: ...trust_remote_code   def check_python_requirements(path_or_repo_id, requirements_file="requirements.txt", **kwargs):...

[View in documentation](dynamic_module_utils.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...il import signal import sys import threading from pathlib import Path from types import ModuleType from typ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `pretrained_model_name_or_path`

Occurrences: 19

Context: ...le, class_name)   def get_cached_module_file(     pretrained_model_name_or_path: Union[str, os.PathLike],     module_file: str,  ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `prev_sig_handler`

Occurrences: 4

Context: ...te_code and TIME_OUT_REMOTE_CODE > 0:             prev_sig_handler = None             try:                 prev_sig_...

[View in documentation](dynamic_module_utils.py_docs.md)

### `read_bytes`

Occurrences: 1

Context: ..._hash: str = hashlib.sha256(b"".join(bytes(f) + f.read_bytes() for f in module_files)).hexdigest()          mo...

[View in documentation](dynamic_module_utils.py_docs.md)

### `recursive_look_for_imports`

Occurrences: 3

Context: ...s = set()      import transformers.utils      def recursive_look_for_imports(node):         if isinstance(node, ast.Try):     ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `relative_imports`

Occurrences: 3

Context: ...ad()      # Imports of the form `import .xxx`     relative_imports = re.findall(r"^\s*import\s+\.(\S+)\s*$", content...

[View in documentation](dynamic_module_utils.py_docs.md)

### `repo_id`

Occurrences: 4

Context: ...eference`     if "--" in class_reference:         repo_id, class_reference = class_reference.split("--")   ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `repo_type`

Occurrences: 12

Context: ...] = None,     local_files_only: bool = False,     repo_type: Optional[str] = None,     _commit_hash: Optional...

[View in documentation](dynamic_module_utils.py_docs.md)

### `repo_type_str`

Occurrences: 2

Context: ... "\n".join([f"- {f}" for f in new_files])         repo_type_str = "" if repo_type is None else f"{repo_type}s/"  ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `requirements_file`

Occurrences: 3

Context: ...   def check_python_requirements(path_or_repo_id, requirements_file="requirements.txt", **kwargs):     """     Tries ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `resolve_trust_remote_code`

Occurrences: 1

Context: ...s model."     )   TIME_OUT_REMOTE_CODE = 15   def resolve_trust_remote_code(     trust_remote_code, model_name, has_local_cod...

[View in documentation](dynamic_module_utils.py_docs.md)

### `resolved_module_file`

Occurrences: 7

Context: ... Load from URL or cache if already cached         resolved_module_file = cached_file(             pretrained_model_name_...

[View in documentation](dynamic_module_utils.py_docs.md)

### `save_pretrained`

Occurrences: 2

Context: ...ed using the               [`~PreTrainedTokenizer.save_pretrained`] method, e.g., `./my_model_directory/`.         ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `shutil`

Occurrences: 6

Context: ...ib.util import keyword import os import re import shutil import signal import sys import threading from pa...

[View in documentation](dynamic_module_utils.py_docs.md)

### `signal`

Occurrences: 11

Context: ... keyword import os import re import shutil import signal import sys import threading from pathlib import P...

[View in documentation](dynamic_module_utils.py_docs.md)

### `slow_tok_module_name`

Occurrences: 2

Context: ...(obj, "slow_tokenizer_class")                     slow_tok_module_name = slow_tokenizer.__module__                     l...

[View in documentation](dynamic_module_utils.py_docs.md)

### `slow_tokenizer`

Occurrences: 3

Context: ...er_class", None) is not None:                     slow_tokenizer = getattr(obj, "slow_tokenizer_class")           ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `slow_tokenizer_class`

Occurrences: 6

Context: ...         if "Tokenizer" in full_name:             slow_tokenizer_class = None             fast_tokenizer_class = None   ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `spec_from_file_location`

Occurrences: 1

Context: ...es.get(name)         module_spec = importlib.util.spec_from_file_location(name, location=module_file)          # Hash the m...

[View in documentation](dynamic_module_utils.py_docs.md)

### `split_package_version`

Occurrences: 2

Context: ...rom .utils.import_utils import VersionComparison, split_package_version   logger = logging.get_logger(__name__)  # pylint...

[View in documentation](dynamic_module_utils.py_docs.md)

### `submodule_path`

Occurrences: 13

Context: ...ule     create_dynamic_module(full_submodule)     submodule_path = Path(HF_MODULES_CACHE) / full_submodule     if ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `this`

Occurrences: 12

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](dynamic_module_utils.py_docs.md)

### `threading`

Occurrences: 2

Context: ... re import shutil import signal import sys import threading from pathlib import Path from types import Module...

[View in documentation](dynamic_module_utils.py_docs.md)

### `top_module`

Occurrences: 6

Context: ...         for alias in node.names:                 top_module = alias.name.split(".")[0]                 if top...

[View in documentation](dynamic_module_utils.py_docs.md)

### `transformers.utils`

Occurrences: 3

Context: ...f.read()     imported_modules = set()      import transformers.utils      def recursive_look_for_imports(node):       ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `trust_remote_code`

Occurrences: 16

Context: ... local "         "machine. Please set the option `trust_remote_code=True` to permit loading of this model."     )   T...

[View in documentation](dynamic_module_utils.py_docs.md)

### `try_to_load_from_cache`

Occurrences: 2

Context: ...Any, Optional, Union  from huggingface_hub import try_to_load_from_cache from packaging import version  from .utils import...

[View in documentation](dynamic_module_utils.py_docs.md)

### `types`

Occurrences: 1

Context: ...ys import threading from pathlib import Path from types import ModuleType from typing import Any, Optiona...

[View in documentation](dynamic_module_utils.py_docs.md)

### `typing`

Occurrences: 3

Context: ...lib import Path from types import ModuleType from typing import Any, Optional, Union  from huggingface_hub...

[View in documentation](dynamic_module_utils.py_docs.md)

### `upstream_repo`

Occurrences: 4

Context: ..._local_code, has_remote_code, error_message=None, upstream_repo=None ):     """     Resolves the `trust_remote_co...

[View in documentation](dynamic_module_utils.py_docs.md)

### `version`

Occurrences: 7

Context: ...port try_to_load_from_cache from packaging import version  from .utils import (     HF_MODULES_CACHE,     T...

[View in documentation](dynamic_module_utils.py_docs.md)

### `version_number`

Occurrences: 4

Context: ... "2.6.0"                 package_name, delimiter, version_number = split_package_version(requirement)             ...

[View in documentation](dynamic_module_utils.py_docs.md)

### `would`

Occurrences: 2

Context: ...tor used in module names, replacing `\W` with `_` would create too many collisions.     # Once a module i...

[View in documentation](dynamic_module_utils.py_docs.md)

