# Keywords: test_file_utils.py

**File**: `tests/utils/test_file_utils.py`
**Keywords extracted**: 36

---

## Keyword Index

### `BertForPreTraining`

Occurrences: 2

Context: ...s_torch_available():     from transformers import BertForPreTraining, BertForQuestionAnswering, BertForSequenceClassif...

[View in documentation](test_file_utils.py_docs.md)

### `BertForQuestionAnswering`

Occurrences: 2

Context: ...     from transformers import BertForPreTraining, BertForQuestionAnswering, BertForSequenceClassification   MODEL_ID = DUMMY...

[View in documentation](test_file_utils.py_docs.md)

### `BertForSequenceClassification`

Occurrences: 3

Context: ...ort BertForPreTraining, BertForQuestionAnswering, BertForSequenceClassification   MODEL_ID = DUMMY_UNKNOWN_IDENTIFIER # An actual...

[View in documentation](test_file_utils.py_docs.md)

### `ContextManagers`

Occurrences: 5

Context: ...IER, require_torch from transformers.utils import ContextManagers, find_labels, is_torch_available   if is_torch_av...

[View in documentation](test_file_utils.py_docs.md)

### `DUMMY_UNKNOWN_IDENTIFIER`

Occurrences: 2

Context: ... noqa F406 from transformers.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, require_torch from transformers.utils import Con...

[View in documentation](test_file_utils.py_docs.md)

### `DummyModel`

Occurrences: 2

Context: ... the framework through inheritance)         class DummyModel(BertForSequenceClassification):             pass ...

[View in documentation](test_file_utils.py_docs.md)

### `GenericUtilTests`

Occurrences: 1

