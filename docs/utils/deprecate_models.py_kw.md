# Keywords: deprecate_models.py

**File**: `utils/deprecate_models.py`
**Keywords extracted**: 80

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--models", nargs="+", ...

[View in documentation](deprecate_models.py_docs.md)

### `BertConfig`

Occurrences: 1

Context: ...[str]): The model config classes to remove e.g. ["BertConfig", "DistilBertConfig"]     """     filename = REPO...

[View in documentation](deprecate_models.py_docs.md)

### `CONFIG_MAPPING`

Occurrences: 5

Context: ...ackaging import version  from transformers import CONFIG_MAPPING, logging from transformers import __version__ as ...

[View in documentation](deprecate_models.py_docs.md)

### `DistilBertConfig`

Occurrences: 1

Context: ...del config classes to remove e.g. ["BertConfig", "DistilBertConfig"]     """     filename = REPO_PATH / "utils/check...

[View in documentation](deprecate_models.py_docs.md)

### `Path`

Occurrences: 2

Context: ...ollections import defaultdict from pathlib import Path  import requests from custom_init_isort import so...

[View in documentation](deprecate_models.py_docs.md)

### `Repo`

Occurrences: 2

Context: ... import sort_imports_in_all_inits from git import Repo from packaging import version  from transformers ...

[View in documentation](deprecate_models.py_docs.md)

### `__version__`

Occurrences: 1

Context: ... CONFIG_MAPPING, logging from transformers import __version__ as current_version   REPO_PATH = Path(os.path.abs...

[View in documentation](deprecate_models.py_docs.md)

### `add_argument`

Occurrences: 1

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--models", nargs="+", help="List of models to de...

[View in documentation](deprecate_models.py_docs.md)

### `add_models_to_deprecated_models_in_config_auto`

Occurrences: 2

Context: ...         f.write("\n".join(new_file_lines))   def add_models_to_deprecated_models_in_config_auto(models):     """     Add the models to the DEPREC...

[View in documentation](deprecate_models.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...te_models.py --models bert distilbert """  import argparse import os from collections import defaultdict fro...

[View in documentation](deprecate_models.py_docs.md)

### `build_tip_message`

Occurrences: 2

Context: ...sion.parse)      return last_stable_release   def build_tip_message(last_stable_release):     return (         """ <T...

[View in documentation](deprecate_models.py_docs.md)

### `check_config_attributes`

Occurrences: 4

Context: ...move the deprecated model config classes from the check_config_attributes.py file      Args:         model_config_classes (...

[View in documentation](deprecate_models.py_docs.md)

### `check_only`

Occurrences: 1

Context: ... Resort the imports     sort_imports_in_all_inits(check_only=False)   def remove_model_references_from_file(fi...

[View in documentation](deprecate_models.py_docs.md)

### `collections`

Occurrences: 1

Context: ...rt distilbert """  import argparse import os from collections import defaultdict from pathlib import Path  impo...

[View in documentation](deprecate_models.py_docs.md)

### `config`

Occurrences: 8

Context: ...classes):     """     Remove the deprecated model config classes from the check_config_attributes.py file ...

[View in documentation](deprecate_models.py_docs.md)

### `config_auto`

Occurrences: 2

Context: ...to.py"     with open(filepath, "r") as f:         config_auto = f.read()      new_file_lines = []     deprecate...

[View in documentation](deprecate_models.py_docs.md)

### `configuration_auto`

Occurrences: 4

Context: ...  Add the models to the DEPRECATED_MODELS list in configuration_auto.py and sorts the list     to be in alphabetical o...

[View in documentation](deprecate_models.py_docs.md)

### `current_version`

Occurrences: 2

Context: ..., logging from transformers import __version__ as current_version   REPO_PATH = Path(os.path.abspath(os.path.dirnam...

[View in documentation](deprecate_models.py_docs.md)

### `custom_init_isort`

Occurrences: 1

Context: ...ct from pathlib import Path  import requests from custom_init_isort import sort_imports_in_all_inits from git import ...

[View in documentation](deprecate_models.py_docs.md)

### `defaultdict`

Occurrences: 2

Context: ...import argparse import os from collections import defaultdict from pathlib import Path  import requests from cu...

[View in documentation](deprecate_models.py_docs.md)

### `delete_model_tests`

Occurrences: 2

Context: ...s(f"{deprecated_model_path}/{file}", model)   def delete_model_tests(model):     tests_path = REPO_PATH / f"tests/mode...

[View in documentation](deprecate_models.py_docs.md)

### `deprecate_models`

Occurrences: 3

Context: ...list of given models  Example usage: python utils/deprecate_models.py --models bert distilbert """  import argparse ...

