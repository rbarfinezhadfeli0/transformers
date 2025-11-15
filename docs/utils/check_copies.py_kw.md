# Keywords: check_copies.py

**File**: `utils/check_copies.py`
**Keywords extracted**: 129

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument("--file", type=str, def...

[View in documentation](check_copies.py_docs.md)

### `AttributeError`

Occurrences: 2

Context: ....strip().split("\n")             }         except AttributeError:             raise AttributeError("A model name i...

[View in documentation](check_copies.py_docs.md)

### `BertAttention`

Occurrences: 1

Context: ...ect, e.g. `transformers.models.bert.modeling_bert.BertAttention` or             `tests.models.llama.test_modeling...

[View in documentation](check_copies.py_docs.md)

### `BertJapanese`

Occurrences: 1

Context: ...n associated paper. MODELS_NOT_IN_README = [     "BertJapanese",     "Encoder decoder",     "FairSeq Machine-Tra...

[View in documentation](check_copies.py_docs.md)

### `BigBird`

Occurrences: 2

Context: ...Generation": "BERT For Sequence Generation",     "BigBird": "BigBird-RoBERTa",     "Data2VecAudio": "Data2V...

[View in documentation](check_copies.py_docs.md)

### `CopyCheckTester`

Occurrences: 1

Context: ... as the default value in the argument, otherwise `CopyCheckTester` will fail, as it uses a     # patched temp direc...

[View in documentation](check_copies.py_docs.md)

### `DonutSwin`

Occurrences: 1

Context: ...Data2Vec",     "Data2VecVision": "Data2Vec",     "DonutSwin": "Swin Transformer",     "Marian": "MarianMT",  ...

[View in documentation](check_copies.py_docs.md)

### `FairSeq`

Occurrences: 1

Context: ...[     "BertJapanese",     "Encoder decoder",     "FairSeq Machine-Translation",     "HerBERT",     "RetriBE...

[View in documentation](check_copies.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2020 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](check_copies.py_docs.md)

### `LlamaModelTest`

Occurrences: 1

Context: ...          `tests.models.llama.test_modeling_llama.LlamaModelTest.test_config`.         base_path (`str`):         ...

[View in documentation](check_copies.py_docs.md)

### `MaskFormerSwin`

Occurrences: 1

Context: ...Swin Transformer",     "Marian": "MarianMT",     "MaskFormerSwin": "Swin Transformer",     "OpenAI GPT-2": "GPT-2"...

[View in documentation](check_copies.py_docs.md)

### `OrderedDict`

Occurrences: 3

Context: ...port re import subprocess from collections import OrderedDict  from transformers.utils import direct_transforme...

[View in documentation](check_copies.py_docs.md)

### `SiglipVisionModel`

Occurrences: 1

Context: ...sionTextDualEncoder",     "CLIPVisionModel",     "SiglipVisionModel",     "ChineseCLIPVisionModel",     "VitPoseBackb...

[View in documentation](check_copies.py_docs.md)

### `TimmBackbone`

Occurrences: 1

Context: ...der",     "Speech2Text",     "Speech2Text2",     "TimmBackbone",     "Vision Encoder decoder",     "VisionTextDu...

[View in documentation](check_copies.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ... "block_with_name"],         ]:             raise ValueError(                 f"""Class defined in {filename} ...

[View in documentation](check_copies.py_docs.md)

### `VisionTextDualEncoder`

Occurrences: 1

Context: ...TimmBackbone",     "Vision Encoder decoder",     "VisionTextDualEncoder",     "CLIPVisionModel",     "SiglipVisionModel",...

[View in documentation](check_copies.py_docs.md)

### `VitPoseBackbone`

Occurrences: 1

Context: ...pVisionModel",     "ChineseCLIPVisionModel",     "VitPoseBackbone", ]  # Template for new entries to add in the mai...

[View in documentation](check_copies.py_docs.md)

### `_is_definition_header_ending_line`

Occurrences: 3

Context: ...rect_transformers_import(TRANSFORMERS_PATH)   def _is_definition_header_ending_line(line: str) -> bool:     # Helper function. Return...

[View in documentation](check_copies.py_docs.md)

### `_rep`

Occurrences: 3

Context: ...is the correct localized README.     """      def _rep(match):         title, model_link, paper_affiliat...

[View in documentation](check_copies.py_docs.md)

### `_sanity_check_splits`

Occurrences: 3

Context: ... or _is_definition_header_ending_line(line)   def _sanity_check_splits(splits_1, splits_2, is_class, filename):     """C...

[View in documentation](check_copies.py_docs.md)

### `_should_continue`

Occurrences: 3

Context: ..."^\s*\)(\s*->.*:|:)\s*$", line) is not None   def _should_continue(line: str, indent: str) -> bool:     # Helper fun...

[View in documentation](check_copies.py_docs.md)

### `add_argument`

Occurrences: 2

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument("--file", type=str, default=None, help="A specifi...

[View in documentation](check_copies.py_docs.md)

### `all_files`

Occurrences: 5

Context: ..."""     buffer = {}      if file is None:         all_files = glob.glob(os.path.join(TRANSFORMERS_PATH, "**/*...

[View in documentation](check_copies.py_docs.md)

### `all_test_files`

Occurrences: 2

Context: ...FORMERS_PATH, "**/*.py"), recursive=True)         all_test_files = glob.glob(os.path.join(MODEL_TEST_PATH, "**/*.p...

[View in documentation](check_copies.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...atically (used by `make fix-copies`). """  import argparse import glob import os import re import subprocess...

[View in documentation](check_copies.py_docs.md)

### `base_path`

Occurrences: 17

Context: ... find_code_in_transformers(     object_name: str, base_path: str | None = None, return_indices: bool = False ...

[View in documentation](check_copies.py_docs.md)

### `block_end_index`

Occurrences: 4

Context: ...      name = block_found.groups()[0]              block_end_index = find_block_end(lines, index, indent + 4)       ...

[View in documentation](check_copies.py_docs.md)

### `block_found`

Occurrences: 3

Context: ...    # if found, it will be an inner block         block_found = re.search(rf"^{indent_str}((class|def)\s+\S+)(\...

[View in documentation](check_copies.py_docs.md)

### `block_name`

Occurrences: 1

Context: ..., int, int]]`: A list of elements with the form `(block_name, start_index, end_index)`.     """     splits = [...

[View in documentation](check_copies.py_docs.md)

### `block_start_index`

Occurrences: 7

Context: ...end((target_block_name, start_index, index))      block_start_index, prev_block_end_index = index, index     while in...

[View in documentation](check_copies.py_docs.md)

### `block_with_name`

Occurrences: 4

Context: ...me")         ):             block_names_1.append("block_with_name")      for block in splits_2[1:]:         if bloc...

[View in documentation](check_copies.py_docs.md)

### `block_without_name`

Occurrences: 6

Context: ...ithout_name_"):             block_names_1.append("block_without_name")         elif not block[0].startswith("_empty_bl...

[View in documentation](check_copies.py_docs.md)

### `block_without_name_idx`

Occurrences: 4

Context: ...citly specified     indent_str = " " * indent     block_without_name_idx = 0     empty_block_idx = 0      # Find the lines...

[View in documentation](check_copies.py_docs.md)

### `check_codes_match`

Occurrences: 2

Context: ...a:\n") :] if has_indent else formatted_code   def check_codes_match(observed_code: str, theoretical_code: str) -> int...

[View in documentation](check_copies.py_docs.md)

### `check_copies`

Occurrences: 7

Context: ... the root of the repo with:  ```bash python utils/check_copies.py ```  for a check that will error in case of in...

[View in documentation](check_copies.py_docs.md)

### `check_readme`

Occurrences: 1

Context: ...l name with the name it has in the README for the check_readme check SPECIAL_MODEL_NAMES = {     "Bert Generatio...

[View in documentation](check_copies.py_docs.md)

### `code_line`

Occurrences: 3

Context: ...   code = code.removesuffix("\n")             for code_line in code.split("\n"):                 orig_idx += ...

[View in documentation](check_copies.py_docs.md)

### `code_splits`

Occurrences: 6

Context: ...e (`str`):             The object's code.         code_splits (`List[Tuple[str, int, int]]`):             `code...

[View in documentation](check_copies.py_docs.md)

### `collections`

Occurrences: 1

Context: ...t glob import os import re import subprocess from collections import OrderedDict  from transformers.utils impor...

[View in documentation](check_copies.py_docs.md)

### `convert_to_localized_md`

Occurrences: 1

Context: ...d(current_line)      return "".join(result)   def convert_to_localized_md(model_list: str, localized_model_list: str, forma...

[View in documentation](check_copies.py_docs.md)

### `converted_model`

Occurrences: 5

Context: ...             # Synchronize title link             converted_model = _re_capture_title_link.sub(                 f"*...

[View in documentation](check_copies.py_docs.md)

### `current_line`

Occurrences: 8

Context: ...ex += 1     start_index += 1      result = []     current_line = ""     end_index = start_index      # Keep goin...

[View in documentation](check_copies.py_docs.md)

### `diff_index`

Occurrences: 11

Context: ...ompare with the function/class names ignored.     diff_index = 0     if theoretical_code_header != observed_co...

[View in documentation](check_copies.py_docs.md)

### `direct_transformers_import`

Occurrences: 2

Context: ...mport OrderedDict  from transformers.utils import direct_transformers_import   # All paths are set with the intent you should ...

[View in documentation](check_copies.py_docs.md)

### `empty_block_idx`

Occurrences: 4

Context: ...= " " * indent     block_without_name_idx = 0     empty_block_idx = 0      # Find the lines for the definition head...

[View in documentation](check_copies.py_docs.md)

### `end_context`

Occurrences: 2

Context: ... start_context = min(start_index - 10, 0)         end_context = min(end_index + 10, len(lines))         raise V...

[View in documentation](check_copies.py_docs.md)

### `end_index`

Occurrences: 16

Context: ...o_blocks(     lines: list[str], start_index: int, end_index: int, indent: int, backtrace: bool = False ) -> l...

[View in documentation](check_copies.py_docs.md)

### `end_prompt`

Occurrences: 16

Context: ...y provides the following architectures",         "end_prompt": "1. Want to contribute a new model?",         "...

[View in documentation](check_copies.py_docs.md)

### `find_block_end`

Occurrences: 4

Context: ...d to be copies have different structures.")   def find_block_end(lines: list[str], start_index: int, indent: int) ...

[View in documentation](check_copies.py_docs.md)

### `find_code_and_splits`

Occurrences: 2

Context: ...per(), obj2.upper(), code)      return code   def find_code_and_splits(object_name: str, base_path: str, buffer: dict | ...

[View in documentation](check_copies.py_docs.md)

### `find_code_in_transformers`

Occurrences: 2

Context: ...block_end_index, index))      return splits   def find_code_in_transformers(     object_name: str, base_path: str | None = No...

[View in documentation](check_copies.py_docs.md)

### `fix_and_overwrite`

Occurrences: 4

Context: ...ency`) or  ```bash python utils/check_copies.py --fix_and_overwrite ```  for a check that will fix all inconsistencie...

[View in documentation](check_copies.py_docs.md)

### `format_model_list`

Occurrences: 14

Context: ...": "1. Want to contribute a new model?",         "format_model_list": (             "**[{title}]({model_link})** (fro...

[View in documentation](check_copies.py_docs.md)

### `format_str`

Occurrences: 3

Context: ...ed_md(model_list: str, localized_model_list: str, format_str: str) -> tuple[bool, str]:     """     Compare th...

[View in documentation](check_copies.py_docs.md)

### `formatted_code`

Occurrences: 3

Context: ..._indent:         code = f"class Bla:\n{code}"     formatted_code = run_ruff(code)     return formatted_code[len("c...

[View in documentation](check_copies.py_docs.md)

### `get_indent`

Occurrences: 5

Context: ...h, return_indices=True         )         indent = get_indent(code)          # Split the code into blocks      ...

[View in documentation](check_copies.py_docs.md)

### `get_model_list`

Occurrences: 1

Context: ...-fix_and_overwrite` to fix them."         )   def get_model_list(filename: str, start_prompt: str, end_prompt: str...

[View in documentation](check_copies.py_docs.md)

### `glob`

Occurrences: 5

Context: ...y `make fix-copies`). """  import argparse import glob import os import re import subprocess from collec...

[View in documentation](check_copies.py_docs.md)

### `has_indent`

Occurrences: 3

Context: ...s:         `str`: The formatted code.     """     has_indent = len(get_indent(code)) > 0     if has_indent:   ...

[View in documentation](check_copies.py_docs.md)

### `idx_to_orig_idx_mapping_for_observed_code_lines`

Occurrences: 3

Context: ... so we can have the correct `diff_index`.         idx_to_orig_idx_mapping_for_observed_code_lines = {}         idx = -1         orig_idx = -1      ...

[View in documentation](check_copies.py_docs.md)

### `ignored_existing_block_index`

Occurrences: 6

Context: ...d them during the         #   comparison.         ignored_existing_block_index = 0         ignored_new_block_index = 0         f...

[View in documentation](check_copies.py_docs.md)

### `ignored_new_block_index`

Occurrences: 7

Context: ...         ignored_existing_block_index = 0         ignored_new_block_index = 0         for name in list(observed_code_blocks...

[View in documentation](check_copies.py_docs.md)

### `indent_str`

Occurrences: 3

Context: ...eans inner blocks unless explicitly specified     indent_str = " " * indent     block_without_name_idx = 0    ...

[View in documentation](check_copies.py_docs.md)

### `is_class`

Occurrences: 7

Context: ...e)   def _sanity_check_splits(splits_1, splits_2, is_class, filename):     """Check the two (inner) block st...

[View in documentation](check_copies.py_docs.md)

### `is_copy_consistent`

Occurrences: 2

Context: ...  return diff_index         diff_index += 1   def is_copy_consistent(     filename: str, overwrite: bool = False, buff...

[View in documentation](check_copies.py_docs.md)

### `line`

Occurrences: 31

Context: ...he README is complete (has all models) and adds a line to complete if there is a model missing.  Use fro...

[View in documentation](check_copies.py_docs.md)

### `line_index`

Occurrences: 31

Context: ...ent = " " * indent     # enter the block body     line_index = start_index + 1      while line_index < len(lin...

[View in documentation](check_copies.py_docs.md)

### `localized_model_index`

Occurrences: 14

Context: ...)      if len(localized_model_list) == 0:         localized_model_index = {}     else:         try:             localized...

[View in documentation](check_copies.py_docs.md)

### `localized_model_list`

Occurrences: 4

Context: ...t)   def convert_to_localized_md(model_list: str, localized_model_list: str, format_str: str) -> tuple[bool, str]:     "...

[View in documentation](check_copies.py_docs.md)

### `model_doc`

Occurrences: 1

Context: ...e}](https://huggingface.co/docs/main/transformers/model_doc/{model_type})** (from "     "<FILL INSTITUTION>) ...

[View in documentation](check_copies.py_docs.md)

### `model_keys`

Occurrences: 3

Context: ...in localized READMEs cannot be recognized.")      model_keys = [re.search(r"\*\*\[([^\]]*)", line).groups()[0]...

[View in documentation](check_copies.py_docs.md)

### `model_link`

Occurrences: 18

Context: ... "format_model_list": (             "**[{title}]({model_link})** (from {paper_affiliations}) released with the...

[View in documentation](check_copies.py_docs.md)

### `model_list`

Occurrences: 4

Context: ...urn "".join(result)   def convert_to_localized_md(model_list: str, localized_model_list: str, format_str: str)...

[View in documentation](check_copies.py_docs.md)

### `model_name`

Occurrences: 1

Context: ...e missing models. README_TEMPLATE = (     "1. **[{model_name}](https://huggingface.co/docs/main/transformers/m...

[View in documentation](check_copies.py_docs.md)

### `model_type`

Occurrences: 1

Context: .../huggingface.co/docs/main/transformers/model_doc/{model_type})** (from "     "<FILL INSTITUTION>) released wit...

[View in documentation](check_copies.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...ame of the object, e.g. `transformers.models.bert.modeling_bert.BertAttention` or             `tests.models.llama...

[View in documentation](check_copies.py_docs.md)

### `name`

Occurrences: 42

Context: ...lowing 3 cases:          - a single block without name:              class foo:                 a = 1   ...

[View in documentation](check_copies.py_docs.md)

### `names`

Occurrences: 6

Context: ... since we need to compare with the function/class names ignored.     diff_index = 0     if theoretical_co...

[View in documentation](check_copies.py_docs.md)

### `new_diffs`

Occurrences: 2

Context: ...diffs = []     for filename in all_files:         new_diffs = is_copy_consistent(filename, overwrite, buffer)...

[View in documentation](check_copies.py_docs.md)

### `object_name`

Occurrences: 18

Context: ...eturn splits   def find_code_in_transformers(     object_name: str, base_path: str | None = None, return_indice...

[View in documentation](check_copies.py_docs.md)

### `observed_code`

Occurrences: 10

Context: ...ndent else formatted_code   def check_codes_match(observed_code: str, theoretical_code: str) -> int | None:     "...

[View in documentation](check_copies.py_docs.md)

### `observed_code_blocks`

Occurrences: 14

Context: ...dict mapping block names to blocks' code)         observed_code_blocks = OrderedDict()         for name, start, end in o...

[View in documentation](check_copies.py_docs.md)

### `observed_code_header`

Occurrences: 5

Context: ...nd `None` if the codes         match.     """     observed_code_header = observed_code.split("\n")[0]     theoretical_co...

[View in documentation](check_copies.py_docs.md)

### `observed_code_splits`

Occurrences: 3

Context: ...    # Split the observed code into blocks         observed_code_splits = split_code_into_blocks(lines, start_index, line...

[View in documentation](check_copies.py_docs.md)

### `observed_line`

Occurrences: 2

Context: ...der:         return 0      diff_index = 1     for observed_line, theoretical_line in zip(observed_code.split("\n"...

[View in documentation](check_copies.py_docs.md)

### `observed_obj_name`

Occurrences: 2

Context: ...er) is not None:             try:                 observed_obj_name = re_pattern.search(observed_code_header).groups(...

[View in documentation](check_copies.py_docs.md)

### `orig_idx`

Occurrences: 3

Context: ...observed_code_lines = {}         idx = -1         orig_idx = -1         observed_code = ""         for name,...

[View in documentation](check_copies.py_docs.md)

### `orig_name`

Occurrences: 6

Context: ...tical_code_blocks = {             name_mappings_1[orig_name]: theoretical_code_blocks[name_mappings_1[orig_na...

[View in documentation](check_copies.py_docs.md)

### `paper_affiliations`

Occurrences: 16

Context: ...(             "**[{title}]({model_link})** (from {paper_affiliations}) released with the paper {paper_title_link} by" ...

[View in documentation](check_copies.py_docs.md)

### `paper_authors`

Occurrences: 16

Context: ...h the paper {paper_title_link} by"             " {paper_authors}.{supplements}"         ),     },     "README_zh-...

[View in documentation](check_copies.py_docs.md)

### `paper_link`

Occurrences: 2

Context: ...le_link is not None:                 paper_title, paper_link = paper_title_link.groups()                 conve...

[View in documentation](check_copies.py_docs.md)

### `paper_title`

Occurrences: 2

Context: ... if paper_title_link is not None:                 paper_title, paper_link = paper_title_link.groups()          ...

[View in documentation](check_copies.py_docs.md)

### `paper_title_link`

Occurrences: 19

Context: ...om {paper_affiliations}) released with the paper {paper_title_link} by"             " {paper_authors}.{supplements}"...

[View in documentation](check_copies.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ether to fix inconsistencies.")     args = parser.parse_args()      check_copies(args.fix_and_overwrite, args....

[View in documentation](check_copies.py_docs.md)

### `prev_block_end_index`

Occurrences: 10

Context: ...ame, start_index, index))      block_start_index, prev_block_end_index = index, index     while index < end_index:      ...

[View in documentation](check_copies.py_docs.md)

### `prev_block_name`

Occurrences: 6

Context: ..._start_index]).strip()) == 0:                     prev_block_name = f"_empty_block_{empty_block_idx}"              ...

[View in documentation](check_copies.py_docs.md)

### `re_pattern`

Occurrences: 4

Context: ...c_match = re.compile(r"def\s+([^\(]+)\(")     for re_pattern in [_re_class_match, _re_func_match]:         if ...

[View in documentation](check_copies.py_docs.md)

### `readmes_match`

Occurrences: 5

Context: ...keys in localized README not in the main one.     readmes_match = not any(k not in model_keys for k in localized_...

[View in documentation](check_copies.py_docs.md)

### `replace_code`

Occurrences: 3

Context: ...ex, end_index)) if return_indices else code   def replace_code(code: str, replace_pattern: str) -> str:     """R...

[View in documentation](check_copies.py_docs.md)

### `replace_pattern`

Occurrences: 9

Context: ...n_indices else code   def replace_code(code: str, replace_pattern: str) -> str:     """Replace `code` by a pattern ...

[View in documentation](check_copies.py_docs.md)

### `return_indices`

Occurrences: 5

Context: ...  object_name: str, base_path: str | None = None, return_indices: bool = False ) -> str | tuple[list[str], int, in...

[View in documentation](check_copies.py_docs.md)

### `run_ruff`

Occurrences: 2

Context: ...)\S", lines[idx]).groups()[0]     return ""   def run_ruff(code, check=False):     if check:         command...

[View in documentation](check_copies.py_docs.md)

### `search_re`

Occurrences: 2

Context: ...es` is going to change (if `overwrite=True`).     search_re = _re_copy_warning_for_test_file if filename.star...

[View in documentation](check_copies.py_docs.md)

### `should_continue`

Occurrences: 3

Context: ...there is sth. special `# End copy"` here.         should_continue = True         while line_index < len(lines) and ...

[View in documentation](check_copies.py_docs.md)

### `sorted_index`

Occurrences: 2

Context: ...calized_model_index[title] = converted_model      sorted_index = sorted(localized_model_index.items(), key=lambd...

[View in documentation](check_copies.py_docs.md)

### `split_code_into_blocks`

Occurrences: 5

Context: ...uctures of the corresponding code block given by `split_code_into_blocks` match.      For the case of `class`, they must b...

[View in documentation](check_copies.py_docs.md)

### `start_context`

Occurrences: 2

Context: ...      ).groups()[0]     except Exception:         start_context = min(start_index - 10, 0)         end_context = ...

[View in documentation](check_copies.py_docs.md)

### `start_index`

Occurrences: 34

Context: ...uctures.")   def find_block_end(lines: list[str], start_index: int, indent: int) -> int:     """     Find the e...

[View in documentation](check_copies.py_docs.md)

### `start_prompt`

Occurrences: 16

Context: ...y need to be updated.     "README.md": {         "start_prompt": "🤗 Transformers currently provides the followin...

[View in documentation](check_copies.py_docs.md)

### `store_true`

Occurrences: 1

Context: ...arser.add_argument("--fix_and_overwrite", action="store_true", help="Whether to fix inconsistencies.")     arg...

[View in documentation](check_copies.py_docs.md)

### `stylify`

Occurrences: 4

Context: ...t=code.encode())     return stdout.decode()   def stylify(code: str) -> str:     """     Applies the ruff p...

[View in documentation](check_copies.py_docs.md)

### `subprocess`

Occurrences: 5

Context: ...t argparse import glob import os import re import subprocess from collections import OrderedDict  from transfo...

[View in documentation](check_copies.py_docs.md)

### `target_block_name`

Occurrences: 2

Context: ... of the target class/func header     try:         target_block_name = re.search(             rf"^{' ' * (indent - 4)}...

[View in documentation](check_copies.py_docs.md)

### `target_end_index`

Occurrences: 2

Context: ...  else:         code, (lines, target_start_index, target_end_index) = find_code_in_transformers(             object_...

[View in documentation](check_copies.py_docs.md)

### `target_lines`

Occurrences: 2

Context: ...t's code, and its blocks         try:             target_lines, theoretical_code, theoretical_code_splits = find...

[View in documentation](check_copies.py_docs.md)

### `target_start_index`

Occurrences: 2

Context: ...name, base_path)]     else:         code, (lines, target_start_index, target_end_index) = find_code_in_transformers(  ...

[View in documentation](check_copies.py_docs.md)

### `test_config`

Occurrences: 1

Context: ...s.models.llama.test_modeling_llama.LlamaModelTest.test_config`.         base_path (`str`):             The path...

[View in documentation](check_copies.py_docs.md)

### `test_modeling_llama`

Occurrences: 1

Context: ...BertAttention` or             `tests.models.llama.test_modeling_llama.LlamaModelTest.test_config`.         base_path (`...

[View in documentation](check_copies.py_docs.md)

### `theoretical_code`

Occurrences: 16

Context: ..._code   def check_codes_match(observed_code: str, theoretical_code: str) -> int | None:     """     Checks if two ve...

[View in documentation](check_copies.py_docs.md)

### `theoretical_code_blocks`

Occurrences: 13

Context: ...          # code replaced by the patterns         theoretical_code_blocks = OrderedDict()         for name, start, end in t...

[View in documentation](check_copies.py_docs.md)

### `theoretical_code_blocks_clean`

Occurrences: 2

Context: ...sion used to check if there is a mismatch         theoretical_code_blocks_clean = {             k: v             for k, v in theo...

[View in documentation](check_copies.py_docs.md)

### `theoretical_code_header`

Occurrences: 6

Context: ...ed_code_header = observed_code.split("\n")[0]     theoretical_code_header = theoretical_code.split("\n")[0]      # Catch th...

[View in documentation](check_copies.py_docs.md)

### `theoretical_code_splits`

Occurrences: 3

Context: ... try:             target_lines, theoretical_code, theoretical_code_splits = find_code_and_splits(                 object_na...

[View in documentation](check_copies.py_docs.md)

### `theoretical_code_to_write`

Occurrences: 3

Context: ... 1])             if overwrite:                 # `theoretical_code_to_write` is a single string but may have several lines.  ...

[View in documentation](check_copies.py_docs.md)

### `theoretical_indent`

Occurrences: 3

Context: ...    theoretical_code_blocks[name] = code          theoretical_indent = get_indent(theoretical_code)          # `start_...

[View in documentation](check_copies.py_docs.md)

### `theoretical_line`

Occurrences: 2

Context: ...turn 0      diff_index = 1     for observed_line, theoretical_line in zip(observed_code.split("\n")[1:], theoretical...

[View in documentation](check_copies.py_docs.md)

### `theoretical_name`

Occurrences: 2

Context: ...              )              try:                 theoretical_name = re_pattern.search(theoretical_code_header).grou...

[View in documentation](check_copies.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...process from collections import OrderedDict  from transformers.utils import direct_transformers_import   # All paths a...

[View in documentation](check_copies.py_docs.md)

### `transformers_module`

Occurrences: 1

Context: ...nsformers module imported is the one in the repo. transformers_module = direct_transformers_import(TRANSFORMERS_PATH)  ...

[View in documentation](check_copies.py_docs.md)