Context: ...til.find_spec("transformers") is not None   class GenericUtilTests(unittest.TestCase):     @unittest.mock.patch("sys...

[View in documentation](test_file_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_file_utils.py_docs.md)

### `TestCase`

Occurrences: 2

Context: ...u revoir!")   class TestImportMechanisms(unittest.TestCase):     def test_module_spec_available(self):      ...

[View in documentation](test_file_utils.py_docs.md)

### `TestImportMechanisms`

Occurrences: 1

Context: ...jour!")     yield     print("Au revoir!")   class TestImportMechanisms(unittest.TestCase):     def test_module_spec_avai...

[View in documentation](test_file_utils.py_docs.md)

### `context_en`

Occurrences: 3

Context: ... `ContextManagers` @contextlib.contextmanager def context_en():     print("Welcome!")     yield     print("Bye...

[View in documentation](test_file_utils.py_docs.md)

### `context_fr`

Occurrences: 2

Context: ...   print("Bye!")   @contextlib.contextmanager def context_fr():     print("Bonjour!")     yield     print("Au ...

[View in documentation](test_file_utils.py_docs.md)

### `contextlib`

Occurrences: 3

Context: ...ions and # limitations under the License.  import contextlib import importlib import io import unittest  impor...

[View in documentation](test_file_utils.py_docs.md)

### `end_positions`

Occurrences: 1

Context: ...s(BertForQuestionAnswering), ["start_positions", "end_positions"])          # find_labels works regardless of the...

[View in documentation](test_file_utils.py_docs.md)

### `everything`

Occurrences: 1

Context: ...rt unittest  import transformers  # Try to import everything from transformers to ensure every object can be l...

[View in documentation](test_file_utils.py_docs.md)

### `find_labels`

Occurrences: 6

Context: ...h from transformers.utils import ContextManagers, find_labels, is_torch_available   if is_torch_available():   ...

[View in documentation](test_file_utils.py_docs.md)

### `find_spec`

Occurrences: 1

Context: ..._spec__ is not None         assert importlib.util.find_spec("transformers") is not None   class GenericUtilTe...

[View in documentation](test_file_utils.py_docs.md)

### `importlib`

Occurrences: 3

Context: ...ions under the License.  import contextlib import importlib import io import unittest  import transformers  #...

[View in documentation](test_file_utils.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...ormers.utils import ContextManagers, find_labels, is_torch_available   if is_torch_available():     from transformers ...

[View in documentation](test_file_utils.py_docs.md)

### `mock_stdout`

Occurrences: 6

Context: ...O)     def test_context_managers_no_context(self, mock_stdout):         with ContextManagers([]):             p...

[View in documentation](test_file_utils.py_docs.md)

### `name`

Occurrences: 2

Context: ...co  REVISION_ID_DEFAULT = "main" # Default branch name REVISION_ID_ONE_SPECIFIC_COMMIT = "f2c752cfc5c0ab...

[View in documentation](test_file_utils.py_docs.md)

### `new_callable`

Occurrences: 3

Context: ...TestCase):     @unittest.mock.patch("sys.stdout", new_callable=io.StringIO)     def test_context_managers_no_con...

[View in documentation](test_file_utils.py_docs.md)

### `next_sentence_label`

Occurrences: 1

Context: ...qual(find_labels(BertForPreTraining), ["labels", "next_sentence_label"])         self.assertEqual(find_labels(BertForQu...

[View in documentation](test_file_utils.py_docs.md)

### `pytorch_model`

Occurrences: 1

Context: ...92e5199ec2fe168a2ee7998e3b8e9bcb1d3" # Sha-256 of pytorch_model.bin on the top of `main`, for checking purposes  ...

[View in documentation](test_file_utils.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...rs.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, require_torch from transformers.utils import ContextManagers, f...

[View in documentation](test_file_utils.py_docs.md)

### `start_positions`

Occurrences: 1

Context: ...ertEqual(find_labels(BertForQuestionAnswering), ["start_positions", "end_positions"])          # find_labels works ...

[View in documentation](test_file_utils.py_docs.md)

### `test_context_managers_no_context`

Occurrences: 1

Context: ...h("sys.stdout", new_callable=io.StringIO)     def test_context_managers_no_context(self, mock_stdout):         with ContextManagers(...

[View in documentation](test_file_utils.py_docs.md)

### `test_context_managers_one_context`

Occurrences: 1

Context: ...h("sys.stdout", new_callable=io.StringIO)     def test_context_managers_one_context(self, mock_stdout):         with ContextManagers(...

[View in documentation](test_file_utils.py_docs.md)

### `test_context_managers_two_context`

Occurrences: 1

Context: ...h("sys.stdout", new_callable=io.StringIO)     def test_context_managers_two_context(self, mock_stdout):         with ContextManagers(...

[View in documentation](test_file_utils.py_docs.md)

### `test_find_labels_pt`

Occurrences: 1

Context: ...nBye!\nAu revoir!\n")      @require_torch     def test_find_labels_pt(self):         self.assertEqual(find_labels(BertF...

[View in documentation](test_file_utils.py_docs.md)

### `test_module_spec_available`

Occurrences: 1

Context: ... TestImportMechanisms(unittest.TestCase):     def test_module_spec_available(self):         # If the spec is missing, importli...

[View in documentation](test_file_utils.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...nsformers import *  # noqa F406 from transformers.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, require_torch fr...

[View in documentation](test_file_utils.py_docs.md)

### `transformers`

Occurrences: 8

Context: ...mport importlib import io import unittest  import transformers  # Try to import everything from transformers to ...

[View in documentation](test_file_utils.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ded. from transformers import *  # noqa F406 from transformers.testing_utils import DUMMY_UNKNOWN_IDENTIFIER, require_torch fr...

[View in documentation](test_file_utils.py_docs.md)

### `transformers.utils`

Occurrences: 1

Context: ...port DUMMY_UNKNOWN_IDENTIFIER, require_torch from transformers.utils import ContextManagers, find_labels, is_torch_ava...

[View in documentation](test_file_utils.py_docs.md)

### `unittest`

Occurrences: 6

Context: ...port contextlib import importlib import io import unittest  import transformers  # Try to import everything ...

[View in documentation](test_file_utils.py_docs.md)