[View in documentation](deprecate_models.py_docs.md)

### `deprecated_model_path`

Occurrences: 5

Context: ...EPO_PATH / f"src/transformers/models/{model}"     deprecated_model_path = REPO_PATH / f"src/transformers/models/deprecate...

[View in documentation](deprecate_models.py_docs.md)

### `deprecated_models_list`

Occurrences: 6

Context: ...nfig_auto = f.read()      new_file_lines = []     deprecated_models_list = []     in_deprecated_models = False     for lin...

[View in documentation](deprecate_models.py_docs.md)

### `extract_model_info`

Occurrences: 2

Context: ...doc_path, model_name      return None, None   def extract_model_info(model):     model_info = {}     model_doc_path, m...

[View in documentation](deprecate_models.py_docs.md)

### `file_lines`

Occurrences: 2

Context: ...      with open(file_path, "r") as f:             file_lines = f.read()          new_file_lines = []         f...

[View in documentation](deprecate_models.py_docs.md)

### `file_path`

Occurrences: 3

Context: ...le == "__pycache__":             continue         file_path = model_path / file         with open(file_path, ...

[View in documentation](deprecate_models.py_docs.md)

### `get_last_stable_minor_release`

Occurrences: 2

Context: ...ATH)  logger = logging.get_logger(__name__)   def get_last_stable_minor_release():     # Get the last stable release of transform...

[View in documentation](deprecate_models.py_docs.md)

### `get_line_indent`

Occurrences: 2

Context: ...ath):         repo.git.rm("-r", tests_path)   def get_line_indent(s):     return len(s) - len(s.lstrip())   def upd...

[View in documentation](deprecate_models.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...le__)))) repo = Repo(REPO_PATH)  logger = logging.get_logger(__name__)   def get_last_stable_minor_release(): ...

[View in documentation](deprecate_models.py_docs.md)

### `get_model_doc_path`

Occurrences: 2

Context: ...        f.write("\n".join(new_model_lines))   def get_model_doc_path(model: str) -> tuple[str | None, str | None]:    ...

[View in documentation](deprecate_models.py_docs.md)

### `in_deprecated_models`

Occurrences: 5

Context: ...le_lines = []     deprecated_models_list = []     in_deprecated_models = False     for line in config_auto.split("\n"): ...

[View in documentation](deprecate_models.py_docs.md)

### `in_indent`

Occurrences: 4

Context: ...ove too     in_special_cases_to_allow = False     in_indent = False     new_file_lines = []      for line in ...

[View in documentation](deprecate_models.py_docs.md)

### `in_special_cases_to_allow`

Occurrences: 5

Context: ... track as we have to delete comment above too     in_special_cases_to_allow = False     in_indent = False     new_file_lines ...

[View in documentation](deprecate_models.py_docs.md)

### `init_file`

Occurrences: 8

Context: ...__.py"     with open(filename, "r") as f:         init_file = f.read()      # 1. For each model, find all the...

[View in documentation](deprecate_models.py_docs.md)

### `insert_tip_to_model_doc`

Occurrences: 2

