# Keywords: check_model_tester.py

**File**: `utils/check_model_tester.py`
**Keywords extracted**: 19

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](check_model_tester.py_docs.md)

### `d_model`

Occurrences: 1

Context: ...                       elif k in ["hidden_size", "d_model"]:                             target = 40       ...

[View in documentation](check_model_tester.py_docs.md)

### `get_config`

Occurrences: 2

Context: ...         continue             if hasattr(tester, "get_config"):                 config = tester.get_config()  ...

[View in documentation](check_model_tester.py_docs.md)

### `get_test_info`

Occurrences: 1

Context: ... under the License.   import glob import os  from get_test_info import get_tester_classes   if __name__ == "__mai...

[View in documentation](check_model_tester.py_docs.md)

### `get_tester_classes`

Occurrences: 2

Context: ... import glob import os  from get_test_info import get_tester_classes   if __name__ == "__main__":     failures = []   ...

[View in documentation](check_model_tester.py_docs.md)

### `glob`

Occurrences: 3

Context: ...ons and # limitations under the License.   import glob import os  from get_test_info import get_tester_c...

[View in documentation](check_model_tester.py_docs.md)

### `hidden_size`

Occurrences: 1

Context: ... target = 128                         elif k in ["hidden_size", "d_model"]:                             target ...

[View in documentation](check_model_tester.py_docs.md)

### `max_position_embeddings`

Occurrences: 1

Context: ...  target = 100                         elif k == "max_position_embeddings":                             target = 128       ...

[View in documentation](check_model_tester.py_docs.md)

### `num_decoder_layers`

Occurrences: 1

Context: ...ers", "num_hidden_layers", "num_encoder_layers", "num_decoder_layers"]:                             target = 5        ...

[View in documentation](check_model_tester.py_docs.md)

### `num_encoder_layers`

Occurrences: 1

Context: ...   elif k == ["num_layers", "num_hidden_layers", "num_encoder_layers", "num_decoder_layers"]:                         ...

[View in documentation](check_model_tester.py_docs.md)

### `num_hidden_layers`

Occurrences: 1

Context: ...                        elif k == ["num_layers", "num_hidden_layers", "num_encoder_layers", "num_decoder_layers"]:   ...

[View in documentation](check_model_tester.py_docs.md)

### `num_layers`

Occurrences: 1

Context: ...  target = 40                         elif k == ["num_layers", "num_hidden_layers", "num_encoder_layers", "num...

[View in documentation](check_model_tester.py_docs.md)

### `test_file`

Occurrences: 2

Context: ...py")     test_files = glob.glob(pattern)      for test_file in test_files:         tester_classes = get_teste...

[View in documentation](check_model_tester.py_docs.md)

### `test_files`

Occurrences: 2

Context: ...tests", "models", "**", "test_modeling_*.py")     test_files = glob.glob(pattern)      for test_file in test_f...

[View in documentation](check_model_tester.py_docs.md)

### `test_modeling_`

Occurrences: 1

Context: ... pattern = os.path.join("tests", "models", "**", "test_modeling_*.py")     test_files = glob.glob(pattern)      fo...

[View in documentation](check_model_tester.py_docs.md)

### `tester_class`

Occurrences: 3

Context: ...asses = get_tester_classes(test_file)         for tester_class in tester_classes:             # A few tester cla...

[View in documentation](check_model_tester.py_docs.md)

### `tester_classes`

Occurrences: 2

Context: ...attern)      for test_file in test_files:         tester_classes = get_tester_classes(test_file)         for teste...

[View in documentation](check_model_tester.py_docs.md)

### `to_dict`

Occurrences: 1

Context: ...r.get_config()                 for k, v in config.to_dict().items():                     if isinstance(v, i...

[View in documentation](check_model_tester.py_docs.md)

### `vocab_size`

Occurrences: 1

Context: ...   target = None                         if k == "vocab_size":                             target = 100       ...

[View in documentation](check_model_tester.py_docs.md)

