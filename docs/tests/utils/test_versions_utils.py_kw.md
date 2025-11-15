# Keywords: test_versions_utils.py

**File**: `tests/utils/test_versions_utils.py`
**Keywords extracted**: 17

---

## Keyword Index

### `DependencyVersionCheckTest`

Occurrences: 1

Context: ...n([str(x) for x in sys.version_info[:3]])   class DependencyVersionCheckTest(TestCasePlus):     def test_core(self):         #...

[View in documentation](test_versions_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2020 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_versions_utils.py_docs.md)

### `ImportError`

Occurrences: 2

Context: ...     require_version_core(req)             except ImportError as e:                 self.assertIn(f"{req} is re...

[View in documentation](test_versions_utils.py_docs.md)

### `PackageNotFoundError`

Occurrences: 1

Context: ...n_core(req)             except importlib.metadata.PackageNotFoundError as e:                 self.assertIn(f"The '{req}'...

[View in documentation](test_versions_utils.py_docs.md)

### `TestCasePlus`

Occurrences: 2

Context: ...mport sys  from transformers.testing_utils import TestCasePlus from transformers.utils.versions import require_v...

[View in documentation](test_versions_utils.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...     require_version_core(req)             except ValueError as e:                 self.assertIn("requirement ...

[View in documentation](test_versions_utils.py_docs.md)

### `importlib.metadata`

Occurrences: 3

Context: ...ions and # limitations under the License.  import importlib.metadata import sys  from transformers.testing_utils impor...

[View in documentation](test_versions_utils.py_docs.md)

### `numpy_ver`

Occurrences: 5

Context: ...ns import require_version, require_version_core   numpy_ver = importlib.metadata.version("numpy") python_ver ...

[View in documentation](test_versions_utils.py_docs.md)

### `python_ver`

Occurrences: 2

Context: ...  numpy_ver = importlib.metadata.version("numpy") python_ver = ".".join([str(x) for x in sys.version_info[:3]]...

[View in documentation](test_versions_utils.py_docs.md)

### `require_version`

Occurrences: 2

Context: ...tCasePlus from transformers.utils.versions import require_version, require_version_core   numpy_ver = importlib.met...

[View in documentation](test_versions_utils.py_docs.md)

### `require_version_core`

Occurrences: 19

Context: ...ansformers.utils.versions import require_version, require_version_core   numpy_ver = importlib.metadata.version("numpy")...

[View in documentation](test_versions_utils.py_docs.md)

### `test_core`

Occurrences: 1

Context: ...DependencyVersionCheckTest(TestCasePlus):     def test_core(self):         # lt + different version strings  ...

[View in documentation](test_versions_utils.py_docs.md)

### `test_python`

Occurrences: 1

Context: ...   self.assertIn("need one of ", str(e))      def test_python(self):         # matching requirement         req...

[View in documentation](test_versions_utils.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ... importlib.metadata import sys  from transformers.testing_utils import TestCasePlus from transformers.utils.versi...

[View in documentation](test_versions_utils.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...ense.  import importlib.metadata import sys  from transformers.testing_utils import TestCasePlus from transformers.utils.versi...

[View in documentation](test_versions_utils.py_docs.md)

### `transformers.utils.versions`

Occurrences: 1

Context: ...ansformers.testing_utils import TestCasePlus from transformers.utils.versions import require_version, require_version_core   nu...

[View in documentation](test_versions_utils.py_docs.md)

### `version_info`

Occurrences: 1

Context: ...umpy") python_ver = ".".join([str(x) for x in sys.version_info[:3]])   class DependencyVersionCheckTest(TestCase...

[View in documentation](test_versions_utils.py_docs.md)

