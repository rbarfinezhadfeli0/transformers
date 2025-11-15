# Keywords: add_pipeline_model_mapping_to_test.py

**File**: `utils/add_pipeline_model_mapping_to_test.py`
**Keywords extracted**: 69

---

## Keyword Index

### `ArgumentParser`

Occurrences: 1

Context: ... if __name__ == "__main__":     parser = argparse.ArgumentParser()     parser.add_argument(         "--test_file",...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `GitHub`

Occurrences: 1

Context: ... - and/or update test files and (possibly) open a GitHub pull request automatically   - being run by a `tr...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `ModelTesterMixin`

Occurrences: 1

Context: ...ttest.TestCase):         return False     return "ModelTesterMixin" in [x.__name__ for x in test_class.__bases__]   ...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `PipelineTesterMixin`

Occurrences: 4

Context: ...     # Make sure the test class is a subclass of `PipelineTesterMixin`.     parent_classes = [x.__name__ for x in test_...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `TestCase`

Occurrences: 7

Context: ...esterMixin` and should be a subclass of `unittest.TestCase`."""     if not issubclass(test_class, unittest.T...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...})     if len(config_classes) != 1:         raise ValueError("There should be exactly one configuration class ...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `add_argument`

Occurrences: 3

Context: ...    parser = argparse.ArgumentParser()     parser.add_argument(         "--test_file", type=str, help="A path to...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `add_pipeline_model_mapping`

Occurrences: 2

Context: ...ping`             break      return end_idx   def add_pipeline_model_mapping(test_class, overwrite=False):     """Add `pipelin...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `add_pipeline_model_mapping_to_test_file`

Occurrences: 2

Context: ...     fp.write(code)      return line_to_add   def add_pipeline_model_mapping_to_test_file(test_file, overwrite=False):     """Add `pipeline...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `all_generative_model_classes`

Occurrences: 3

Context: ...at starts the definition of `all_model_classes`, `all_generative_model_classes` or     # `pipeline_model_mapping`. This assumes ...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `all_model_classes`

Occurrences: 5

Context: ..._class.config_class for model_class in test_class.all_model_classes})     if len(config_classes) != 1:         raise ...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `argparse`

Occurrences: 2

Context: ...(manually) by community contributors. """  import argparse import glob import inspect import os import re im...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `backend_condition`

Occurrences: 3

Context: ... in class_lines[start_idx : end_idx + 1]:         backend_condition = r.search(line)         if backend_condition is ...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `break`

Occurrences: 6

Context: ...       target_test_class = test_class             break     # Take the test class with the shortest name ...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `class_end_line_no`

Occurrences: 2

Context: ... class_start_line_no += idx             break     class_end_line_no = class_start_line_no + len(class_lines) - 1     ...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `class_lines`

Occurrences: 21

Context: ...    # The code defined the class `test_class`     class_lines, class_start_line_no = inspect.getsourcelines(tes...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `class_start_line_no`

Occurrences: 4

Context: ...e defined the class `test_class`     class_lines, class_start_line_no = inspect.getsourcelines(test_class)     # `inspe...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `config_class`

Occurrences: 1

Context: ...turn None      config_classes = list({model_class.config_class for model_class in test_class.all_model_classes})...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `config_classes`

Occurrences: 3

Context: ...     if mapping is None:         return None      config_classes = list({model_class.config_class for model_class ...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `declaration`

Occurrences: 3

Context: ...lass_lines):             # Find the ending of the declaration of `test_class`             if line.strip().endsw...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `def_line`

Occurrences: 3

Context: ...line_model_mapping` is found in `test_class`.     def_line = None     for idx, line in enumerate(class_lines...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `default_value`

Occurrences: 2

Context: ...ke style` will format it beautifully.     """     default_value = "{}"     mapping = get_pipeline_model_mapping(t...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `definition`

Occurrences: 4

Context: ...indent <= indent_level:             # Outside the definition block of `pipeline_model_mapping`             bre...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `end_idx`

Occurrences: 7

Context: ...block_ending(lines, start_idx, indent_level):     end_idx = start_idx     for idx, line in enumerate(lines[...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `existing`

Occurrences: 2

Context: ...t_level)      # Extract `is_xxx_available()` from existing blocks: some models require specific libraries li...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `find_block_ending`

Occurrences: 2

Context: ... x.__name__))      return target_test_class   def find_block_ending(lines, start_idx, indent_level):     end_idx = st...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `find_test_class`

Occurrences: 2

Context: ... [x.__name__ for x in test_class.__bases__]   def find_test_class(test_file):     """Find a test class in `test_fil...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `from`

Occurrences: 5

Context: ...port inspect import os import re import unittest  from get_test_info import get_test_classes  from tests...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `get_mapping_for_task`

Occurrences: 2

Context: ...apping is added to `test_modeling_esm.py` }   def get_mapping_for_task(task):     """Get mappings defined in `XXXPipelin...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `get_model_for_pipeline_test`

Occurrences: 2

Context: ..._MAPPING[task] = mapping     return mapping   def get_model_for_pipeline_test(test_class, task):     """Get the model architect...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `get_pipeline_model_mapping`

Occurrences: 2

Context: ...mbda x: x.__name__)      return model_class   def get_pipeline_model_mapping(test_class):     """Get `pipeline_model_mapping` ...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `get_pipeline_model_mapping_string`

Occurrences: 2

Context: ...y=lambda x: x[0])      return dict(mapping)   def get_pipeline_model_mapping_string(test_class):     """Get `pipeline_model_mapping` ...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `get_test_classes`

Occurrences: 2

Context: ...ort re import unittest  from get_test_info import get_test_classes  from tests.test_pipeline_mixin import pipeline_t...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `get_test_info`

Occurrences: 1

Context: ...inspect import os import re import unittest  from get_test_info import get_test_classes  from tests.test_pipeline...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `glob`

Occurrences: 3

Context: ...mmunity contributors. """  import argparse import glob import inspect import os import re import unittes...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `indent_level`

Occurrences: 10

Context: ...t_class   def find_block_ending(lines, start_idx, indent_level):     end_idx = start_idx     for idx, line in en...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `inspect`

Occurrences: 6

Context: ...ributors. """  import argparse import glob import inspect import os import re import unittest  from get_tes...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `is_timm_available`

Occurrences: 1

Context: ...ire specific libraries like `timm` and use     # `is_timm_available()` instead of `is_torch_available()`.     # Keep ...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ..."     text = f"pipeline_model_mapping = {text} if is_torch_available() else {default_value}"      return text   def is...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `is_valid_test_class`

Occurrences: 2

Context: ...le() else {default_value}"      return text   def is_valid_test_class(test_class):     """Restrict to `XXXModelTesterMi...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `is_xxx_available`

