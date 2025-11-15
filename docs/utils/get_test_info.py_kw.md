# Keywords: get_test_info.py

**File**: `utils/get_test_info.py`
**Keywords extracted**: 46

---

## Keyword Index

### `AttributeError`

Occurrences: 1

Context: ...ortlib.import_module(test_module_path)     except AttributeError as exc:         # e.g. if you have a `tests` fold...

[View in documentation](get_test_info.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](get_test_info.py_docs.md)

### `ModelTester`

Occurrences: 2

Context: ...asses in a model test file whose names ends with `ModelTester`."""     tester_classes = []     test_module = ge...

[View in documentation](get_test_info.py_docs.md)

### `ModelTesterMixin`

Occurrences: 3

Context: ...non-slow) tests to run and are subclasses of     `ModelTesterMixin`, as well as a subclass of `unittest.TestCase`. E...

[View in documentation](get_test_info.py_docs.md)

### `RagTestMixin`

Occurrences: 1

Context: ...class of `unittest.TestCase`. Exceptions include `RagTestMixin` (and its subclasses).     """     test_classes =...

[View in documentation](get_test_info.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...lTesterMixin`, as well as a subclass of `unittest.TestCase`. Exceptions include `RagTestMixin` (and its subc...

[View in documentation](get_test_info.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...onents[0:2] != ["tests", "models"]:         raise ValueError(             "`test_file` should start with `test...

[View in documentation](get_test_info.py_docs.md)

### `all_model_classes`

Occurrences: 7

Context: ...est] classes in a model test file with attribute `all_model_classes` that are non-empty.      These are usually the (...

[View in documentation](get_test_info.py_docs.md)

### `attr_value`

Occurrences: 3

Context: ...t_file)     for attr in dir(test_module):         attr_value = getattr(test_module, attr)         # ModelTeste...

[View in documentation](get_test_info.py_docs.md)

### `get_model_classes`

Occurrences: 3

Context: ...ted(test_classes, key=lambda x: x.__name__)   def get_model_classes(test_file):     """Get all model classes that app...

[View in documentation](get_test_info.py_docs.md)

### `get_model_tester_from_test_class`

Occurrences: 3

Context: ...ed(model_classes, key=lambda x: x.__name__)   def get_model_tester_from_test_class(test_class):     """Get the model tester class of...

[View in documentation](get_test_info.py_docs.md)

### `get_model_to_test_mapping`

Occurrences: 1

Context: ...est_classes}     return test_tester_mapping   def get_model_to_test_mapping(test_file):     """Get a mapping from model class...

[View in documentation](get_test_info.py_docs.md)

### `get_model_to_tester_mapping`

Occurrences: 1

Context: ...classes     }     return model_test_mapping   def get_model_to_tester_mapping(test_file):     """Get a mapping from model class...

[View in documentation](get_test_info.py_docs.md)

### `get_module_path`

Occurrences: 2

Context: ...om `tests/models/*/test_modeling_*.py`. """   def get_module_path(test_file):     """Return the module path of a mo...

[View in documentation](get_test_info.py_docs.md)

### `get_test_classes`

Occurrences: 5

Context: ...d(tester_classes, key=lambda x: x.__name__)   def get_test_classes(test_file):     """Get all [test] classes in a mo...

[View in documentation](get_test_info.py_docs.md)

### `get_test_classes_for_model`

Occurrences: 3

Context: ...l_tester.__class__      return model_tester   def get_test_classes_for_model(test_file, model_class):     """Get all [test] cl...

[View in documentation](get_test_info.py_docs.md)

### `get_test_module`

Occurrences: 3

Context: ...in(components)      return test_module_path   def get_test_module(test_file):     """Get the module of a model test...

[View in documentation](get_test_info.py_docs.md)

### `get_test_to_tester_mapping`

Occurrences: 1

Context: ...d(tester_classes, key=lambda x: x.__name__)   def get_test_to_tester_mapping(test_file):     """Get a mapping from [test] clas...

[View in documentation](get_test_info.py_docs.md)

### `get_tester_classes`

Occurrences: 1

Context: ...         ) from exc      return test_module   def get_tester_classes(test_file):     """Get all classes in a model tes...

[View in documentation](get_test_info.py_docs.md)

### `get_tester_classes_for_model`

Occurrences: 2

Context: ...get_test_classes, key=lambda x: x.__name__)   def get_tester_classes_for_model(test_file, model_class):     """Get all model tes...

[View in documentation](get_test_info.py_docs.md)

### `import_module`

Occurrences: 1

Context: ...st_file)     try:         test_module = importlib.import_module(test_module_path)     except AttributeError as ex...

[View in documentation](get_test_info.py_docs.md)

### `importlib`

Occurrences: 2

Context: ...ions and # limitations under the License.  import importlib import os import sys   # This is required to make...

[View in documentation](get_test_info.py_docs.md)

### `model`

Occurrences: 16

