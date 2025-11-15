# Keywords: test_model_debugging_utils.py

**File**: `tests/utils/test_model_debugging_utils.py`
**Keywords extracted**: 39

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `ModuleList`

Occurrences: 1

Context: ...oj = nn.Linear(4, 4)             self.layers = nn.ModuleList([ToyLayer(layer_index) for layer_index in range(6...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `Path`

Occurrences: 3

Context: ...port tempfile import unittest from pathlib import Path  from transformers import is_torch_available from...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `TemporaryDirectory`

Occurrences: 3

Context: ...debugger_outputs(self):             with tempfile.TemporaryDirectory() as tmpdir:                 with model_addition_...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...es)      class TestModelAdditionDebugger(unittest.TestCase):         def setUp(self):             self.model...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `TestModelAdditionDebugger`

Occurrences: 1

Context: ...   return self.linear_2(hidden_states)      class TestModelAdditionDebugger(unittest.TestCase):         def setUp(self):     ...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `TestModelWithLayers`

Occurrences: 1

Context: ...            return self.output_proj(x)      class TestModelWithLayers(unittest.TestCase):         def setUp(self):     ...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `ToyLayer`

Occurrences: 2

Context: ...     self.assertTrue(data["children"])      class ToyLayer(nn.Module):         def __init__(self, layer_inde...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `ToyModel`

Occurrences: 2

Context: ... import torch     from torch import nn      class ToyModel(nn.Module):         def __init__(self):          ...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `ToyModelWithLayers`

Occurrences: 5

Context: ...rn self.layer_operation(hidden_states)      class ToyModelWithLayers(nn.Module):         def __init__(self):          ...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `__init__`

Occurrences: 6

Context: ...rt nn      class ToyModel(nn.Module):         def __init__(self):             super().__init__()            ...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `debug_path`

Occurrences: 3

Context: ... with model_addition_debugger_context(self.model, debug_path=str(tmpdir)):                     _ = self.model....

[View in documentation](test_model_debugging_utils.py_docs.md)

### `dense_input`

Occurrences: 3

Context: ...th_layers = ToyModelWithLayers()             self.dense_input = {"x": torch.randn(1, 4)}          def tearDown(...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `do_prune_layers`

Occurrences: 2

Context: ...ontext(self.model_with_layers, debug_path=tmpdir, do_prune_layers=False):                     _ = self.model_with_l...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `forward`

Occurrences: 4

Context: ... 2)             self.act = nn.ReLU()          def forward(self, input_ids: str):             hidden_states ...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `hidden_states`

Occurrences: 6

Context: ...   def forward(self, input_ids: str):             hidden_states = self.embed(input_ids).mean(dim=1)             h...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `input_ids`

Occurrences: 4

Context: ...  self.act = nn.ReLU()          def forward(self, input_ids: str):             hidden_states = self.embed(inp...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `input_proj`

Occurrences: 2

Context: ...:             super().__init__()             self.input_proj = nn.Linear(4, 4)             self.layers = nn.Mo...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...rom pathlib import Path  from transformers import is_torch_available from transformers.model_debugging_utils import mo...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `json`

Occurrences: 8

Context: ... limitations under the License.  import gc import json import os import tempfile import unittest from pa...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `layer_index`

Occurrences: 8

Context: ...s ToyLayer(nn.Module):         def __init__(self, layer_index):             super().__init__()             self...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `layer_operation`

Occurrences: 2

Context: ...  self.layer_index = layer_index             self.layer_operation = nn.Linear(4, 4)          def forward(self, hidd...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `model_addition_debugger_context`

Occurrences: 4

Context: ...le from transformers.model_debugging_utils import model_addition_debugger_context   if is_torch_available():     import torch     f...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `model_debugging_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.model_debugging_utils import model_addition_debugger_context   if is_to...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `model_with_layers`

Occurrences: 5

Context: ...": torch.randint(0, 10, (1, 3))}             self.model_with_layers = ToyModelWithLayers()             self.dense_inp...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `module_path`

Occurrences: 6

Context: ...ry.read_text())                 self.assertTrue({"module_path", "inputs", "children"} <= data.keys())          ...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `output_proj`

Occurrences: 2

Context: ...x) for layer_index in range(6)])             self.output_proj = nn.Linear(4, 2)          def forward(self, x): ...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...on import os import tempfile import unittest from pathlib import Path  from transformers import is_torch_av...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `read_text`

Occurrences: 1

Context: ...(full))                 data = json.loads(summary.read_text())                 self.assertTrue({"module_path"...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `setUp`

Occurrences: 2

Context: ...lAdditionDebugger(unittest.TestCase):         def setUp(self):             self.model = ToyModel()       ...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `summary_path`

Occurrences: 4

Context: ..._with_layers(**self.dense_input)                  summary_path = os.path.join(tmpdir, "ToyModelWithLayers_debug_...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `tearDown`

Occurrences: 2

Context: ..._ids": torch.randint(0, 10, (1, 3))}          def tearDown(self):             gc.collect()          def test...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `tempfile`

Occurrences: 4

Context: ... License.  import gc import json import os import tempfile import unittest from pathlib import Path  from tr...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `test_debugger_outputs`

Occurrences: 1

Context: ...Down(self):             gc.collect()          def test_debugger_outputs(self):             with tempfile.TemporaryDirecto...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `test_layer_pruning_behavior`

Occurrences: 1

Context: ...Down(self):             gc.collect()          def test_layer_pruning_behavior(self):             # No pruning: expect all 6 lay...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `torch`

Occurrences: 5

Context: ...ger_context   if is_torch_available():     import torch     from torch import nn      class ToyModel(nn.M...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...le import unittest from pathlib import Path  from transformers import is_torch_available from transformers.model...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `transformers.model_debugging_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.model_debugging_utils import model_addition_debugger_context   if is_to...

[View in documentation](test_model_debugging_utils.py_docs.md)

### `unittest`

Occurrences: 3

Context: ...t gc import json import os import tempfile import unittest from pathlib import Path  from transformers impor...

[View in documentation](test_model_debugging_utils.py_docs.md)