Occurrences: 1

Context: ...s_lines, start_idx, indent_level)      # Extract `is_xxx_available()` from existing blocks: some models require spec...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `line_to_add`

Occurrences: 10

Context: ... if not overwrite:             return "", -1      line_to_add = get_pipeline_model_mapping_string(test_class)  ...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `moddule_file`

Occurrences: 2

Context: ...d_line_no:]     code = "".join(module_lines)      moddule_file = inspect.getsourcefile(test_class)     with open...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `model_class`

Occurrences: 7

Context: ...:         return None      config_classes = list({model_class.config_class for model_class in test_class.all_mo...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `model_classes`

Occurrences: 4

Context: ...:         return ""      texts = []     for task, model_classes in mapping.items():         if isinstance(model_c...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `model_mapping`

Occurrences: 1

Context: ...est"]     mapping = getattr(pipeline_test_class, "model_mapping", None)      if mapping is not None:         mapp...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `module_lines`

Occurrences: 5

Context: ...o module (in order to write to the test file)     module_lines = inspect.getsourcelines(inspect.getmodule(test_c...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `parent_classes`

Occurrences: 6

Context: ...class is a subclass of `PipelineTesterMixin`.     parent_classes = [x.__name__ for x in test_class.__bases__]     ...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `parse_args`

Occurrences: 1

Context: ...ipeline_model_mapping`.",     )     args = parser.parse_args()      if not args.all and not args.test_file:   ...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `pipeline_model_mapping`

Occurrences: 20

Context: .... """A script to add and/or update the attribute `pipeline_model_mapping` in model test files.  This script will be (mostl...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `pipeline_test_class`

Occurrences: 2

Context: ...:         return PIPELINE_TEST_MAPPING[task]      pipeline_test_class = pipeline_test_mapping[task]["test"]     mapping...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `pipeline_test_mapping`

Occurrences: 4

Context: ...st_classes  from tests.test_pipeline_mixin import pipeline_test_mapping   PIPELINE_TEST_MAPPING = {} for task in pipeline...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `start_idx`

Occurrences: 14

Context: ... target_test_class   def find_block_ending(lines, start_idx, indent_level):     end_idx = start_idx     for i...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `store_true`

Occurrences: 2

Context: ...er.add_argument(         "--all",         action="store_true",         help="If to check and modify all test f...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `target_idx`

Occurrences: 5

Context: ...asses` or `all_generative_model_classes`.         target_idx = end_idx     else:         # `pipeline_model_map...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `target_test_class`

Occurrences: 5

Context: ...lasses(test_file) if is_valid_test_class(x)]      target_test_class = None     for test_class in test_classes:       ...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `test_class`

Occurrences: 34

Context: ... return mapping   def get_model_for_pipeline_test(test_class, task):     """Get the model architecture(s) rela...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `test_classes`

Occurrences: 4

Context: ...hich we will add `pipeline_model_mapping`."""     test_classes = [x for x in get_test_classes(test_file) if is_v...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `test_file`

Occurrences: 19

Context: ... x in test_class.__bases__]   def find_test_class(test_file):     """Find a test class in `test_file` to whic...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `test_files`

Occurrences: 4

Context: ...test_file` and `--all` could be specified.")      test_files = []     if args.test_file:         test_files = ...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `test_modeling_`

Occurrences: 1

Context: ... pattern = os.path.join("tests", "models", "**", "test_modeling_*.py")         for test_file in glob.glob(pattern)...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `test_modeling_esm`

Occurrences: 1

Context: ...ld.py",  # The pipeline test mapping is added to `test_modeling_esm.py` }   def get_mapping_for_task(task):     """Ge...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `test_modeling_esmfold`

Occurrences: 1

Context: ...ed) TEST_FILE_TO_IGNORE = {     "tests/models/esm/test_modeling_esmfold.py",  # The pipeline test mapping is added to `te...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `test_pipeline_mixin`

Occurrences: 1

Context: ...get_test_info import get_test_classes  from tests.test_pipeline_mixin import pipeline_test_mapping   PIPELINE_TEST_MAPP...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `tests.test_pipeline_mixin`

Occurrences: 1

Context: ... from get_test_info import get_test_classes  from tests.test_pipeline_mixin import pipeline_test_mapping   PIPELINE_TEST_MAPP...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...rt glob import inspect import os import re import unittest  from get_test_info import get_test_classes  from...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `value`

Occurrences: 3

Context: ...      # A list/tuple of model classes             value = "(" + ", ".join([x.__name__ for x in model_clas...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

### `with`

Occurrences: 6

Context: ... # you may not use this file except in compliance with the License. # You may obtain a copy of the Licen...

[View in documentation](add_pipeline_model_mapping_to_test.py_docs.md)

