# Keywords: check_modular_conversion.py

**File**: `utils/check_modular_conversion.py`
**Keywords extracted**: 72

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser(description="Compare modular_xxx.py files with mo...

[View in documentation](check_modular_conversion.py_docs.md)

### `Console`

Occurrences: 3

Context: ...e_dependency_mapping import find_priority_list  # Console for rich printing from modular_model_converter im...

[View in documentation](check_modular_conversion.py_docs.md)

### `StringIO`

Occurrences: 2

Context: ...cess from functools import partial from io import StringIO  from create_dependency_mapping import find_prior...

[View in documentation](check_modular_conversion.py_docs.md)

### `Syntax`

Occurrences: 2

Context: ...ch.console import Console from rich.syntax import Syntax   logging.basicConfig() logging.getLogger().setLe...

[View in documentation](check_modular_conversion.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...+ "\n - ".join(sorted(diff_models))         raise ValueError(f"Some diff and their modeling code did not match...

[View in documentation](check_modular_conversion.py_docs.md)

### `add_argument`

Occurrences: 4

Context: ...py files with modeling_xxx.py files.")     parser.add_argument(         "--files", default=["all"], type=str, na...

[View in documentation](check_modular_conversion.py_docs.md)

### `ansi_dark`

Occurrences: 1

Context: ...        syntax = Syntax(diff_text, "diff", theme="ansi_dark", line_numbers=True)             console.print(sy...

[View in documentation](check_modular_conversion.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...import argparse import difflib import glob import logging import ...

[View in documentation](check_modular_conversion.py_docs.md)

### `backup_file_path`

Occurrences: 4

Context: ...("**/*" + BACKUP_EXT, recursive=True)         for backup_file_path in backup_files:             overwritten_path = b...

[View in documentation](check_modular_conversion.py_docs.md)

### `backup_files`

Occurrences: 2

Context: ... overwritten files by modular (if needed)         backup_files = glob.glob("**/*" + BACKUP_EXT, recursive=True) ...

[View in documentation](check_modular_conversion.py_docs.md)

### `check_all`

Occurrences: 3

Context: ...nces are found."     )     parser.add_argument("--check_all", action="store_true", help="Check all files, not...

[View in documentation](check_modular_conversion.py_docs.md)

### `check_output`

Occurrences: 3

Context: ...isper'}).     """     fork_point_sha = subprocess.check_output("git merge-base main HEAD".split()).decode("utf-8...

[View in documentation](check_modular_conversion.py_docs.md)

### `compare_files`

Occurrences: 3

Context: ...file_path}.[/bold green]")         return 0   def compare_files(modular_file_path, show_diff=True):     # Generat...

[View in documentation](check_modular_conversion.py_docs.md)

### `convert_modular_file`

Occurrences: 2

Context: ...rich printing from modular_model_converter import convert_modular_file from rich.console import Console from rich.syntax...

[View in documentation](check_modular_conversion.py_docs.md)

### `cpu_count`

Occurrences: 1

Context: ...== -1:         args.num_workers = multiprocessing.cpu_count()      # Assuming there is a topological sort on ...

[View in documentation](check_modular_conversion.py_docs.md)

### `create_dependency_mapping`

Occurrences: 1

Context: ...ools import partial from io import StringIO  from create_dependency_mapping import find_priority_list  # Console for rich pri...

[View in documentation](check_modular_conversion.py_docs.md)

### `current_branch`

Occurrences: 2

Context: ...diff, then this     # script will do nothing.     current_branch = subprocess.check_output(["git", "branch", "--sh...

[View in documentation](check_modular_conversion.py_docs.md)

### `dependency_level_files`

Occurrences: 2

Context: ...red_files)}[/bold yellow]")      try:         for dependency_level_files in ordered_files:             # Filter files guar...

[View in documentation](check_modular_conversion.py_docs.md)

### `dependency_model_name`

Occurrences: 2

Context: ...s.model_name.(...)` or `model_name.(...)`         dependency_model_name = dep.split(".")[-2]         if dependency_model_...

[View in documentation](check_modular_conversion.py_docs.md)

### `diff_list`

Occurrences: 3

Context: ...le=f"{file_path}",         lineterm="",     )     diff_list = list(diff)     # Check for differences     if d...

[View in documentation](check_modular_conversion.py_docs.md)

### `diff_models`

Occurrences: 2

Context: ...ing_files and not args.fix_and_overwrite:         diff_models = set(file_path.split("/")[-2] for file_path in n...

[View in documentation](check_modular_conversion.py_docs.md)

### `diff_text`

Occurrences: 2

Context: ... code and {file_path}:[/bold red]\n")             diff_text = "\n".join(diff_list)             syntax = Synta...

[View in documentation](check_modular_conversion.py_docs.md)

### `difflib`

Occurrences: 2

Context: ...import argparse import difflib import glob import logging import multiprocessing...

[View in documentation](check_modular_conversion.py_docs.md)

### `file_name_prefix`

Occurrences: 2

Context: ...file_type="modeling_",     show_diff=True, ):     file_name_prefix = file_type.split(".*")[0]     file_name_suffix =...

[View in documentation](check_modular_conversion.py_docs.md)

### `file_name_suffix`

Occurrences: 2

Context: ...  file_name_prefix = file_type.split(".*")[0]     file_name_suffix = file_type.split(".*")[-1] if ".*" in file_type ...

[View in documentation](check_modular_conversion.py_docs.md)

### `file_path`

Occurrences: 27

Context: ....split(".*")[-1] if ".*" in file_type else ""     file_path = modular_file_path.replace("modular_", f"{file_n...

[View in documentation](check_modular_conversion.py_docs.md)

### `file_type`

Occurrences: 8

Context: ...ar_file_path,     generated_modeling_content,     file_type="modeling_",     show_diff=True, ):     file_name...

[View in documentation](check_modular_conversion.py_docs.md)

### `files_to_check`

Occurrences: 8

Context: ...    # Filter files guaranteed no diff             files_to_check = []             for file_path in dependency_leve...

[View in documentation](check_modular_conversion.py_docs.md)

### `find_priority_list`

Occurrences: 2

Context: ...t StringIO  from create_dependency_mapping import find_priority_list  # Console for rich printing from modular_model_c...

[View in documentation](check_modular_conversion.py_docs.md)

### `fix_and_overwrite`

Occurrences: 5

Context: ...mpare."     )     parser.add_argument(         "--fix_and_overwrite", action="store_true", help="Overwrite the modeli...

[View in documentation](check_modular_conversion.py_docs.md)

### `flat_ordered_files`

Occurrences: 1

Context: ...dependencies = find_priority_list(args.files)     flat_ordered_files = [item for sublist in ordered_files for item in ...

[View in documentation](check_modular_conversion.py_docs.md)

### `fork_point_sha`

Occurrences: 2

Context: ...modified (e.g. {'llama', 'whisper'}).     """     fork_point_sha = subprocess.check_output("git merge-base main HE...

[View in documentation](check_modular_conversion.py_docs.md)

### `functools`

Occurrences: 1

Context: ...ng import os import shutil import subprocess from functools import partial from io import StringIO  from crea...

[View in documentation](check_modular_conversion.py_docs.md)

### `generated_modeling_content`

Occurrences: 6

Context: ...p"   def process_file(     modular_file_path,     generated_modeling_content,     file_type="modeling_",     show_diff=True, )...

[View in documentation](check_modular_conversion.py_docs.md)

### `get_models_in_diff`

Occurrences: 2

Context: ...tent, file_type, show_diff)     return diff   def get_models_in_diff():     """     Finds all models that have been mo...

[View in documentation](check_modular_conversion.py_docs.md)

### `glob`

Occurrences: 5

Context: ...import argparse import difflib import glob import logging import multiprocessing import os i...

[View in documentation](check_modular_conversion.py_docs.md)

### `guaranteed_no_diff`

Occurrences: 2

Context: ...ames.add(model_name)     return model_names   def guaranteed_no_diff(modular_file_path, dependencies, models_in_diff):...

[View in documentation](check_modular_conversion.py_docs.md)

### `individual_error`

Occurrences: 2

Context: ...sult)                         except Exception as individual_error:                             console.print(f"[bol...

[View in documentation](check_modular_conversion.py_docs.md)

### `is_changed`

Occurrences: 2

Context: ...ed files and their original paths             for is_changed, file_path in zip(is_changed_flags, files_to_chec...

[View in documentation](check_modular_conversion.py_docs.md)

### `is_changed_flags`

Occurrences: 5

Context: ...s) as p:                 try:                     is_changed_flags = p.map(                         partial(compare_...

[View in documentation](check_modular_conversion.py_docs.md)

### `line_numbers`

Occurrences: 1

Context: ...ax = Syntax(diff_text, "diff", theme="ansi_dark", line_numbers=True)             console.print(syntax)         r...

[View in documentation](check_modular_conversion.py_docs.md)

### `logging`

Occurrences: 4

Context: ...import argparse import difflib import glob import logging import multiprocessing import os import shutil im...

[View in documentation](check_modular_conversion.py_docs.md)

### `model_name`

Occurrences: 6

Context: ...for file_path in relevant_modified_files:         model_name = file_path.split("/")[-2]         model_names.ad...

[View in documentation](check_modular_conversion.py_docs.md)

### `model_names`

Occurrences: 3

Context: ...les if "/models/" in x and x.endswith(".py")]     model_names = set()     for file_path in relevant_modified_fi...

[View in documentation](check_modular_conversion.py_docs.md)

### `modeling_file`

Occurrences: 4

Context: ...   with open(file_path, "r", encoding="utf-8") as modeling_file:         content = modeling_file.read()     outpu...

[View in documentation](check_modular_conversion.py_docs.md)

### `modeling_xxx`

Occurrences: 2

Context: ...er(description="Compare modular_xxx.py files with modeling_xxx.py files.")     parser.add_argument(         "--f...

[View in documentation](check_modular_conversion.py_docs.md)

### `models_in_diff`

Occurrences: 9

Context: ...aranteed_no_diff(modular_file_path, dependencies, models_in_diff):     """     Returns whether it is guaranteed to...

[View in documentation](check_modular_conversion.py_docs.md)

### `models_str`

Occurrences: 2

Context: ... file_path in non_matching_files)  # noqa         models_str = "\n - " + "\n - ".join(sorted(diff_models))    ...

[View in documentation](check_modular_conversion.py_docs.md)

### `modified_files`

Occurrences: 2

Context: ...erge-base main HEAD".split()).decode("utf-8")     modified_files = (         subprocess.check_output(f"git diff --...

[View in documentation](check_modular_conversion.py_docs.md)

### `modular_backup`

Occurrences: 1

Context: ...ogging.ERROR) console = Console()  BACKUP_EXT = ".modular_backup"   def process_file(     modular_file_path,     g...

[View in documentation](check_modular_conversion.py_docs.md)

### `modular_file_path`

Occurrences: 9

Context: ...P_EXT = ".modular_backup"   def process_file(     modular_file_path,     generated_modeling_content,     file_type="m...

[View in documentation](check_modular_conversion.py_docs.md)

### `modular_model_converter`

Occurrences: 1

Context: ...d_priority_list  # Console for rich printing from modular_model_converter import convert_modular_file from rich.console imp...

[View in documentation](check_modular_conversion.py_docs.md)

### `modular_xxx`

Occurrences: 2

Context: ...er = argparse.ArgumentParser(description="Compare modular_xxx.py files with modeling_xxx.py files.")     parser...

[View in documentation](check_modular_conversion.py_docs.md)

### `multiprocessing`

Occurrences: 3

Context: ... import difflib import glob import logging import multiprocessing import os import shutil import subprocess from fu...

[View in documentation](check_modular_conversion.py_docs.md)

### `non_matching_files`

Occurrences: 4

Context: ...          exit(0)      skipped_models = set()     non_matching_files = []     ordered_files, dependencies = find_prior...

[View in documentation](check_modular_conversion.py_docs.md)

### `num_workers`

Occurrences: 6

Context: ...n the diff.")     parser.add_argument(         "--num_workers",         default=-1,         type=int,         h...

[View in documentation](check_modular_conversion.py_docs.md)

### `ordered_files`

Occurrences: 6

Context: ...ed_models = set()     non_matching_files = []     ordered_files, dependencies = find_priority_list(args.files)   ...

[View in documentation](check_modular_conversion.py_docs.md)

### `output_buffer`

Occurrences: 3

Context: ..._file:         content = modeling_file.read()     output_buffer = StringIO(generated_modeling_content[file_type])...

[View in documentation](check_modular_conversion.py_docs.md)

### `output_content`

Occurrences: 2

Context: ...content[file_type])     output_buffer.seek(0)     output_content = output_buffer.read()     diff = difflib.unified...

[View in documentation](check_modular_conversion.py_docs.md)

### `overwritten_path`

Occurrences: 3

Context: ...for backup_file_path in backup_files:             overwritten_path = backup_file_path.replace(BACKUP_EXT, "")       ...

[View in documentation](check_modular_conversion.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...he number of CPU cores.",     )     args = parser.parse_args()     if args.files == ["all"]:         args.file...

[View in documentation](check_modular_conversion.py_docs.md)

### `partial`

Occurrences: 2

Context: ...rt shutil import subprocess from functools import partial from io import StringIO  from create_dependency_m...

[View in documentation](check_modular_conversion.py_docs.md)

### `process_file`

Occurrences: 2

Context: ...= Console()  BACKUP_EXT = ".modular_backup"   def process_file(     modular_file_path,     generated_modeling_co...

[View in documentation](check_modular_conversion.py_docs.md)

### `relevant_modified_files`

Occurrences: 2

Context: ...     # Matches both modelling files and tests     relevant_modified_files = [x for x in modified_files if "/models/" in x a...

[View in documentation](check_modular_conversion.py_docs.md)

### `rich.console`

Occurrences: 1

Context: ..._model_converter import convert_modular_file from rich.console import Console from rich.syntax import Syntax   l...

[View in documentation](check_modular_conversion.py_docs.md)

### `rich.syntax`

Occurrences: 1

Context: ...odular_file from rich.console import Console from rich.syntax import Syntax   logging.basicConfig() logging.get...

[View in documentation](check_modular_conversion.py_docs.md)

### `show_diff`

Occurrences: 6

Context: ..._modeling_content,     file_type="modeling_",     show_diff=True, ):     file_name_prefix = file_type.split("...

[View in documentation](check_modular_conversion.py_docs.md)

### `shutil`

Occurrences: 3

Context: ...t logging import multiprocessing import os import shutil import subprocess from functools import partial f...

[View in documentation](check_modular_conversion.py_docs.md)

### `skipped_models`

Occurrences: 5

Context: ...ld green]"             )             exit(0)      skipped_models = set()     non_matching_files = []     ordered_f...

[View in documentation](check_modular_conversion.py_docs.md)

### `store_true`

Occurrences: 2

Context: ..._argument(         "--fix_and_overwrite", action="store_true", help="Overwrite the modeling_xxx.py file if dif...

[View in documentation](check_modular_conversion.py_docs.md)

### `subprocess`

Occurrences: 4

Context: ...rt multiprocessing import os import shutil import subprocess from functools import partial from io import Stri...

[View in documentation](check_modular_conversion.py_docs.md)

### `unified_diff`

Occurrences: 1

Context: ...content = output_buffer.read()     diff = difflib.unified_diff(         output_content.splitlines(),         con...

[View in documentation](check_modular_conversion.py_docs.md)

