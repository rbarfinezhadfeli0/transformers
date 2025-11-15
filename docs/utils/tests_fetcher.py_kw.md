# Keywords: tests_fetcher.py

**File**: `utils/tests_fetcher.py`
**Keywords extracted**: 196

---

## Keyword Index

### `.xxx`

Occurrences: 2

Context: ...s+([^\n]+) -> Line only contains from transformers.xxx import yyy and we catch #           .xxx and yyy ...

[View in documentation](tests_fetcher.py_docs.md)

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--output_file...

[View in documentation](tests_fetcher.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](tests_fetcher.py_docs.md)

### `IMPORTANT_MODELS`

Occurrences: 2

Context: ...ed by `filter_tests`. from important_files import IMPORTANT_MODELS   PATH_TO_REPO = Path(__file__).parent.parent.res...

[View in documentation](tests_fetcher.py_docs.md)

### `KeyError`

Occurrences: 1

Context: ...rect_deps:                     raise ValueError(f"KeyError:{d}. From {m}")                 new_deps = set(di...

[View in documentation](tests_fetcher.py_docs.md)

### `Path`

Occurrences: 11

Context: ...textlib import contextmanager from pathlib import Path  from git import Repo  # List here the models not...

[View in documentation](tests_fetcher.py_docs.md)

### `PathLike`

Occurrences: 1

Context: ...ers.      Args:         output_file (`str` or `os.PathLike`): The path to the output file of the tests fetch...

[View in documentation](tests_fetcher.py_docs.md)

### `Repo`

Occurrences: 15

Context: ...manager from pathlib import Path  from git import Repo  # List here the models not to be filtered by `fi...

[View in documentation](tests_fetcher.py_docs.md)

### `SageMaker`

Occurrences: 1

Context: ...os.path.sep)[1] != "repo_utils"]         # Remove SageMaker tests         test_files_to_run = [f for f in tes...

[View in documentation](tests_fetcher.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...f d not in direct_deps:                     raise ValueError(f"KeyError:{d}. From {m}")                 new_de...

[View in documentation](tests_fetcher.py_docs.md)

### `_print_list`

Occurrences: 5

Context: ...for module, tests in test_map.items()     }   def _print_list(l) -> str:     """     Pretty print a list of ele...

[View in documentation](tests_fetcher.py_docs.md)

### `a_path`

Occurrences: 9

Context: ...    elif diff_obj.change_type == "D" and diff_obj.a_path.endswith(".py"):                 code_diff.append...

[View in documentation](tests_fetcher.py_docs.md)

### `add_argument`

Occurrences: 6

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--output_file", type=str, default="test...

[View in documentation](tests_fetcher.py_docs.md)

### `all_edges`

Occurrences: 4

Context: ...     return tree   def print_tree_deps_of(module, all_edges=None):     """     Prints the tree of modules dep...

[View in documentation](tests_fetcher.py_docs.md)

### `all_eges`

Occurrences: 1

Context: ... will be the root of the subtree we want.         all_eges (`List[Tuple[str, str]]`, *optional*):           ...

[View in documentation](tests_fetcher.py_docs.md)

### `all_examples`

Occurrences: 4

Context: ...it later).     """     test_example_deps = {}     all_examples = []      test_files = list((PATH_TO_EXAMPLES / "...

[View in documentation](tests_fetcher.py_docs.md)

### `all_modules`

Occurrences: 17

Context: ...module and test files.     """     cache = {}     all_modules = list(PATH_TO_TRANSFORMERS.glob("**/*.py"))     ...

[View in documentation](tests_fetcher.py_docs.md)

### `all_test_files`

Occurrences: 2

Context: ...th):     os.makedirs(out_path, exist_ok=True)     all_test_files = "\n".join(full_test_list)     for job_name, _fi...

[View in documentation](tests_fetcher.py_docs.md)

### `all_test_files_to_run`

Occurrences: 2

Context: ...ting(repo, repo.head.commit, parent_commits)      all_test_files_to_run = get_all_doctest_files()      # Add to the test ...

[View in documentation](tests_fetcher.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...etcher.py --diff_with_last_commit ``` """  import argparse import collections import glob import json import...

[View in documentation](tests_fetcher.py_docs.md)

### `b_path`

Occurrences: 12

Context: ...      if diff_obj.change_type == "A" and diff_obj.b_path.endswith(".py"):                 code_diff.append...

[View in documentation](tests_fetcher.py_docs.md)

### `base_commit`

Occurrences: 11

Context: ...  return sorted(files)   def get_diff(repo: Repo, base_commit: str, commits: list[str]) -> list[str]:     """  ...

[View in documentation](tests_fetcher.py_docs.md)

### `bert_japanese`

Occurrences: 1

Context: ...kenizers": r"tests/models/.*/test_tokenization_(?=bert_japanese|openai|clip).*",     # "repo_utils": r"tests/[^mo...

[View in documentation](tests_fetcher.py_docs.md)

### `branching_commit`

Occurrences: 4

Context: ...n)   def get_new_doctest_files(repo, base_commit, branching_commit) -> list[str]:     """     Get the list of files ...

[View in documentation](tests_fetcher.py_docs.md)

### `branching_commits`

Occurrences: 6

Context: ..."Current head is at {repo.head.commit}")          branching_commits = repo.merge_base(repo.refs.main, repo.head)     ...

[View in documentation](tests_fetcher.py_docs.md)

### `branching_point`

Occurrences: 6

Context: ...rn tests   def diff_is_docstring_only(repo: Repo, branching_point: str, filename: str) -> bool:     """     Check i...

[View in documentation](tests_fetcher.py_docs.md)

### `change_type`

Occurrences: 5

Context: ...ways add new python files             if diff_obj.change_type == "A" and diff_obj.b_path.endswith(".py"):      ...

[View in documentation](tests_fetcher.py_docs.md)

### `checkout_commit`

Occurrences: 5

Context: ...ELS_TO_TRIGGER_FULL_CI = 30   @contextmanager def checkout_commit(repo: Repo, commit_id: str):     """     Context ...

[View in documentation](tests_fetcher.py_docs.md)

### `clean_code`

Occurrences: 3

Context: ...ly:         repo.git.checkout(current_head)   def clean_code(content: str) -> str:     """     Remove docstrin...

[View in documentation](tests_fetcher.py_docs.md)

### `code_diff`

Occurrences: 11

Context: ...only`).     """     print("\n### DIFF ###\n")     code_diff = []     for commit in commits:         for diff_...

[View in documentation](tests_fetcher.py_docs.md)

### `collections`

Occurrences: 2

Context: ..._with_last_commit ``` """  import argparse import collections import glob import json import os import re from ...

