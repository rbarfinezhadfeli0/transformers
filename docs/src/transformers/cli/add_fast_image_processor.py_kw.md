# Keywords: add_fast_image_processor.py

**File**: `src/transformers/cli/add_fast_image_processor.py`
**Keywords extracted**: 102

---

## Keyword Index

### `Annotated`

Occurrences: 2

Context: ... date from pathlib import Path from typing import Annotated  import typer  from ..utils import logging   logg...

[View in documentation](add_fast_image_processor.py_docs.md)

### `BaseImageProcessorFast`

Occurrences: 5

Context: ...= "\n\nfrom ...image_processing_utils_fast import BaseImageProcessorFast\n\n\n"     content_header = get_fast_image_proces...

[View in documentation](add_fast_image_processor.py_docs.md)

### `HuggingFace`

Occurrences: 2

Context: ...# Copyright 2024 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](add_fast_image_processor.py_docs.md)

### `ImageProcessor`

Occurrences: 5

Context: ...nd object starting with "class " and ending with "ImageProcessor", including "ImageProcessor" in the match     ima...

[View in documentation](add_fast_image_processor.py_docs.md)

### `LlavaNextImageProcessorFast`

Occurrences: 1

Context: ...cessor requiring more complex augmentations, see `LlavaNextImageProcessorFast`.\n\n"         "    # Default values should be ch...

[View in documentation](add_fast_image_processor.py_docs.md)

### `OptionalDependencyNotAvailable`

Occurrences: 4

Context: ...vision_available():\n"             "        raise OptionalDependencyNotAvailable()\n"             "except OptionalDependencyNotAva...

[View in documentation](add_fast_image_processor.py_docs.md)

### `Path`

Occurrences: 2

Context: ... re from datetime import date from pathlib import Path from typing import Annotated  import typer  from ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `ValueError`

Occurrences: 7

Context: ...f not image_processing_module_file:         raise ValueError(f"No image processing module found in {model_modu...

[View in documentation](add_fast_image_processor.py_docs.md)

### `__init__`

Occurrences: 7

Context: ...:     """     Add the fast image processor to the __init__.py file of the model.     """     with open(TRANS...

[View in documentation](add_fast_image_processor.py_docs.md)

### `add_fast_image_processor`

Occurrences: 1

Context: ...SFORMERS_PATH.parent.parent  ### Entrypoint   def add_fast_image_processor(     model_name: Annotated[str, typer.Argument(he...

[View in documentation](add_fast_image_processor.py_docs.md)

### `add_fast_image_processor_file`

Occurrences: 2

Context: ...r_name,         model_name=model_name,     )      add_fast_image_processor_file(         fast_image_processing_module_file=fast_i...

[View in documentation](add_fast_image_processor.py_docs.md)

### `add_fast_image_processor_to_auto`

Occurrences: 2

Context: ...r_name,         model_name=model_name,     )      add_fast_image_processor_to_auto(         image_processor_name=image_processor_nam...

[View in documentation](add_fast_image_processor.py_docs.md)

### `add_fast_image_processor_to_doc`

Occurrences: 2

Context: ...cessor_name=fast_image_processor_name,     )      add_fast_image_processor_to_doc(         fast_image_processor_name=fast_image_pro...

[View in documentation](add_fast_image_processor.py_docs.md)

### `add_fast_image_processor_to_model_init`

Occurrences: 2

Context: ...me} to {fast_image_processing_module_file}")      add_fast_image_processor_to_model_init(         fast_image_processing_module_file=fast_i...

[View in documentation](add_fast_image_processor.py_docs.md)

### `add_fast_image_processor_to_tests`

Occurrences: 2

Context: ...r_name,         model_name=model_name,     )      add_fast_image_processor_to_tests(         fast_image_processor_name=fast_image_pro...

[View in documentation](add_fast_image_processor.py_docs.md)

### `added_import_statement_block`

Occurrences: 3

Context: ..._image_processor_name[:-4]}\n"         )          added_import_statement_block = (             "    try:\n        if not is_torc...

[View in documentation](add_fast_image_processor.py_docs.md)

### `added_import_structure_block`

Occurrences: 3

Context: ... ["{fast_image_processor_name[:-4]}"]\n'          added_import_structure_block = (             "try:\n    if not is_torchvision_...