Context: ...s=={last_stable_release}`.  </Tip>"""     )   def insert_tip_to_model_doc(model_doc_path, tip_message):     tip_message_lin...

[View in documentation](deprecate_models.py_docs.md)

### `last_major_minor`

Occurrences: 2

Context: ...patch_version, _ = current_version.split(".")     last_major_minor = f"{major_version}.{int(minor_version) - 1}"    ...

[View in documentation](deprecate_models.py_docs.md)

### `last_stable_minor_releases`

Occurrences: 2

Context: ...= f"{major_version}.{int(minor_version) - 1}"     last_stable_minor_releases = [         release for release in release_data["...

[View in documentation](deprecate_models.py_docs.md)

### `last_stable_release`

Occurrences: 5

Context: ...if release.startswith(last_major_minor)     ]     last_stable_release = max(last_stable_minor_releases, key=version.par...

[View in documentation](deprecate_models.py_docs.md)

### `major_version`

Occurrences: 2

Context: ... transformers (version below current version)     major_version, minor_version, patch_version, _ = current_versio...

[View in documentation](deprecate_models.py_docs.md)

### `minor_version`

Occurrences: 2

Context: ...version below current version)     major_version, minor_version, patch_version, _ = current_version.split(".")   ...

[View in documentation](deprecate_models.py_docs.md)

### `model`

Occurrences: 86

Context: ...  return (         """ <Tip warning={true}>  This model is in maintenance mode only, we don't accept any ...

[View in documentation](deprecate_models.py_docs.md)

### `model_config_class`

Occurrences: 4

Context: ...if in_special_cases_to_allow and any(             model_config_class in line for model_config_class in model_config_cl...

[View in documentation](deprecate_models.py_docs.md)

### `model_config_classes`

Occurrences: 8

Context: ...def remove_model_config_classes_from_config_check(model_config_classes):     """     Remove the deprecated model config ...

[View in documentation](deprecate_models.py_docs.md)

### `model_doc`

Occurrences: 3

Context: ...     with open(model_doc_path, "r") as f:         model_doc = f.read()      # Add the tip message to the mode...

[View in documentation](deprecate_models.py_docs.md)

### `model_doc_name`

Occurrences: 5

Context: ...o(model):     model_info = {}     model_doc_path, model_doc_name = get_model_doc_path(model)     model_path = REPO...

[View in documentation](deprecate_models.py_docs.md)

### `model_doc_path`

Occurrences: 11

Context: ...`.  </Tip>"""     )   def insert_tip_to_model_doc(model_doc_path, tip_message):     tip_message_lines = tip_messag...

[View in documentation](deprecate_models.py_docs.md)

### `model_doc_paths`

Occurrences: 2

Context: ...l.replace("_", "-"), model.replace("_", "")]      model_doc_paths = [REPO_PATH / f"docs/source/en/model_doc/{model_...

[View in documentation](deprecate_models.py_docs.md)

### `model_info`

Occurrences: 10

Context: ...n None, None   def extract_model_info(model):     model_info = {}     model_doc_path, model_doc_name = get_mod...

[View in documentation](deprecate_models.py_docs.md)

### `model_name`

Occurrences: 8

Context: ..._paths = [REPO_PATH / f"docs/source/en/model_doc/{model_name}.md" for model_name in model_names]      for mode...

[View in documentation](deprecate_models.py_docs.md)

### `model_names`

Occurrences: 3

Context: ...iants of the model name in the model doc path     model_names = [model, model.replace("_", "-"), model.replace(...

[View in documentation](deprecate_models.py_docs.md)

### `model_path`

Occurrences: 10

Context: ...h, model_doc_name = get_model_doc_path(model)     model_path = REPO_PATH / f"src/transformers/models/{model}" ...

[View in documentation](deprecate_models.py_docs.md)

### `models`

Occurrences: 49

Context: ...""" Script which deprecates a list of given models  Example usage: python utils/deprecate_models.py ...

[View in documentation](deprecate_models.py_docs.md)

### `models_info`

Occurrences: 4

Context: ...     # Get model info     skipped_models = []     models_info = defaultdict(dict)     for model in models:     ...

[View in documentation](deprecate_models.py_docs.md)

### `move_model_files_to_deprecated`

Occurrences: 2

Context: ...         f.write("\n".join(new_file_lines))   def move_model_files_to_deprecated(model):     model_path = REPO_PATH / f"src/transf...

[View in documentation](deprecate_models.py_docs.md)

### `new_file_lines`

Occurrences: 21

Context: ...ame, "r") as f:         filelines = f.read()      new_file_lines = []     for line in filelines.split("\n"):      ...

[View in documentation](deprecate_models.py_docs.md)

### `new_model_lines`

Occurrences: 5

Context: ... the title     lines = model_doc.split("\n")      new_model_lines = []     for line in lines:         if line.start...

[View in documentation](deprecate_models.py_docs.md)

### `not_doctested`

Occurrences: 1