[View in documentation](tests_fetcher.py_docs.md)

### `command_search`

Occurrences: 3

Context: ...alse, "no_filter": False, "test_all": False}      command_search = re.search(r"\[([^\]]*)\]", commit_message)     ...

[View in documentation](tests_fetcher.py_docs.md)

### `commit_flags`

Occurrences: 7

Context: ...cted) >= NUM_MODELS_TO_TRIGGER_FULL_CI         or commit_flags["test_all"]     ):         test_files_to_run = gl...

[View in documentation](tests_fetcher.py_docs.md)

### `commit_id`

Occurrences: 3

Context: ...  @contextmanager def checkout_commit(repo: Repo, commit_id: str):     """     Context manager that checks ou...

[View in documentation](tests_fetcher.py_docs.md)

### `commit_message`

Occurrences: 6

Context: ...(" ".join(test_files))   def parse_commit_message(commit_message: str) -> dict[str, bool]:     """     Parses the ...

[View in documentation](tests_fetcher.py_docs.md)

### `common_keys`

Occurrences: 2

Context: ...= old_keys.symmetric_difference(new_keys)         common_keys = old_keys.intersection(new_keys)         # if bo...

[View in documentation](tests_fetcher.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ... import glob import json import os import re from contextlib import contextmanager from pathlib import Path  f...

[View in documentation](tests_fetcher.py_docs.md)

### `contextmanager`

Occurrences: 2

Context: ...t json import os import re from contextlib import contextmanager from pathlib import Path  from git import Repo  #...

[View in documentation](tests_fetcher.py_docs.md)

### `create_circleci_config`

Occurrences: 1

Context: ...n modified_files for x in ["setup.py", ".circleci/create_circleci_config.py"])         or not filter_models         and le...

[View in documentation](tests_fetcher.py_docs.md)

### `create_module_to_test_map`

Occurrences: 2

Context: ...st(set(deps) - {m})      return reverse_map   def create_module_to_test_map(     reverse_map: dict[str, list[str]] | None = N...

[View in documentation](tests_fetcher.py_docs.md)

### `create_reverse_dependency_map`

Occurrences: 4

Context: ...     return test_example_deps, all_examples   def create_reverse_dependency_map() -> dict[str, list[str]]:     """     Create the...

[View in documentation](tests_fetcher.py_docs.md)

### `create_reverse_dependency_tree`

Occurrences: 3

Context: ...ules = new_modules      return dependencies   def create_reverse_dependency_tree() -> list[tuple[str, str]]:     """     Create a ...

[View in documentation](tests_fetcher.py_docs.md)

### `create_test_list_from_filter`

Occurrences: 2

Context: ... RUN ###\n{_print_list(test_files_to_run)}")      create_test_list_from_filter(test_files_to_run, out_path="test_preparation/") ...

[View in documentation](tests_fetcher.py_docs.md)

### `current_head`

Occurrences: 2

Context: ... checkout inside the context manager.     """     current_head = repo.head.commit if repo.head.is_detached else ...

[View in documentation](tests_fetcher.py_docs.md)

### `define_import_structure`

Occurrences: 6

Context: ...ey]["model_classes"])          # Add imports via `define_import_structure` after the #35167 as we remove explicit import in...

[View in documentation](tests_fetcher.py_docs.md)

### `dep_parts`

Occurrences: 5

Context: ...vel += 1          if len(module) > 0:             dep_parts = module_parts[: len(module_parts) - level] + mod...

[View in documentation](tests_fetcher.py_docs.md)

### `diff_contains_doc_examples`

Occurrences: 2

Context: ...turn old_content_clean == new_content_clean   def diff_contains_doc_examples(repo: Repo, branching_point: str, filename: str) ...

[View in documentation](tests_fetcher.py_docs.md)

### `diff_is_docstring_only`

Occurrences: 3

Context: ...odel_test_folders + tests      return tests   def diff_is_docstring_only(repo: Repo, branching_point: str, filename: str) ...

[View in documentation](tests_fetcher.py_docs.md)

### `diff_obj`

Occurrences: 29

Context: ..._diff = []     for commit in commits:         for diff_obj in commit.diff(base_commit):             # We alw...

[View in documentation](tests_fetcher.py_docs.md)

### `diff_with_last_commit`

Occurrences: 23

Context: ...commit):  ```bash python utils/tests_fetcher.py --diff_with_last_commit ``` """  import argparse import collections impor...

[View in documentation](tests_fetcher.py_docs.md)

### `direct_deps`

Occurrences: 11

Context: ...mpute the direct dependencies of all modules.     direct_deps = {m: get_module_dependencies(m, cache=cache) for...

[View in documentation](tests_fetcher.py_docs.md)

### `direct_imports`

Occurrences: 5

Context: ...]))      # Let's continue with direct imports     direct_imports = _re_single_line_direct_imports.findall(content)...

