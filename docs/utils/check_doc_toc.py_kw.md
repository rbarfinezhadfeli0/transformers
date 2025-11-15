# Keywords: check_doc_toc.py

**File**: `utils/check_doc_toc.py`
**Keywords extracted**: 26

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--fix_and_overwrite", ...

[View in documentation](check_doc_toc.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](check_doc_toc.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...y})         if len(titles) > 1:             raise ValueError(                 f"{duplicate_key} is present sev...

[View in documentation](check_doc_toc.py_docs.md)

### `add_argument`

Occurrences: 1

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--fix_and_overwrite", action="store_true", help=...

[View in documentation](check_doc_toc.py_docs.md)

### `allow_unicode`

Occurrences: 1

Context: ... as f:                 f.write(yaml.dump(content, allow_unicode=True))         else:             raise ValueError...

[View in documentation](check_doc_toc.py_docs.md)

### `api_doc`

Occurrences: 5

Context: ..._idx]["title"] != "API":         api_idx += 1     api_doc = content[api_idx]["sections"]      # Then to the...

[View in documentation](check_doc_toc.py_docs.md)

### `api_idx`

Occurrences: 5

Context: ...safe_load(f.read())      # Get to the API doc     api_idx = 0     while content[api_idx]["title"] != "API":...

[View in documentation](check_doc_toc.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...ck_doc_toc.py --fix_and_overwrite ``` """  import argparse from collections import defaultdict  import yaml ...

[View in documentation](check_doc_toc.py_docs.md)

### `check_doc_toc`

Occurrences: 2

Context: ...d (used in `make quality`):  ```bash python utils/check_doc_toc.py ```  Auto-sort the table of content if it is n...

[View in documentation](check_doc_toc.py_docs.md)

### `check_model_doc`

Occurrences: 2

Context: ...(new_doc, key=lambda s: s["title"].lower())   def check_model_doc(overwrite: bool = False):     """     Check that ...

[View in documentation](check_doc_toc.py_docs.md)

### `clean_model_doc_toc`

Occurrences: 2

Context: ...PATH_TO_TOC = "docs/source/en/_toctree.yml"   def clean_model_doc_toc(model_doc: list[dict]) -> list[dict]:     """    ...

[View in documentation](check_doc_toc.py_docs.md)

### `collections`

Occurrences: 1

Context: ...--fix_and_overwrite ``` """  import argparse from collections import defaultdict  import yaml   PATH_TO_TOC = "...

[View in documentation](check_doc_toc.py_docs.md)

### `defaultdict`

Occurrences: 2

Context: ... ``` """  import argparse from collections import defaultdict  import yaml   PATH_TO_TOC = "docs/source/en/_toc...

[View in documentation](check_doc_toc.py_docs.md)

### `duplicate_key`

Occurrences: 4

Context: ...s.items() if value > 1]      new_doc = []     for duplicate_key in duplicates:         titles = list({doc["title"...

[View in documentation](check_doc_toc.py_docs.md)

### `fix_and_overwrite`

Occurrences: 3

Context: ...style`):  ```bash python utils/check_doc_toc.py --fix_and_overwrite ``` """  import argparse from collections import ...

[View in documentation](check_doc_toc.py_docs.md)

### `modalities_docs`

Occurrences: 2

Context: ...act the modalities and clean them one by one.     modalities_docs = [(idx, section) for idx, section in enumerate(m...

[View in documentation](check_doc_toc.py_docs.md)

### `modality_doc`

Occurrences: 2

Context: ...ctions" in section]     diff = False     for idx, modality_doc in modalities_docs:         old_modality_doc = mo...

[View in documentation](check_doc_toc.py_docs.md)

### `model_doc`

Occurrences: 9

Context: ...source/en/_toctree.yml"   def clean_model_doc_toc(model_doc: list[dict]) -> list[dict]:     """     Cleans a ...

[View in documentation](check_doc_toc.py_docs.md)

### `model_idx`

Occurrences: 5

Context: ...idx]["sections"]      # Then to the model doc     model_idx = 0     while api_doc[model_idx]["title"] != "Mod...

[View in documentation](check_doc_toc.py_docs.md)

### `new_doc`

Occurrences: 4

Context: ...r key, value in counts.items() if value > 1]      new_doc = []     for duplicate_key in duplicates:        ...

[View in documentation](check_doc_toc.py_docs.md)

### `new_modality_doc`

Occurrences: 3

Context: ...d_modality_doc = modality_doc["sections"]         new_modality_doc = clean_model_doc_toc(old_modality_doc)          ...

[View in documentation](check_doc_toc.py_docs.md)

### `old_modality_doc`

Occurrences: 3

Context: ...for idx, modality_doc in modalities_docs:         old_modality_doc = modality_doc["sections"]         new_modality_d...

[View in documentation](check_doc_toc.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ether to fix inconsistencies.")     args = parser.parse_args()      check_model_doc(args.fix_and_overwrite) ...

[View in documentation](check_doc_toc.py_docs.md)

### `safe_load`

Occurrences: 1

Context: ...C, encoding="utf-8") as f:         content = yaml.safe_load(f.read())      # Get to the API doc     api_idx =...

[View in documentation](check_doc_toc.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...arser.add_argument("--fix_and_overwrite", action="store_true", help="Whether to fix inconsistencies.")     arg...

[View in documentation](check_doc_toc.py_docs.md)

### `yaml`

Occurrences: 3

Context: ...parse from collections import defaultdict  import yaml   PATH_TO_TOC = "docs/source/en/_toctree.yml"   d...

[View in documentation](check_doc_toc.py_docs.md)