[View in documentation](add_fast_image_processor.py_docs.md)

### `arg_name`

Occurrences: 2

Context: ... init_signature_block.split(":")     arg_names = [arg_name.split("\n")[-1].strip() for arg_name in arg_names...

[View in documentation](add_fast_image_processor.py_docs.md)

### `arg_names`

Occurrences: 4

Context: ...    init_signature_block = init.split(")")[0]     arg_names = init_signature_block.split(":")     arg_names =...

[View in documentation](add_fast_image_processor.py_docs.md)

### `auto_docstring`

Occurrences: 2

Context: ...t_base_file)     content_base_file = (         f"@auto_docstring\n"         f"class {fast_image_processor_name}(Ba...

[View in documentation](add_fast_image_processor.py_docs.md)

### `base_doc_string`

Occurrences: 3

Context: ...rror(f"No doc files found for {model_name}")      base_doc_string = (         f"## {fast_image_processor_name[:-4]}...

[View in documentation](add_fast_image_processor.py_docs.md)

### `base_import_string`

Occurrences: 3

Context: ...# add the fast image processor to the imports     base_import_string = f"    from transformers import {fast_image_proc...

[View in documentation](add_fast_image_processor.py_docs.md)

### `block`

Occurrences: 11

Context: ... in the updated format         # get the indented block after if TYPE_CHECKING: and before else:, append ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `block_content`

Occurrences: 2

Context: ...n't find the 'if TYPE_CHECKING' block.")          block_content = match.group("if_block")  # The captured import ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `block_regex`

Occurrences: 2

Context: ... content         # Step 1: Find the block         block_regex = re.compile(             r"if TYPE_CHECKING:\n(?...

[View in documentation](add_fast_image_processor.py_docs.md)

### `content_base_file`

Occurrences: 15

Context: ...module_file, "r", encoding="utf-8") as f:         content_base_file = f.read()      # regex to find object starting w...

[View in documentation](add_fast_image_processor.py_docs.md)

### `content_header`

Occurrences: 12

Context: ... commented lines at the beginning of the file     content_header = re.search(r"^# coding=utf-8\n(#[^\n]*\n)*", con...

[View in documentation](add_fast_image_processor.py_docs.md)

### `crop_size`

Occurrences: 7

Context: ...    "    default_to_square = None\n"         "    crop_size = None\n"         "    do_resize = None\n"       ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `date`

Occurrences: 2

Context: ...License. import os import re from datetime import date from pathlib import Path from typing import Annot...

[View in documentation](add_fast_image_processor.py_docs.md)

### `datetime`

Occurrences: 1

Context: ...tions under the License. import os import re from datetime import date from pathlib import Path from typing ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `default_args`

Occurrences: 2

Context: ...me in arg_names]     # get the default values     default_args = re.findall(r"= (.*?)(?:,|\))", init_signature_b...

[View in documentation](add_fast_image_processor.py_docs.md)

### `default_args_dict`

Occurrences: 25

Context: ...gnature_block)      # build default args dict     default_args_dict = dict(zip(arg_names, default_args))     pattern_...

[View in documentation](add_fast_image_processor.py_docs.md)

### `default_to_square`

Occurrences: 5

Context: ... None\n"         "    size = None\n"         "    default_to_square = None\n"         "    crop_size = None\n"       ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `do_center_crop`

Occurrences: 3

Context: ...\n"         "    do_resize = None\n"         "    do_center_crop = None\n"         "    do_rescale = None\n"      ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `do_convert_rgb`

Occurrences: 3

Context: ...         "    do_normalize = None\n"         "    do_convert_rgb = None\n\n\n"         f'__all__ = ["{fast_image_p...

[View in documentation](add_fast_image_processor.py_docs.md)

### `do_normalize`

Occurrences: 3

Context: ...n"         "    do_rescale = None\n"         "    do_normalize = None\n"         "    do_convert_rgb = None\n\n\...

[View in documentation](add_fast_image_processor.py_docs.md)

### `do_rescale`

Occurrences: 3

Context: ...       "    do_center_crop = None\n"         "    do_rescale = None\n"         "    do_normalize = None\n"    ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `do_resize`

Occurrences: 3