[View in documentation](tests_fetcher.py_docs.md)

### `doctest_file`

Occurrences: 3

Context: ...test_list = get_doctest_files()     else:         doctest_file = []      print(f"\n### DOCTEST TO RUN ###\n{_pri...

[View in documentation](tests_fetcher.py_docs.md)

### `doctest_list`

Occurrences: 6

Context: ...o utils tests should be run or not.             - doctest_list.txt: The list of doctests to run.          diff_w...

[View in documentation](tests_fetcher.py_docs.md)

### `end_edges`

Occurrences: 2

Context: ...s}          for start in start_edges:             end_edges = {edge[1] for edge in edges if edge[0] == start}...

[View in documentation](tests_fetcher.py_docs.md)

### `example_deps`

Occurrences: 2

Context: ... = {}     # Start from the example deps init.     example_deps, examples = init_test_examples_dependencies()    ...

[View in documentation](tests_fetcher.py_docs.md)

### `examples_test_list`

Occurrences: 1

Context: ...ed in the same             folder:              - examples_test_list.txt: The list of examples tests to run.          ...

[View in documentation](tests_fetcher.py_docs.md)

### `examples_torch`

Occurrences: 1

Context: ...ure extractors, image processors, processors     "examples_torch": r"examples/pytorch/.*test_.*",     "tests_exoti...

[View in documentation](tests_fetcher.py_docs.md)

### `exist_ok`

Occurrences: 1

Context: ...l_test_list, out_path):     os.makedirs(out_path, exist_ok=True)     all_test_files = "\n".join(full_test_li...

[View in documentation](tests_fetcher.py_docs.md)

### `extract_imports`

Occurrences: 4

Context: ...transformers(\S*)\s+import\s+\(([^\)]+)\)")   def extract_imports(module_fname: str, cache: dict[str, list[str]] | ...

[View in documentation](tests_fetcher.py_docs.md)

### `fetch_all`

Occurrences: 2

