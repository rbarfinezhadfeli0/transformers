# Keywords: test_activations.py

**File**: `tests/utils/test_activations.py`
**Keywords extracted**: 27

---

## Keyword Index

### `AttributeError`

Occurrences: 1

Context: ...rtEqual(act1.a, 1)         with self.assertRaises(AttributeError):             _ = act2.a ...

[View in documentation](test_activations.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_activations.py_docs.md)

### `KeyError`

Occurrences: 2

Context: ...activation("tanh")         with self.assertRaises(KeyError):             get_activation("bogus")         wit...

[View in documentation](test_activations.py_docs.md)

### `TestActivations`

Occurrences: 1

Context: ...elu_python, get_activation   @require_torch class TestActivations(unittest.TestCase):     def test_gelu_versions(se...

[View in documentation](test_activations.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...n   @require_torch class TestActivations(unittest.TestCase):     def test_gelu_versions(self):         x = t...

[View in documentation](test_activations.py_docs.md)

### `assert_close`

Occurrences: 2

Context: ...in = get_activation("gelu")         torch.testing.assert_close(gelu_python(x), torch_builtin(x))         self.as...

[View in documentation](test_activations.py_docs.md)

### `clipped_mask`

Occurrences: 3

Context: ...builtin(x)         y_gelu_10 = gelu10(x)          clipped_mask = torch.where(y_gelu_10 < 10.0, 1, 0)          se...

[View in documentation](test_activations.py_docs.md)

### `gelu_fast`

Occurrences: 1

Context: ...get_activation("gelu_10")         get_activation("gelu_fast")         get_activation("gelu_new")         get_...

[View in documentation](test_activations.py_docs.md)

### `gelu_new`

Occurrences: 3

Context: ...t torch      from transformers.activations import gelu_new, gelu_python, get_activation   @require_torch cla...

[View in documentation](test_activations.py_docs.md)

### `gelu_python`

Occurrences: 4

Context: ...   from transformers.activations import gelu_new, gelu_python, get_activation   @require_torch class TestActiva...

[View in documentation](test_activations.py_docs.md)

### `gelu_pytorch_tanh`

Occurrences: 1

Context: ...activation("gelu_python")         get_activation("gelu_pytorch_tanh")         get_activation("linear")         get_ac...

[View in documentation](test_activations.py_docs.md)

### `get_activation`

Occurrences: 22

Context: ...formers.activations import gelu_new, gelu_python, get_activation   @require_torch class TestActivations(unittest.T...

[View in documentation](test_activations.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...cense.  import unittest  from transformers import is_torch_available from transformers.testing_utils import require_to...

[View in documentation](test_activations.py_docs.md)

### `quick_gelu`

Occurrences: 1

Context: ...   get_activation("mish")         get_activation("quick_gelu")         get_activation("relu")         get_acti...

[View in documentation](test_activations.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ..._available from transformers.testing_utils import require_torch   if is_torch_available():     import torch      ...

[View in documentation](test_activations.py_docs.md)

### `test_activations_are_distinct_objects`

Occurrences: 1

Context: ...Error):             get_activation(None)      def test_activations_are_distinct_objects(self):         act1 = get_activation("gelu")     ...

[View in documentation](test_activations.py_docs.md)

### `test_gelu_10`

Occurrences: 1

Context: ...h.allclose(gelu_python(x), gelu_new(x)))      def test_gelu_10(self):         x = torch.tensor([-100, -1, -0.1, ...

[View in documentation](test_activations.py_docs.md)

### `test_gelu_versions`

Occurrences: 1

Context: ...class TestActivations(unittest.TestCase):     def test_gelu_versions(self):         x = torch.tensor([-100, -1, -0.1, ...

[View in documentation](test_activations.py_docs.md)

### `test_get_activation`

Occurrences: 1

Context: ... clipped_mask, y_gelu_10 * clipped_mask)      def test_get_activation(self):         get_activation("gelu")         get...

[View in documentation](test_activations.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...rmers import is_torch_available from transformers.testing_utils import require_torch   if is_torch_available():  ...

[View in documentation](test_activations.py_docs.md)

### `torch`

Occurrences: 8

Context: ...quire_torch   if is_torch_available():     import torch      from transformers.activations import gelu_ne...

[View in documentation](test_activations.py_docs.md)

### `torch_builtin`

Occurrences: 4

Context: ...ensor([-100, -1, -0.1, 0, 0.1, 1.0, 100])         torch_builtin = get_activation("gelu")         torch.testing.as...

[View in documentation](test_activations.py_docs.md)

### `transformers`

Occurrences: 3

Context: ...tations under the License.  import unittest  from transformers import is_torch_available from transformers.testi...

[View in documentation](test_activations.py_docs.md)

### `transformers.activations`

Occurrences: 1

Context: ... is_torch_available():     import torch      from transformers.activations import gelu_new, gelu_python, get_activation   @r...

[View in documentation](test_activations.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ... from transformers import is_torch_available from transformers.testing_utils import require_torch   if is_torch_available():  ...

[View in documentation](test_activations.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...ions and # limitations under the License.  import unittest  from transformers import is_torch_available from...

[View in documentation](test_activations.py_docs.md)

### `y_gelu`

Occurrences: 2

Context: ...      gelu10 = get_activation("gelu_10")          y_gelu = torch_builtin(x)         y_gelu_10 = gelu10(x) ...

[View in documentation](test_activations.py_docs.md)