Context: ...\n"         "    crop_size = None\n"         "    do_resize = None\n"         "    do_center_crop = None\n"  ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `doc_file`

Occurrences: 3

Context: ...image_processor_name}\n    - preprocess"      for doc_file in doc_files:         with open(doc_file, "r", en...

[View in documentation](add_fast_image_processor.py_docs.md)

### `doc_files`

Occurrences: 5

Context: ... / "docs" / "source"     # find the doc files     doc_files = list(doc_source.glob(f"*/model_doc/{model_name}...

[View in documentation](add_fast_image_processor.py_docs.md)

### `doc_source`

Occurrences: 3

Context: ...ge processor to the model's doc file.     """     doc_source = REPO_PATH / "docs" / "source"     # find the do...

[View in documentation](add_fast_image_processor.py_docs.md)

### `existing_imports`

Occurrences: 12

Context: ...atch):         # Extract existing imports         existing_imports = (match.group(1) or match.group(2)).split(",")  ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `fast_doc_string`

Occurrences: 3

Context: ...processor_name[:-4]}\n    - preprocess"     )     fast_doc_string = f"## {fast_image_processor_name}\n\n[[autodoc]]...

[View in documentation](add_fast_image_processor.py_docs.md)

### `fast_image_processing_class`

Occurrences: 3

Context: ...ss = " and add a line after it starting with "    fast_image_processing_class = "     image_processing_class_line = re.search(r...

[View in documentation](add_fast_image_processor.py_docs.md)

### `fast_image_processing_class_line`

Occurrences: 2

