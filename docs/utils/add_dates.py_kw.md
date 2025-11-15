# Keywords: add_dates.py

**File**: `utils/add_dates.py`
**Keywords extracted**: 54

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser(description="Add release and commit dates to mode...

[View in documentation](add_dates.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... COPYRIGHT_DISCLAIMER = """<!--Copyright 2025 The HuggingFace Team. All rights reserved.  Licensed under the Ap...

[View in documentation](add_dates.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...utually_exclusive_group(required=False)     group.add_argument(         "--auto", action="store_true", help="Aut...

[View in documentation](add_dates.py_docs.md)

### `add_mutually_exclusive_group`

Occurrences: 1

Context: ... commit dates to model cards")     group = parser.add_mutually_exclusive_group(required=False)     group.add_argument(         "...

[View in documentation](add_dates.py_docs.md)

### `all_files`

Occurrences: 2

Context: ..."""Get all model cards from the docs path"""      all_files = os.listdir(DOCS_PATH)     model_cards = []     ...

[View in documentation](add_dates.py_docs.md)

### `all_https_links`

Occurrences: 2

Context: ...ids) == 0:         # Find all https links         all_https_links = re.findall(r"https://[^\s\)]+", content)       ...

[View in documentation](add_dates.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...import argparse import os import re import subprocess from dateti...

[View in documentation](add_dates.py_docs.md)

### `arxiv_links`

Occurrences: 3

Context: ...huggingface.co/")      # Find all arxiv links     arxiv_links = re.findall(r"https://arxiv\.org/abs/(\d+\.\d+)"...

[View in documentation](add_dates.py_docs.md)

### `check_output`

Occurrences: 3

Context: .../source/en/model_doc/"""      result = subprocess.check_output(["git", "diff", "--name-only", "upstream/main"], ...

[View in documentation](add_dates.py_docs.md)

### `date`

Occurrences: 16

Context: ... import re import subprocess from datetime import date  from huggingface_hub import paper_info   ROOT = ...

[View in documentation](add_dates.py_docs.md)

### `date_info`

Occurrences: 2

Context: ...     insert_index = markers[0].end()              date_info = f"\n*This model was released on {release_date} ...

[View in documentation](add_dates.py_docs.md)

### `datetime`

Occurrences: 1

Context: ...gparse import os import re import subprocess from datetime import date  from huggingface_hub import paper_in...

[View in documentation](add_dates.py_docs.md)

### `docs`

Occurrences: 6

Context: ...split("utils")[0] DOCS_PATH = os.path.join(ROOT, "docs/source/en/model_doc") MODELS_PATH = os.path.join(...

[View in documentation](add_dates.py_docs.md)

### `existing_hf_date`

Occurrences: 2

Context: ...tch.group(1)  # The release date part             existing_hf_date = match.group(2)  # The existing HF date part    ...

[View in documentation](add_dates.py_docs.md)

### `existing_release_date`

Occurrences: 5

Context: ...mmit date if needed         if match:             existing_release_date = match.group(1)  # The release date part        ...

[View in documentation](add_dates.py_docs.md)

### `file_path`

Occurrences: 19

Context: ...md"):         model_card = f"{model_card}.md"     file_path = path or os.path.join(DOCS_PATH, f"{model_card}"...

[View in documentation](add_dates.py_docs.md)

### `final_date`

Occurrences: 3

Context: ...stream/main (new model), use today's date         final_date = date.today().isoformat()     else:         # Fi...

[View in documentation](add_dates.py_docs.md)

### `get_all_model_cards`

Occurrences: 2

Context: ...ed {model_card} release and commit dates.")   def get_all_model_cards():     """Get all model cards from the docs path"...

[View in documentation](add_dates.py_docs.md)

### `get_first_commit_date`

Occurrences: 2

Context: ... return "No_paper"      return paper_ids[0]   def get_first_commit_date(model_name: str | None) -> str:     """Get the fi...

[View in documentation](add_dates.py_docs.md)

### `get_modified_cards`

Occurrences: 2

Context: ...2506.06644",     "xmod.md": "2205.06266", }   def get_modified_cards() -> list[str]:     """Get the list of model name...

[View in documentation](add_dates.py_docs.md)

### `get_paper_link`

Occurrences: 2

Context: ....append(model_name)      return model_names   def get_paper_link(model_card: str | None, path: str | None) -> str:...

[View in documentation](add_dates.py_docs.md)

### `get_release_date`

Occurrences: 2

Context: ...turn final_date.strip().split("\n")[0][:10]   def get_release_date(link: str) -> str:     if link.startswith("https:...

[View in documentation](add_dates.py_docs.md)

### `hf_commit_date`

Occurrences: 4

Context: ...ers = list(re.finditer(r"-->", content))          hf_commit_date = get_first_commit_date(model_name=model_card)   ...

[View in documentation](add_dates.py_docs.md)

### `huggingface_hub`

Occurrences: 1

Context: ...import subprocess from datetime import date  from huggingface_hub import paper_info   ROOT = os.getcwd().split("uti...

[View in documentation](add_dates.py_docs.md)

### `insert_dates`

Occurrences: 2

Context: ...ntent)         return True     return False   def insert_dates(model_card_list: list[str]):     """Insert releas...

[View in documentation](add_dates.py_docs.md)

### `insert_index`

Occurrences: 3

Context: ... does not exist, add it         else:             insert_index = markers[0].end()              date_info = f"\n*...

[View in documentation](add_dates.py_docs.md)

### `links_replaced`

Occurrences: 2

Context: ...aper links with hf paper link if possible         links_replaced = replace_paper_links(file_path)         if links...

[View in documentation](add_dates.py_docs.md)

### `model_card`

Occurrences: 23

Context: ...ame)      return model_names   def get_paper_link(model_card: str | None, path: str | None) -> str:     """Get...

[View in documentation](add_dates.py_docs.md)

### `model_card_list`

Occurrences: 2

Context: ...  return True     return False   def insert_dates(model_card_list: list[str]):     """Insert release and commit dat...

[View in documentation](add_dates.py_docs.md)

### `model_cards`

Occurrences: 11

Context: ...ath"""      all_files = os.listdir(DOCS_PATH)     model_cards = []     for file in all_files:         if file.e...

[View in documentation](add_dates.py_docs.md)

### `model_doc`

Occurrences: 4

Context: ...0] DOCS_PATH = os.path.join(ROOT, "docs/source/en/model_doc") MODELS_PATH = os.path.join(ROOT, "src/transform...

[View in documentation](add_dates.py_docs.md)

### `model_name`

Occurrences: 15

Context: ..._doc/") and line.endswith(".md"):                 model_name = os.path.splitext(os.path.basename(line))[0]    ...

[View in documentation](add_dates.py_docs.md)

### `model_name_src`

Occurrences: 3

Context: ...):         model_name = f"{model_name[:-3]}"      model_name_src = model_name     if "-" in model_name:         mo...

[View in documentation](add_dates.py_docs.md)

### `model_names`

Occurrences: 3

Context: ... "--name-only", "upstream/main"], text=True)      model_names = []     for line in result.strip().split("\n"): ...

[View in documentation](add_dates.py_docs.md)

### `modified`

Occurrences: 4

Context: ...ist[str]:     """Get the list of model names from modified files in docs/source/en/model_doc/"""      result...

[View in documentation](add_dates.py_docs.md)

### `new_line`

Occurrences: 2

Context: ...tch.group(0)  # Full matched line                 new_line = f"\n*This model was released on {release_date} ...

[View in documentation](add_dates.py_docs.md)

### `new_link`

Occurrences: 3

Context: ...= f"https://arxiv.org/pdf/{paper_id}"             new_link = f"https://huggingface.co/papers/{paper_id}"    ...

[View in documentation](add_dates.py_docs.md)

### `old_line`

Occurrences: 2

Context: ...ing_release_date != release_date:                 old_line = match.group(0)  # Full matched line            ...

[View in documentation](add_dates.py_docs.md)

### `old_link`

Occurrences: 5

Context: ...  # If no exception, replace the link             old_link = f"https://arxiv.org/abs/{paper_id}"            ...

[View in documentation](add_dates.py_docs.md)

### `original_content`

Occurrences: 2

Context: ...     model_card = os.path.basename(file_path)     original_content = content      # Replace hf.co with huggingface.c...

[View in documentation](add_dates.py_docs.md)

### `other_paper_links`

Occurrences: 6

Context: ...ilter out huggingface.co and github links         other_paper_links = []         for link in all_https_links:        ...

[View in documentation](add_dates.py_docs.md)

### `paper_id`

Occurrences: 6

Context: ...s://arxiv\.org/pdf/(\d+\.\d+)", content)      for paper_id in arxiv_links:         try:             # Check ...

[View in documentation](add_dates.py_docs.md)

### `paper_ids`

Occurrences: 5

Context: ...tent = f.read()      # Find known paper links     paper_ids = re.findall(r"https://huggingface\.co/papers/\d+...

[View in documentation](add_dates.py_docs.md)

### `paper_info`

Occurrences: 3

Context: ...datetime import date  from huggingface_hub import paper_info   ROOT = os.getcwd().split("utils")[0] DOCS_PATH ...

[View in documentation](add_dates.py_docs.md)

### `paper_link`

Occurrences: 4

Context: ...first_commit_date(model_name=model_card)          paper_link = get_paper_link(model_card=model_card, path=file...

[View in documentation](add_dates.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ... parser.set_defaults(auto=True)     args = parser.parse_args()      main(args.all, args.auto, args.models) ...

[View in documentation](add_dates.py_docs.md)

### `published_at`

Occurrences: 1

Context: ...  info = paper_info(link)             return info.published_at.date().isoformat()         except Exception as e:...

[View in documentation](add_dates.py_docs.md)

### `release_date`

Occurrences: 11

Context: ... the release date attachment.")         return r"{release_date}"   def replace_paper_links(file_path: str) -> bo...

[View in documentation](add_dates.py_docs.md)

### `replace_paper_links`

Occurrences: 2

Context: ...achment.")         return r"{release_date}"   def replace_paper_links(file_path: str) -> bool:     """Replace arxiv lin...

[View in documentation](add_dates.py_docs.md)

### `result_main`

Occurrences: 2

Context: ...      # Check if file exists in upstream/main     result_main = subprocess.check_output(         ["git", "ls-tr...

[View in documentation](add_dates.py_docs.md)

### `set_defaults`

Occurrences: 1

Context: ...l model cards in the docs directory")      parser.set_defaults(auto=True)     args = parser.parse_args()      ma...

[View in documentation](add_dates.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...    group.add_argument(         "--auto", action="store_true", help="Automatically process modified model card...

[View in documentation](add_dates.py_docs.md)

### `subprocess`

Occurrences: 5

Context: ...import argparse import os import re import subprocess from datetime import date  from huggingface_hub i...

[View in documentation](add_dates.py_docs.md)

### `timm_wrapper`

Occurrences: 3

Context: ...0]                 if model_name not in ["auto", "timm_wrapper"]:                     model_names.append(model_n...

[View in documentation](add_dates.py_docs.md)

