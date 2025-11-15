# Keywords: process_test_artifacts.py

**File**: `utils/process_test_artifacts.py`
**Keywords extracted**: 19

---

## Keyword Index

### `FileNotFoundError`

Occurrences: 1

Context: ...      return len(f.read().split("\n"))     except FileNotFoundError:         return 0   def compute_parallel_nodes(li...

[View in documentation](process_test_artifacts.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](process_test_artifacts.py_docs.md)

### `compute_parallel_nodes`

Occurrences: 2

Context: ... except FileNotFoundError:         return 0   def compute_parallel_nodes(line_count, max_tests_per_node=10):     """Comput...

[View in documentation](process_test_artifacts.py_docs.md)

### `count_lines`

Occurrences: 2

Context: ...eate a mapping! AVERAGE_TESTS_PER_NODES = 5   def count_lines(filepath):     """Count the number of lines in a ...

[View in documentation](process_test_artifacts.py_docs.md)

### `file_path`

Occurrences: 2

Context: ...ey.split("_test")[0] + "_parallelism"             file_path = os.path.join("test_preparation", f"{key}.txt") ...

[View in documentation](process_test_artifacts.py_docs.md)

### `generated_config`

Occurrences: 4

Context: ...ob, we compute this parameter and pass it to the `generated_config.yaml`. """  import json import math import os   M...

[View in documentation](process_test_artifacts.py_docs.md)

### `input_file`

Occurrences: 4

Context: ...ARALLEL_NODES, num_nodes)   def process_artifacts(input_file, output_file):     # Read the JSON data from the ...

[View in documentation](process_test_artifacts.py_docs.md)

### `json`

Occurrences: 5

Context: ...ss it to the `generated_config.yaml`. """  import json import math import os   MAX_PARALLEL_NODES = 8  #...

[View in documentation](process_test_artifacts.py_docs.md)

### `line_count`

Occurrences: 5

Context: ...or:         return 0   def compute_parallel_nodes(line_count, max_tests_per_node=10):     """Compute the numbe...

[View in documentation](process_test_artifacts.py_docs.md)

### `math`

Occurrences: 2

Context: ... `generated_config.yaml`. """  import json import math import os   MAX_PARALLEL_NODES = 8  # TODO create...

[View in documentation](process_test_artifacts.py_docs.md)

### `max_tests_per_node`

Occurrences: 1

Context: ...return 0   def compute_parallel_nodes(line_count, max_tests_per_node=10):     """Compute the number of parallel nodes ...

[View in documentation](process_test_artifacts.py_docs.md)

### `num_nodes`

Occurrences: 2

Context: ...ute the number of parallel nodes required."""     num_nodes = math.ceil(line_count / AVERAGE_TESTS_PER_NODES)...

[View in documentation](process_test_artifacts.py_docs.md)

### `output_file`

Occurrences: 4

Context: ...S, num_nodes)   def process_artifacts(input_file, output_file):     # Read the JSON data from the input file   ...

[View in documentation](process_test_artifacts.py_docs.md)

### `parallel_key`

Occurrences: 2

Context: ...  transformed_data[key] = item["url"]             parallel_key = key.split("_test")[0] + "_parallelism"         ...

[View in documentation](process_test_artifacts.py_docs.md)

### `process_artifacts`

Occurrences: 2

Context: ...  return min(MAX_PARALLEL_NODES, num_nodes)   def process_artifacts(input_file, output_file):     # Read the JSON dat...

[View in documentation](process_test_artifacts.py_docs.md)

### `test_list`

Occurrences: 1

Context: ...   for item in data.get("items", []):         if "test_list" in item["path"]:             key = os.path.split...

[View in documentation](process_test_artifacts.py_docs.md)

### `test_preparation`

Occurrences: 3

Context: ...arallelism"             file_path = os.path.join("test_preparation", f"{key}.txt")             line_count = count_li...

[View in documentation](process_test_artifacts.py_docs.md)

### `transformed_artifacts`

Occurrences: 1

Context: ...tifacts.json"     output_file = "test_preparation/transformed_artifacts.json"     process_artifacts(input_file, output_fi...

[View in documentation](process_test_artifacts.py_docs.md)

### `transformed_data`

Occurrences: 6

Context: ...rocess items and build the new JSON structure     transformed_data = {}     for item in data.get("items", []):      ...

[View in documentation](process_test_artifacts.py_docs.md)