Context: ...e in {test_file}. Skipping.")         return      fast_image_processing_class_line = (         f"    fast_image_processing_class = {...

[View in documentation](add_fast_image_processor.py_docs.md)

### `fast_image_processing_module_file`

Occurrences: 24

Context: ...rocessor_name = image_processor_name + "Fast"     fast_image_processing_module_file = image_processing_module_file.replace(".py", "_f...

[View in documentation](add_fast_image_processor.py_docs.md)

### `fast_image_processor_name`

Occurrences: 39

Context: ...mage_processor_name = image_processor_name[0]     fast_image_processor_name = image_processor_name + "Fast"     fast_image_pr...

[View in documentation](add_fast_image_processor.py_docs.md)

### `fast_import_string`

Occurrences: 3

Context: ...mers import {fast_image_processor_name[:-4]}"     fast_import_string = (         f"    if is_torchvision_available():\...

[View in documentation](add_fast_image_processor.py_docs.md)

### `file_name`

Occurrences: 3

Context: ...en(image_processing_module_file) > 1:         for file_name in image_processing_module_file:             if n...

[View in documentation](add_fast_image_processor.py_docs.md)

### `found`

Occurrences: 5

Context: ...    raise ValueError(f"No image processing module found in {model_module}")     elif len(image_processing...

[View in documentation](add_fast_image_processor.py_docs.md)

### `get_fast_image_processing_content_header`

Occurrences: 3

Context: ...-8") as f:         f.write(updated_content)   def get_fast_image_processing_content_header(content: str) -> str:     """     Get the header ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...r  from ..utils import logging   logger = logging.get_logger(__name__)  # pylint: disable=invalid-name   CURRE...

[View in documentation](add_fast_image_processor.py_docs.md)

### `if_block`

Occurrences: 4

Context: ... re.compile(             r"if TYPE_CHECKING:\n(?P<if_block>.*?)(?=\s*else:)",             re.DOTALL,        ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `image_mean`

Occurrences: 10

Context: ...d\n"         "    resample = None\n"         "    image_mean = None\n"         "    image_std = None\n"       ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `image_processing`

Occurrences: 1

Context: ..._processing_module_file = list(model_module.glob("image_processing*.py"))     if not image_processing_module_file:  ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `image_processing_auto`

Occurrences: 2

Context: ...ith open(TRANSFORMERS_PATH / "models" / "auto" / "image_processing_auto.py", "r", encoding="utf-8") as f:         content...

[View in documentation](add_fast_image_processor.py_docs.md)

### `image_processing_class`

Occurrences: 3

Context: ...import_string)      # get line starting with "    image_processing_class = " and add a line after it starting with "    fa...

[View in documentation](add_fast_image_processor.py_docs.md)

### `image_processing_class_line`

Occurrences: 4

Context: ...ing with "    fast_image_processing_class = "     image_processing_class_line = re.search(r"    image_processing_class = .*", u...

[View in documentation](add_fast_image_processor.py_docs.md)

### `image_processing_module_file`

Occurrences: 11

Context: ...e = TRANSFORMERS_PATH / "models" / model_name     image_processing_module_file = list(model_module.glob("image_processing*.py"))...

[View in documentation](add_fast_image_processor.py_docs.md)

### `image_processing_utils_fast`

Occurrences: 2

Context: ...rocessor file.     """     imports = "\n\nfrom ...image_processing_utils_fast import BaseImageProcessorFast\n\n\n"     content_...

[View in documentation](add_fast_image_processor.py_docs.md)

### `image_processor_name`

Occurrences: 11

Context: ...sor", including "ImageProcessor" in the match     image_processor_name = re.findall(r"class (\w*ImageProcessor)", conten...

[View in documentation](add_fast_image_processor.py_docs.md)

### `image_std`

Occurrences: 10

Context: ...n"         "    image_mean = None\n"         "    image_std = None\n"         "    size = None\n"         "  ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `image_utils`

Occurrences: 1

Context: ...utils_imports.sort()         imports += f"from ...image_utils import {', '.join(image_utils_imports)}\n"      i...

[View in documentation](add_fast_image_processor.py_docs.md)

### `image_utils_imports`

Occurrences: 7

Context: ...g_utils_fast import BaseImageProcessorFast\n"     image_utils_imports = []     if default_args_dict.get("resample") is ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `init_signature_block`

Occurrences: 3

Context: ...base_file         )     init = match.group(0)     init_signature_block = init.split(")")[0]     arg_names = init_signatu...

[View in documentation](add_fast_image_processor.py_docs.md)

### `is_torchvision_available`

Occurrences: 10

Context: ...ve an init file in the old format          # add "is_torchvision_available" import to from ...utils import (         # Regex...

[View in documentation](add_fast_image_processor.py_docs.md)

### `logging`

Occurrences: 2

Context: ...port Annotated  import typer  from ..utils import logging   logger = logging.get_logger(__name__)  # pylint...

[View in documentation](add_fast_image_processor.py_docs.md)

### `match`

Occurrences: 24

Context: ...mageProcessor", including "ImageProcessor" in the match     image_processor_name = re.findall(r"class (\w...

[View in documentation](add_fast_image_processor.py_docs.md)

### `match_default_crop_size`

Occurrences: 3

Context: ...op_size if crop_size is not None else\s+(.*)"     match_default_crop_size = re.findall(pattern_default_crop_size, init)    ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `match_default_image_mean`

Occurrences: 3

Context: ...e_mean if image_mean is not None else\s+(.*)"     match_default_image_mean = re.findall(pattern_default_image_mean, init)   ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `match_default_image_std`

Occurrences: 3

Context: ...age_std if image_std is not None else\s+(.*)"     match_default_image_std = re.findall(pattern_default_image_std, init)    ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `match_default_size`

Occurrences: 3

Context: ..."size = size if size is not None else\s+(.*)"     match_default_size = re.findall(pattern_default_size, init)     defa...

[View in documentation](add_fast_image_processor.py_docs.md)

### `model_doc`

Occurrences: 2

Context: ...oc files     doc_files = list(doc_source.glob(f"*/model_doc/{model_name}.md"))     if not doc_files:         ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `model_module`

Occurrences: 3

Context: ...processor file in the model's folder.     """     model_module = TRANSFORMERS_PATH / "models" / model_name     i...

[View in documentation](add_fast_image_processor.py_docs.md)

### `model_name`

Occurrences: 19

Context: ...## Entrypoint   def add_fast_image_processor(     model_name: Annotated[str, typer.Argument(help="The name of ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `new_entry`

Occurrences: 3

Context: ...n(entries[0]) - len(entries[0].lstrip()))         new_entry = f"{indent}from .{fast_image_processing_module_f...

[View in documentation](add_fast_image_processor.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...mport os import re from datetime import date from pathlib import Path from typing import Annotated  import ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `pattern_default_crop_size`

Occurrences: 2

Context: ...fault_size[0] if match_default_size else None     pattern_default_crop_size = r"crop_size = crop_size if crop_size is not Non...

[View in documentation](add_fast_image_processor.py_docs.md)

### `pattern_default_image_mean`

Occurrences: 2

Context: ..._size[0] if match_default_crop_size else None     pattern_default_image_mean = r"self.image_mean = image_mean if image_mean is...

[View in documentation](add_fast_image_processor.py_docs.md)

### `pattern_default_image_std`

Occurrences: 2

Context: ...mean[0] if match_default_image_mean else None     pattern_default_image_std = r"self.image_std = image_std if image_std is no...

[View in documentation](add_fast_image_processor.py_docs.md)

### `pattern_default_size`

Occurrences: 2

Context: ...rgs_dict = dict(zip(arg_names, default_args))     pattern_default_size = r"size = size if size is not None else\s+(.*)" ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `replacement_function`

Occurrences: 4

Context: ...ile(pattern, re.VERBOSE | re.DOTALL)          def replacement_function(match):             # Extract existing imports   ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `slow_class_content`

Occurrences: 2

Context: ...     )     # Exclude the last unindented line     slow_class_content = match.group(0).rstrip()     # get default args:...

[View in documentation](add_fast_image_processor.py_docs.md)

### `statement`

Occurrences: 1

Context: ...ting_imports.sort()          # Rebuild the import statement         if match.group(1):  # Single-line import ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `statements`

Occurrences: 2

Context: ......utils import (         # Regex to match import statements from transformers.utils         pattern = r"""   ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `test_file`

Occurrences: 5

Context: ...= REPO_PATH / "tests" / "models" / model_name     test_file = tests_path / f"test_image_processing_{model_nam...

[View in documentation](add_fast_image_processor.py_docs.md)

### `test_image_processing_`

Occurrences: 1

Context: ...dels" / model_name     test_file = tests_path / f"test_image_processing_{model_name}.py"     if not os.path.exists(test_fi...

[View in documentation](add_fast_image_processor.py_docs.md)

### `tests_path`

Occurrences: 2

Context: ...cessor to the image processing tests.     """     tests_path = REPO_PATH / "tests" / "models" / model_name    ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `transformers`

Occurrences: 7

Context: ...ary references to the fast image processor in the transformers package, and create the fast image processor file...

[View in documentation](add_fast_image_processor.py_docs.md)

### `transformers.utils`

Occurrences: 3

Context: ...(         # Regex to match import statements from transformers.utils         pattern = r"""             from\s+\.\.\.u...

[View in documentation](add_fast_image_processor.py_docs.md)

### `typer`

Occurrences: 2

Context: ... import Path from typing import Annotated  import typer  from ..utils import logging   logger = logging.g...

[View in documentation](add_fast_image_processor.py_docs.md)

### `typing`

Occurrences: 1

Context: ...atetime import date from pathlib import Path from typing import Annotated  import typer  from ..utils impo...

[View in documentation](add_fast_image_processor.py_docs.md)

### `updated_block`

Occurrences: 2

Context: ....append(new_entry)         entries.sort()         updated_block = "\n".join(entry for entry in entries)          ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `updated_content`

Occurrences: 24

Context: ...Replace the original block in the content         updated_content = content[: match.start("if_block")] + updated_bl...

[View in documentation](add_fast_image_processor.py_docs.md)

### `updated_imports`

Occurrences: 5

Context: ...ert to multi-line import in all cases             updated_imports = "(\n    " + ",\n    ".join(imports) + ",\n)"   ...

[View in documentation](add_fast_image_processor.py_docs.md)

### `vision_import_statement_block`

Occurrences: 4

Context: ...ded_import_structure_block             )          vision_import_statement_block = (             f"        from .{fast_image_proce...

[View in documentation](add_fast_image_processor.py_docs.md)

### `vision_import_structure_block`

Occurrences: 4

Context: ...regex.sub(replacement_function, content)          vision_import_structure_block = f'    _import_structure["{fast_image_processing...

[View in documentation](add_fast_image_processor.py_docs.md)

### `write_default_fast_image_processor_file`

Occurrences: 3

Context: ...mage processor")      return content_header   def write_default_fast_image_processor_file(     fast_image_processing_module_file: str, fast...

[View in documentation](add_fast_image_processor.py_docs.md)