Context: ...t=None,     )     parser.add_argument(         "--fetch_all",         action="store_true",         help="Will...

[View in documentation](tests_fetcher.py_docs.md)

### `file_name`

Occurrences: 3

Context: ...ame, _filter in JOB_TO_TEST_FILE.items():         file_name = os.path.join(out_path, f"{job_name}_test_list.t...

[View in documentation](tests_fetcher.py_docs.md)

### `files_to_test`

Occurrences: 4

Context: ...)         if job_name == "tests_hub":             files_to_test = ["tests"]         else:             files_to_te...

[View in documentation](tests_fetcher.py_docs.md)

### `filter_models`

Occurrences: 13

Context: ...are impacted. # This variable has effect only if `filter_models=False`. NUM_MODELS_TO_TRIGGER_FULL_CI = 30   @con...

[View in documentation](tests_fetcher.py_docs.md)

### `filter_tests`

Occurrences: 8

Context: ...po  # List here the models not to be filtered by `filter_tests`. from important_files import IMPORTANT_MODELS   ...

[View in documentation](tests_fetcher.py_docs.md)

### `filtered_tests`

Occurrences: 3

Context: ...!     def filter_tests(tests, module=""):         filtered_tests = []         for t in tests:             if (    ...

[View in documentation](tests_fetcher.py_docs.md)

### `final_vertices`

Occurrences: 3

Context: ...dges) > 0:         tree.append(new_edges)         final_vertices = list({edge[1] for edge in new_edges})         v...

[View in documentation](tests_fetcher.py_docs.md)

### `find_all`

Occurrences: 2

Context: ...to a new line. We can't just put \n here or using find_all on this re will only catch every #           othe...

[View in documentation](tests_fetcher.py_docs.md)

### `from`

Occurrences: 39

Context: ...he last commit. On a PR, this takes all the files from the branching point to the current commit (so all...

[View in documentation](tests_fetcher.py_docs.md)

### `full_test_list`

Occurrences: 2

Context: ...est_.*\.py", }   def create_test_list_from_filter(full_test_list, out_path):     os.makedirs(out_path, exist_ok=Tr...

[View in documentation](tests_fetcher.py_docs.md)

### `get_all_doctest_files`

Occurrences: 2

Context: ...in any doc example.")      return code_diff   def get_all_doctest_files() -> list[str]:     """     Return the complete l...

[View in documentation](tests_fetcher.py_docs.md)

### `get_all_tests`

Occurrences: 1

Context: ...d(line)     return "\n".join(lines_to_keep)   def get_all_tests() -> list[str]:     """     Walks the `tests` fol...

[View in documentation](tests_fetcher.py_docs.md)

### `get_diff`

Occurrences: 3

Context: ....sep}py", ".py"))      return sorted(files)   def get_diff(repo: Repo, base_commit: str, commits: list[str])...

[View in documentation](tests_fetcher.py_docs.md)

### `get_diff_for_doctesting`

Occurrences: 3

Context: ...iff(repo, repo.head.commit, parent_commits)   def get_diff_for_doctesting(repo: Repo, base_commit: str, commits: list[str])...

[View in documentation](tests_fetcher.py_docs.md)

### `get_doctest_files`

Occurrences: 2

Context: ...eturn sorted(removed_content)     return []   def get_doctest_files(diff_with_last_commit: bool = False) -> list[str]...

[View in documentation](tests_fetcher.py_docs.md)

### `get_impacted_files_from_tiny_model_summary`

Occurrences: 2

Context: ...turn old_content_clean != new_content_clean   def get_impacted_files_from_tiny_model_summary(diff_with_last_commit: bool = False) -> list[str]...

[View in documentation](tests_fetcher.py_docs.md)

### `get_modified_python_files`

Occurrences: 2

Context: ...pend(diff_obj.a_path)      return code_diff   def get_modified_python_files(diff_with_last_commit: bool = False) -> list[str]...

[View in documentation](tests_fetcher.py_docs.md)

### `get_module_dependencies`

Occurrences: 4

Context: ...e[module_fname] = result      return result   def get_module_dependencies(module_fname: str, cache: dict[str, list[str]] | ...

[View in documentation](tests_fetcher.py_docs.md)

### `get_new_doctest_files`

Occurrences: 2

Context: ...sted]      return sorted(test_files_to_run)   def get_new_doctest_files(repo, base_commit, branching_commit) -> list[str]...

[View in documentation](tests_fetcher.py_docs.md)

### `get_tree_starting_at`

Occurrences: 2

Context: ... cache=cache)]      return list(set(edges))   def get_tree_starting_at(module: str, edges: list[tuple[str, str]]) -> lis...

[View in documentation](tests_fetcher.py_docs.md)

### `glob`

Occurrences: 15

Context: ...`` """  import argparse import collections import glob import json import os import re from contextlib i...

[View in documentation](tests_fetcher.py_docs.md)

### `has_many_models`

Occurrences: 2

Context: ...en(list(PATH_TO_TESTS.glob("models/*")))      def has_many_models(tests):         # We filter to core models when a...

[View in documentation](tests_fetcher.py_docs.md)

### `impacted_files`

Occurrences: 8

Context: ...reverse_map = create_reverse_dependency_map()     impacted_files = modified_files.copy()     for f in modified_fil...

[View in documentation](tests_fetcher.py_docs.md)

### `impacted_model_classes`

Occurrences: 3

Context: ...add(key)          # get the model classes         impacted_model_classes = []         for key in keys_with_diff:          ...

[View in documentation](tests_fetcher.py_docs.md)

### `import_parts`

Occurrences: 2

Context: ...   for module, imports in direct_imports:         import_parts = module.split(".")[1:]  # ignore the name of the...

[View in documentation](tests_fetcher.py_docs.md)

### `import_utils`

Occurrences: 2

Context: ... in `__init__.py`         from transformers.utils.import_utils import define_import_structure          reversed_...

[View in documentation](tests_fetcher.py_docs.md)

### `important_files`

Occurrences: 1

Context: ...models not to be filtered by `filter_tests`. from important_files import IMPORTANT_MODELS   PATH_TO_REPO = Path(__f...

[View in documentation](tests_fetcher.py_docs.md)

### `imported_module`

Occurrences: 4

Context: ...module_parts[: len(module_parts) - level]         imported_module = os.path.sep.join(dep_parts)         imported_mo...

[View in documentation](tests_fetcher.py_docs.md)

### `imported_modules`

Occurrences: 8

Context: ..._parts = str(module_fname).split(os.path.sep)     imported_modules = []      # Let's start with relative imports    ...

[View in documentation](tests_fetcher.py_docs.md)

### `infer_tests_to_run`

Occurrences: 2

Context: ...    return "\n".join([f"- {f}" for f in l])   def infer_tests_to_run(     output_file: str, diff_with_last_commit: boo...

[View in documentation](tests_fetcher.py_docs.md)

### `init_test_examples_dependencies`

Occurrences: 2

Context: ...to help build lines.         print(line[0])   def init_test_examples_dependencies() -> tuple[dict[str, list[str]], list[str]]:     ...

[View in documentation](tests_fetcher.py_docs.md)

### `is_detached`

Occurrences: 2

Context: ...     current_head = repo.head.commit if repo.head.is_detached else repo.head.ref      try:         repo.git.che...

[View in documentation](tests_fetcher.py_docs.md)

### `is_dir`

Occurrences: 3

Context: ... = sorted([f for f in tests if (PATH_TO_REPO / f).is_dir() or f.startswith("tests/test_")])      # model s...

[View in documentation](tests_fetcher.py_docs.md)

### `is_file`

Occurrences: 4

Context: ...:         if (PATH_TO_REPO / f"{module_file}.py").is_file():             module_file = f"{module_file}.py" ...

[View in documentation](tests_fetcher.py_docs.md)

### `is_main_branch`

Occurrences: 2

Context: ...      print("Force-launching all tests")          is_main_branch = not repo.head.is_detached and repo.head.ref == ...

[View in documentation](tests_fetcher.py_docs.md)

### `is_test`

Occurrences: 2

Context: ... test (taking test examples into account)     def is_test(fname):         if fname.startswith("tests"):    ...

[View in documentation](tests_fetcher.py_docs.md)

### `job_name`

Occurrences: 4

Context: ...ll_test_files = "\n".join(full_test_list)     for job_name, _filter in JOB_TO_TEST_FILE.items():         fil...

[View in documentation](tests_fetcher.py_docs.md)

### `json`

Occurrences: 10

Context: ...rt argparse import collections import glob import json import os import re from contextlib import contex...

[View in documentation](tests_fetcher.py_docs.md)

### `json_output_file`

Occurrences: 1

Context: ...to run"     )     parser.add_argument(         "--json_output_file",         type=str,         default="test_map.jso...

[View in documentation](tests_fetcher.py_docs.md)

### `keep_doc_examples_only`

Occurrences: 3

Context: ...d(line)     return "\n".join(lines_to_keep)   def keep_doc_examples_only(content: str) -> str:     """     Remove everythi...

[View in documentation](tests_fetcher.py_docs.md)

### `keys_with_diff`

Occurrences: 3

Context: ...ent.keys())          # get the difference         keys_with_diff = old_keys.symmetric_difference(new_keys)        ...

[View in documentation](tests_fetcher.py_docs.md)

### `line_to_be_printed`

Occurrences: 1

Context: ...es)      # The list of lines is a list of tuples (line_to_be_printed, module)     # Keeping the modules lets us know w...

[View in documentation](tests_fetcher.py_docs.md)

### `lines_to_keep`

Occurrences: 6

Context: ...[::2])      # Remove empty lines and comments     lines_to_keep = []     for line in content.split("\n"):        ...

[View in documentation](tests_fetcher.py_docs.md)

### `md_files`

Occurrences: 2

Context: ...REPO)) for x in PATH_TO_REPO.glob("**/*.py")]     md_files = [str(x.relative_to(PATH_TO_REPO)) for x in PATH...

[View in documentation](tests_fetcher.py_docs.md)

### `merge_base`

Occurrences: 3

Context: ...s at {repo.head.commit}")          commits = repo.merge_base(repo.refs.main, repo.head)         for commit in ...

[View in documentation](tests_fetcher.py_docs.md)

### `model_class`

Occurrences: 2

Context: ... the corresponding modeling file path         for model_class in impacted_model_classes:             module = r...

[View in documentation](tests_fetcher.py_docs.md)

### `model_classes`

Occurrences: 1

Context: ...  impacted_model_classes.extend(new_content[key]["model_classes"])          # Add imports via `define_import_stru...

[View in documentation](tests_fetcher.py_docs.md)

### `model_impacted`

Occurrences: 3

Context: ...D FILES ###\n{_print_list(impacted_files)}")      model_impacted = {"/".join(x.split("/")[:3]) for x in impacted_f...

[View in documentation](tests_fetcher.py_docs.md)

### `model_test_folders`

Occurrences: 6

Context: .../test_")])      # model specific test folders     model_test_folders = os.listdir(PATH_TO_TESTS / "models")     model_...

[View in documentation](tests_fetcher.py_docs.md)

### `model_tests`

Occurrences: 2

Context: ...e impacts more than half the model tests.         model_tests = {Path(t).parts[2] for t in tests if t.startswit...

[View in documentation](tests_fetcher.py_docs.md)

### `modified_files`

Occurrences: 8

Context: ...      tests.     """     if not test_all:         modified_files = get_modified_python_files(diff_with_last_commit...

[View in documentation](tests_fetcher.py_docs.md)

### `module`

Occurrences: 67

Context: ...n. This is done by looking at the imports in each module and test file: if module A imports module B, then...

[View in documentation](tests_fetcher.py_docs.md)

### `module_file`

Occurrences: 9

Context: ... a python file or a folder with an init).     for module_file, imports in imported_modules:         if (PATH_TO...

[View in documentation](tests_fetcher.py_docs.md)

### `module_fname`

Occurrences: 14

Context: ...)\s+import\s+\(([^\)]+)\)")   def extract_imports(module_fname: str, cache: dict[str, list[str]] | None = None) ...

[View in documentation](tests_fetcher.py_docs.md)

### `module_parts`

Occurrences: 5

Context: ...fmt: skip     content = "".join(splits[::2])      module_parts = str(module_fname).split(os.path.sep)     import...

[View in documentation](tests_fetcher.py_docs.md)

### `multiline_direct_imports`

Occurrences: 2

Context: ...ts_ignore" not in imp and imp.strip() != "("]     multiline_direct_imports = _re_multi_line_direct_imports.findall(content) ...

[View in documentation](tests_fetcher.py_docs.md)

### `multiline_relative_imports`

Occurrences: 2

Context: ...nore" not in imp and imp.strip() != "("     ]     multiline_relative_imports = _re_multi_line_relative_imports.findall(content...

[View in documentation](tests_fetcher.py_docs.md)

### `my_model`

Occurrences: 4

Context: ...ied in the argument `module`) of the form `models/my_model` (i.e. starting with it),     # we always keep th...

[View in documentation](tests_fetcher.py_docs.md)

### `new_content`

Occurrences: 12

Context: ... / filename, "r", encoding="utf-8") as f:         new_content = f.read()      old_content_clean = clean_code(ol...

[View in documentation](tests_fetcher.py_docs.md)

### `new_content_clean`

Occurrences: 4

Context: ...  old_content_clean = clean_code(old_content)     new_content_clean = clean_code(new_content)      return old_content...

[View in documentation](tests_fetcher.py_docs.md)

### `new_deps`

Occurrences: 3

Context: ...eError(f"KeyError:{d}. From {m}")                 new_deps = set(direct_deps[d]) - set(direct_deps[m])      ...

[View in documentation](tests_fetcher.py_docs.md)

### `new_edges`

Occurrences: 5

Context: ...l], ...]     """     vertices_seen = [module]     new_edges = [edge for edge in edges if edge[0] == module an...

[View in documentation](tests_fetcher.py_docs.md)

### `new_imported_modules`

Occurrences: 6

Context: ...find where our objects come from.                 new_imported_modules = dict(extract_imports(module, cache=cache))     ...

[View in documentation](tests_fetcher.py_docs.md)

### `new_imported_modules_from_import_structure`

Occurrences: 4

Context: ...tructure          reversed_structure = {}         new_imported_modules_from_import_structure = define_import_structure("src/transformers/__ini...

[View in documentation](tests_fetcher.py_docs.md)

### `new_imports`

Occurrences: 4

Context: ...ential_new_item)                  for new_module, new_imports in new_imported_modules.items():                 ...

[View in documentation](tests_fetcher.py_docs.md)

### `new_keys`

Occurrences: 4

Context: ...       old_keys = set(old_content.keys())         new_keys = set(new_content.keys())          # get the diff...

[View in documentation](tests_fetcher.py_docs.md)

### `new_module`

Occurrences: 3

Context: ...].append(potential_new_item)                  for new_module, new_imports in new_imported_modules.items():    ...

[View in documentation](tests_fetcher.py_docs.md)

### `new_modules`

Occurrences: 3

Context: ... go.     while len(imported_modules) > 0:         new_modules = []         for module, imports in imported_modu...

[View in documentation](tests_fetcher.py_docs.md)

### `new_test_files`

Occurrences: 2

Context: ...removed entry from "utils/not_doctested.txt".     new_test_files = get_new_doctest_files(repo, repo.head.commit, r...

[View in documentation](tests_fetcher.py_docs.md)

### `no_filter`

Occurrences: 6

Context: ..._message is None:         return {"skip": False, "no_filter": False, "test_all": False}      command_search =...

[View in documentation](tests_fetcher.py_docs.md)

### `not_doctested`

Occurrences: 11

Context: ...src/` or `docs/source/en/` that are not in `utils/not_doctested.txt`.      Returns:         `List[str]`: The comp...

[View in documentation](tests_fetcher.py_docs.md)

### `num_model_tests`

Occurrences: 2

Context: ...ith the filtering if `filter_models` is True.     num_model_tests = len(list(PATH_TO_TESTS.glob("models/*")))      ...

[View in documentation](tests_fetcher.py_docs.md)

### `old_content`

Occurrences: 11

Context: ...ilename, "r", encoding="utf-8") as f:             old_content = f.read()      with open(folder / filename, "r",...

[View in documentation](tests_fetcher.py_docs.md)

### `old_content_clean`

Occurrences: 4

Context: ...utf-8") as f:         new_content = f.read()      old_content_clean = clean_code(old_content)     new_content_clean =...

[View in documentation](tests_fetcher.py_docs.md)

### `old_keys`

Occurrences: 3

Context: ...   new_content = json.loads(new_content)          old_keys = set(old_content.keys())         new_keys = set(...

[View in documentation](tests_fetcher.py_docs.md)

### `original_imports`

Occurrences: 2

Context: ...                else:                             original_imports = new_imported_modules[_module]                  ...

[View in documentation](tests_fetcher.py_docs.md)

### `out_path`

Occurrences: 4

Context: ...  create_test_list_from_filter(test_files_to_run, out_path="test_preparation/")     if len(test_files_to_run...

[View in documentation](tests_fetcher.py_docs.md)

### `output_file`

Occurrences: 12

Context: ...- {f}" for f in l])   def infer_tests_to_run(     output_file: str, diff_with_last_commit: bool = False, filter...

[View in documentation](tests_fetcher.py_docs.md)

### `parent_commits`

Occurrences: 6

Context: ...  print(f"main is at {repo.head.commit}")         parent_commits = repo.head.commit.parents         for commit in ...

[View in documentation](tests_fetcher.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ....",         default=None,     )     args = parser.parse_args()     if args.print_dependencies_of is not None: ...

[View in documentation](tests_fetcher.py_docs.md)

### `parse_commit_message`

Occurrences: 2

Context: ...as f:         f.write(" ".join(test_files))   def parse_commit_message(commit_message: str) -> dict[str, bool]:     """ ...

[View in documentation](tests_fetcher.py_docs.md)

### `path_to_module`

Occurrences: 3

Context: ...efts, they may be a submodule                     path_to_module = PATH_TO_REPO / module.replace("__init__.py", ""...

[View in documentation](tests_fetcher.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...ort re from contextlib import contextmanager from pathlib import Path  from git import Repo  # List here th...

[View in documentation](tests_fetcher.py_docs.md)

### `paths`

Occurrences: 2

Context: ...# Import Structure returns _module keys as import paths rather than local paths                         #...

[View in documentation](tests_fetcher.py_docs.md)

### `pipelines_torch`

Occurrences: 1

Context: ....*test.*", TODO later on we might want to do     "pipelines_torch": r"tests/models/.*/test_modeling_.*",     "tests...

[View in documentation](tests_fetcher.py_docs.md)

### `potential_new_item`

Occurrences: 3

Context: ..._modules[_module]                             for potential_new_item in list(_imports):                               ...

[View in documentation](tests_fetcher.py_docs.md)

### `print_dependencies_of`

Occurrences: 3

Context: ...ests.",     )     parser.add_argument(         "--print_dependencies_of",         type=str,         help="Will only print...

[View in documentation](tests_fetcher.py_docs.md)

### `print_tree_deps_of`

Occurrences: 2

Context: ..." not in edge[1]         ]      return tree   def print_tree_deps_of(module, all_edges=None):     """     Prints the t...

[View in documentation](tests_fetcher.py_docs.md)

### `py_files`

Occurrences: 2

Context: ...rkdown files on which we run doctest.     """     py_files = [str(x.relative_to(PATH_TO_REPO)) for x in PATH...

[View in documentation](tests_fetcher.py_docs.md)

### `relative_imports`

Occurrences: 5

Context: ...= []      # Let's start with relative imports     relative_imports = _re_single_line_relative_imports.findall(conten...

[View in documentation](tests_fetcher.py_docs.md)

### `relative_to`

Occurrences: 8

Context: ...ich we run doctest.     """     py_files = [str(x.relative_to(PATH_TO_REPO)) for x in PATH_TO_REPO.glob("**/*.p...

[View in documentation](tests_fetcher.py_docs.md)

### `removed_content`

Occurrences: 2

Context: ...Compute the removed lines and return them         removed_content = {x.split(" ")[0] for x in old_content.split("\n...

[View in documentation](tests_fetcher.py_docs.md)

### `repo_utils`

Occurrences: 4

Context: ... test_files_to_run if f.split(os.path.sep)[1] != "repo_utils"]         # Remove SageMaker tests         test_f...

[View in documentation](tests_fetcher.py_docs.md)

### `reverse_dependency_map`

Occurrences: 1

Context: ...ist[str]]:     """     Extract the tests from the reverse_dependency_map and potentially filters the model tests.      Arg...

[View in documentation](tests_fetcher.py_docs.md)

### `reverse_map`

Occurrences: 15

Context: ...      # Finally we can build the reverse map.     reverse_map = collections.defaultdict(list)     for m in all_...

[View in documentation](tests_fetcher.py_docs.md)

### `reversed_structure`

Occurrences: 3

Context: ...ort_utils import define_import_structure          reversed_structure = {}         new_imported_modules_from_import_str...

[View in documentation](tests_fetcher.py_docs.md)

### `slow_documentation_tests`

Occurrences: 3

Context: ...ow doctest tests on CircleCI     with open("utils/slow_documentation_tests.txt") as fp:         slow_documentation_tests = s...

[View in documentation](tests_fetcher.py_docs.md)

### `some`

Occurrences: 3

Context: ...   Remove docstrings, empty line or comments from some code (used to detect if a diff is real or only co...

[View in documentation](tests_fetcher.py_docs.md)

### `something_changed`

Occurrences: 4

Context: ...e_deps)      # This recurses the dependencies     something_changed = True     while something_changed:         somet...

[View in documentation](tests_fetcher.py_docs.md)

### `start_edges`

Occurrences: 2

Context: ..., len(tree)):         edges = tree[index]         start_edges = {edge[0] for edge in edges}          for start ...

[View in documentation](tests_fetcher.py_docs.md)

### `store_true`

Occurrences: 3

Context: ...       "--diff_with_last_commit",         action="store_true",         help="To fetch the tests between the cu...

[View in documentation](tests_fetcher.py_docs.md)

### `symmetric_difference`

Occurrences: 1

Context: ... the difference         keys_with_diff = old_keys.symmetric_difference(new_keys)         common_keys = old_keys.intersec...

[View in documentation](tests_fetcher.py_docs.md)

### `test_all`

Occurrences: 14

Context: ...ommit: bool = False, filter_models: bool = False, test_all: bool = False ):     """     The main function ca...

[View in documentation](tests_fetcher.py_docs.md)

### `test_all_models`

Occurrences: 1

Context: ...with keys the following keys: `"skip"`,         `"test_all_models"` and `"test_all"`.     """     if commit_message...

[View in documentation](tests_fetcher.py_docs.md)

### `test_example_deps`

Occurrences: 4

Context: ...iles (to avoid recomputing it later).     """     test_example_deps = {}     all_examples = []      test_files = list...

[View in documentation](tests_fetcher.py_docs.md)

### `test_file`

Occurrences: 5

Context: ...torch"]     all_examples.extend(examples)     for test_file in test_files:         with open(test_file, "r", ...

[View in documentation](tests_fetcher.py_docs.md)

### `test_files`

Occurrences: 11

Context: ...test_example_deps = {}     all_examples = []      test_files = list((PATH_TO_EXAMPLES / "pytorch").glob("test_...

[View in documentation](tests_fetcher.py_docs.md)

### `test_files_to_run`

Occurrences: 36

Context: ...EPO)) for x in PATH_TO_REPO.glob("**/*.md")]      test_files_to_run = py_files + md_files     # change to use "/" as ...

[View in documentation](tests_fetcher.py_docs.md)

### `test_list`

Occurrences: 1

Context: ...ment(         "--output_file", type=str, default="test_list.txt", help="Where to store the list of tests to r...

[View in documentation](tests_fetcher.py_docs.md)

### `test_map`

Occurrences: 7

Context: ...       return False      # Build the test map     test_map = {module: [f for f in deps if is_test(f)] for mo...

[View in documentation](tests_fetcher.py_docs.md)

### `test_modeling_`

Occurrences: 3

Context: ...EST_FILE = {     "tests_torch": r"tests/models/.*/test_modeling_.*",     "tests_generate": r"tests/models/.*/test_...

[View in documentation](tests_fetcher.py_docs.md)

### `test_modeling_common`

Occurrences: 1

Context: ...t`, `gpt2`, etc.     - test files under `tests`: `test_modeling_common.py`, `test_tokenization_common.py`, etc.     """ ...

[View in documentation](tests_fetcher.py_docs.md)

### `test_preparation`

Occurrences: 1

Context: ...est_list_from_filter(test_files_to_run, out_path="test_preparation/")     if len(test_files_to_run) < 20:         do...

[View in documentation](tests_fetcher.py_docs.md)

### `test_repo_utils`

Occurrences: 1

Context: ... The list of examples tests to run.             - test_repo_utils.txt: Will indicate if the repo utils tests should...

[View in documentation](tests_fetcher.py_docs.md)

### `test_tokenization`

Occurrences: 1

Context: ...",     "tests_tokenization": r"tests/(?:models/.*/test_tokenization.*|test_tokenization_mistral_common\.py)",     "te...

[View in documentation](tests_fetcher.py_docs.md)

### `test_tokenization_`

Occurrences: 1

Context: ...     "tests_custom_tokenizers": r"tests/models/.*/test_tokenization_(?=bert_japanese|openai|clip).*",     # "repo_util...

[View in documentation](tests_fetcher.py_docs.md)

### `test_tokenization_common`

Occurrences: 1

Context: ... files under `tests`: `test_modeling_common.py`, `test_tokenization_common.py`, etc.     """      # test folders/files direc...

[View in documentation](tests_fetcher.py_docs.md)

### `test_tokenization_mistral_common`

Occurrences: 1

Context: ...zation": r"tests/(?:models/.*/test_tokenization.*|test_tokenization_mistral_common\.py)",     "tests_processors": r"tests/models/.*/...

[View in documentation](tests_fetcher.py_docs.md)

### `tests_custom_tokenizers`

Occurrences: 1

Context: ...els/.*(?=layoutlmv|nat|deta|udop|nougat).*",     "tests_custom_tokenizers": r"tests/models/.*/test_tokenization_(?=bert_jap...

[View in documentation](tests_fetcher.py_docs.md)

### `tests_exotic_models`

Occurrences: 1

Context: ...mples_torch": r"examples/pytorch/.*test_.*",     "tests_exotic_models": r"tests/models/.*(?=layoutlmv|nat|deta|udop|nou...

[View in documentation](tests_fetcher.py_docs.md)

### `tests_fetcher`

Occurrences: 3

Context: ... # limitations under the License.  """ Welcome to tests_fetcher V2.  This util is designed to fetch tests to run ...

[View in documentation](tests_fetcher.py_docs.md)

### `tests_generate`

Occurrences: 1

Context: ...torch": r"tests/models/.*/test_modeling_.*",     "tests_generate": r"tests/models/.*/test_modeling_.*",     "tests...

[View in documentation](tests_fetcher.py_docs.md)

### `tests_hub`

Occurrences: 2

Context: ...torch": r"tests/models/.*/test_modeling_.*",     "tests_hub": r"tests/.*",     "tests_non_model": r"tests/[^/...

[View in documentation](tests_fetcher.py_docs.md)

### `tests_ignore`

Occurrences: 4

Context: ...(mod, imp) for mod, imp in relative_imports if "# tests_ignore" not in imp and imp.strip() != "("     ]     mult...

[View in documentation](tests_fetcher.py_docs.md)

### `tests_non_model`

Occurrences: 1

Context: ..._modeling_.*",     "tests_hub": r"tests/.*",     "tests_non_model": r"tests/[^/]*?/test_.*\.py", }   def create_tes...

[View in documentation](tests_fetcher.py_docs.md)

### `tests_processors`

Occurrences: 1

Context: ...on.*|test_tokenization_mistral_common\.py)",     "tests_processors": r"tests/models/.*/test_(?!(?:modeling_|tokeniza...

[View in documentation](tests_fetcher.py_docs.md)

### `tests_tokenization`

Occurrences: 1

Context: ...erate": r"tests/models/.*/test_modeling_.*",     "tests_tokenization": r"tests/(?:models/.*/test_tokenization.*|test_t...

[View in documentation](tests_fetcher.py_docs.md)

### `tests_torch`

Occurrences: 1

Context: ...e, "test_all": False}   JOB_TO_TEST_FILE = {     "tests_torch": r"tests/models/.*/test_modeling_.*",     "tests...

[View in documentation](tests_fetcher.py_docs.md)

### `that`

Occurrences: 30

Context: ...util is designed to fetch tests to run on a PR so that only the tests impacted by the modifications are ...

[View in documentation](tests_fetcher.py_docs.md)

### `this`

Occurrences: 21

Context: ...e, Version 2.0 (the "License"); # you may not use this file except in compliance with the License. # You...

[View in documentation](tests_fetcher.py_docs.md)

### `tiny_model_summary`

Occurrences: 5

Context: ...deling files that are impacted by the changes of `tiny_model_summary.json` in between:      - the current head and the...

[View in documentation](tests_fetcher.py_docs.md)

### `transformers.utils.import_utils`

Occurrences: 2

Context: ...ove explicit import in `__init__.py`         from transformers.utils.import_utils import define_import_structure          reversed_...

[View in documentation](tests_fetcher.py_docs.md)

### `transformers.xxx`

Occurrences: 2

Context: ...*)\s+import\s+([^\n]+) -> Line only contains from transformers.xxx import yyy and we catch #           .xxx and yyy ...

[View in documentation](tests_fetcher.py_docs.md)

### `utils`

Occurrences: 26

Context: ...fetch the tests in a pull request  ```bash python utils/tests_fetcher.py ```  Base use to fetch the tests...

[View in documentation](tests_fetcher.py_docs.md)

### `vertices_seen`

Occurrences: 3

Context: ...tarting at the preceding level], ...]     """     vertices_seen = [module]     new_edges = [edge for edge in edge...

[View in documentation](tests_fetcher.py_docs.md)

### `working_dir`

Occurrences: 4

Context: ...ments only or not.     """     folder = Path(repo.working_dir)     with checkout_commit(repo, branching_point):...

[View in documentation](tests_fetcher.py_docs.md)