Context: ...   )     remove_model_references_from_file("utils/not_doctested.txt", models, lambda line, model: "/" + model + "...

[View in documentation](deprecate_models.py_docs.md)

### `other`

Occurrences: 2

Context: ..._file(models)      # Remove model references from other files     print("Removing model references from o...

[View in documentation](deprecate_models.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...rt_imports_in_all_inits from git import Repo from packaging import version  from transformers import CONFIG_M...

[View in documentation](deprecate_models.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...="List of models to deprecate")     args = parser.parse_args()     deprecate_models(args.models) ...

[View in documentation](deprecate_models.py_docs.md)

### `patch_version`

Occurrences: 1

Context: ...urrent version)     major_version, minor_version, patch_version, _ = current_version.split(".")     last_major_mi...

[View in documentation](deprecate_models.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...mport os from collections import defaultdict from pathlib import Path  import requests from custom_init_iso...

[View in documentation](deprecate_models.py_docs.md)

### `release_data`

Occurrences: 2

Context: ...l = "https://pypi.org/pypi/transformers/json"     release_data = requests.get(url).json()      # Find the last s...

[View in documentation](deprecate_models.py_docs.md)

### `remove_copied_from_statements`

Occurrences: 2

Context: ...         f.write("\n".join(new_file_lines))   def remove_copied_from_statements(model):     model_path = REPO_PATH / f"src/transf...

[View in documentation](deprecate_models.py_docs.md)

### `remove_model_config_classes_from_config_check`

Occurrences: 2

Context: ...         f.write("\n".join(new_file_lines))   def remove_model_config_classes_from_config_check(model_config_classes):     """     Remove the dep...

[View in documentation](deprecate_models.py_docs.md)

### `remove_model_references_from_file`

Occurrences: 4

Context: ...sort_imports_in_all_inits(check_only=False)   def remove_model_references_from_file(filename, models, condition):     """     Remove ...

[View in documentation](deprecate_models.py_docs.md)

### `requests`

Occurrences: 2

Context: ...port defaultdict from pathlib import Path  import requests from custom_init_isort import sort_imports_in_all...

[View in documentation](deprecate_models.py_docs.md)

### `single_model_info`

Occurrences: 3

Context: ...efaultdict(dict)     for model in models:         single_model_info = extract_model_info(model)         if single_mod...

[View in documentation](deprecate_models.py_docs.md)

### `skipped_models`

Occurrences: 6

Context: ...eprecate_models(models):     # Get model info     skipped_models = []     models_info = defaultdict(dict)     for ...

[View in documentation](deprecate_models.py_docs.md)

### `slow_documentation_tests`

Occurrences: 1

Context: ...remove_model_references_from_file(         "utils/slow_documentation_tests.txt", models, lambda line, model: "/" + model + "...

[View in documentation](deprecate_models.py_docs.md)

### `sort_imports_in_all_inits`

Occurrences: 2

Context: ...th  import requests from custom_init_isort import sort_imports_in_all_inits from git import Repo from packaging import versio...

[View in documentation](deprecate_models.py_docs.md)

### `statements`

Occurrences: 2

Context: ...th"], tip_message)          # Remove #Copied from statements from model's files         print("Removing #Copie...

[View in documentation](deprecate_models.py_docs.md)

### `tests_path`

Occurrences: 3

Context: ...le}", model)   def delete_model_tests(model):     tests_path = REPO_PATH / f"tests/models/{model}"      if os....

[View in documentation](deprecate_models.py_docs.md)

### `tip_message`

Occurrences: 4

Context: ...  )   def insert_tip_to_model_doc(model_doc_path, tip_message):     tip_message_lines = tip_message.split("\n")...

[View in documentation](deprecate_models.py_docs.md)

### `tip_message_lines`

Occurrences: 2

Context: ...ip_to_model_doc(model_doc_path, tip_message):     tip_message_lines = tip_message.split("\n")      with open(model_do...

[View in documentation](deprecate_models.py_docs.md)

### `transformers`

Occurrences: 15

Context: ...t import Repo from packaging import version  from transformers import CONFIG_MAPPING, logging from transformers ...

[View in documentation](deprecate_models.py_docs.md)

### `update_main_init_file`

Occurrences: 2

Context: ...ent(s):     return len(s) - len(s.lstrip())   def update_main_init_file(models):     """     Replace all instances of mod...

[View in documentation](deprecate_models.py_docs.md)

### `update_relative_imports`

Occurrences: 2

Context: ..._path"] = model_path      return model_info   def update_relative_imports(filename, model):     with open(filename, "r") as...

[View in documentation](deprecate_models.py_docs.md)

### `version`

Occurrences: 5

Context: ..._inits from git import Repo from packaging import version  from transformers import CONFIG_MAPPING, logging...

[View in documentation](deprecate_models.py_docs.md)