Context: ...The argument `test_file` in this file refers to a model test file. This should be a string of the from `t...

[View in documentation](get_test_info.py_docs.md)

### `model_class`

Occurrences: 12

Context: ...ester   def get_test_classes_for_model(test_file, model_class):     """Get all [test] classes in `test_file` th...

[View in documentation](get_test_info.py_docs.md)

### `model_classes`

Occurrences: 9

Context: ...ich also excludes other special classes).         model_classes = getattr(attr_value, "all_model_classes", [])   ...

[View in documentation](get_test_info.py_docs.md)

### `model_test_mapping`

Occurrences: 2

Context: ... model_classes = get_model_classes(test_file)     model_test_mapping = {         model_class: get_test_classes_for_mod...

[View in documentation](get_test_info.py_docs.md)

### `model_tester`

Occurrences: 6

Context: ...hasattr(test, "setUp"):         test.setUp()      model_tester = None     if hasattr(test, "model_tester"):     ...

[View in documentation](get_test_info.py_docs.md)

### `model_to_tester_mapping`

Occurrences: 2

Context: ... model_classes = get_model_classes(test_file)     model_to_tester_mapping = {         model_class: get_tester_classes_for_m...

[View in documentation](get_test_info.py_docs.md)

### `modeling_bert`

Occurrences: 1

Context: ...esentation like `<class 'transformers.models.bert.modeling_bert.BertForMaskedLM'>` when     displaying the result...

[View in documentation](get_test_info.py_docs.md)

### `module`

Occurrences: 5

Context: ...rt os import sys   # This is required to make the module import works (when the python process is running ...

[View in documentation](get_test_info.py_docs.md)

### `name`

Occurrences: 3

Context: ...             f"`test_file` should point to a file name of the form `test_modeling_*.py`. Got {test_fn} i...

[View in documentation](get_test_info.py_docs.md)

### `names`

Occurrences: 6

Context: ...    """Get all classes in a model test file whose names ends with `ModelTester`."""     tester_classes = ...

[View in documentation](get_test_info.py_docs.md)

### `representation`

Occurrences: 1

Context: ...cinct and easy to read.      Avoid the full class representation like `<class 'transformers.models.bert.modeling_b...

[View in documentation](get_test_info.py_docs.md)

### `target_test_classes`

Occurrences: 3

Context: ...  test_classes = get_test_classes(test_file)      target_test_classes = []     for test_class in test_classes:         ...

[View in documentation](get_test_info.py_docs.md)

### `test_class`

Occurrences: 12

Context: ...sses(test_file)     model_classes = set()     for test_class in test_classes:         model_classes.update(tes...

[View in documentation](get_test_info.py_docs.md)

### `test_classes`

Occurrences: 11

Context: ... `RagTestMixin` (and its subclasses).     """     test_classes = []     test_module = get_test_module(test_file)...

[View in documentation](get_test_info.py_docs.md)

### `test_file`

Occurrences: 32

Context: ...e repo) sys.path.append(".")   r""" The argument `test_file` in this file refers to a model test file. This s...

[View in documentation](get_test_info.py_docs.md)

### `test_fn`

Occurrences: 6

Context: ...            f"{test_file} instead."         )     test_fn = components[-1]     if not test_fn.endswith("py"...

[View in documentation](get_test_info.py_docs.md)

### `test_modeling_`

Occurrences: 3

Context: ...is should be a string of the from `tests/models/*/test_modeling_*.py`. """   def get_module_path(test_file):     "...

[View in documentation](get_test_info.py_docs.md)

### `test_module`

Occurrences: 8

Context: ...ath = get_module_path(test_file)     try:         test_module = importlib.import_module(test_module_path)     e...

[View in documentation](get_test_info.py_docs.md)

### `test_module_path`

Occurrences: 5

Context: ...omponents[:-1] + [test_fn.replace(".py", "")]     test_module_path = ".".join(components)      return test_module_pa...

[View in documentation](get_test_info.py_docs.md)

### `test_tester_mapping`

Occurrences: 2

Context: ...   test_classes = get_test_classes(test_file)     test_tester_mapping = {test_class: get_model_tester_from_test_class(t...

[View in documentation](get_test_info.py_docs.md)

### `tester_class`

Occurrences: 3

Context: ... = []     for test_class in test_classes:         tester_class = get_model_tester_from_test_class(test_class)   ...

[View in documentation](get_test_info.py_docs.md)

### `tester_classes`

Occurrences: 6

Context: ... file whose names ends with `ModelTester`."""     tester_classes = []     test_module = get_test_module(test_file)...

[View in documentation](get_test_info.py_docs.md)

### `to_json`

Occurrences: 4

Context: ...es     }     return model_to_tester_mapping   def to_json(o):     """Make the information succinct and easy...

[View in documentation](get_test_info.py_docs.md)

### `works`

Occurrences: 1

Context: ...ys   # This is required to make the module import works (when the python process is running from the root...

[View in documentation](get_test_info.py_docs.md)

