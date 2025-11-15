# Keywords: test_processing_owlv2.py

**File**: `tests/models/owlv2/test_processing_owlv2.py`
**Keywords extracted**: 19

---

## Keyword Index

### `Owlv2Processor`

Occurrences: 2

Context: ...empfile import unittest  from transformers import Owlv2Processor from transformers.testing_utils import require_sc...

[View in documentation](test_processing_owlv2.py_docs.md)

### `Owlv2ProcessorTest`

Occurrences: 1

Context: ...mport ProcessorTesterMixin   @require_scipy class Owlv2ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_owlv2.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ...uire_scipy  from ...test_processing_common import ProcessorTesterMixin   @require_scipy class Owlv2ProcessorTest(Process...

[View in documentation](test_processing_owlv2.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...Owlv2ProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = Owlv2Processor      @clas...

[View in documentation](test_processing_owlv2.py_docs.md)

### `from_pretrained`

Occurrences: 1

Context: ...mkdtemp()         processor = cls.processor_class.from_pretrained("google/owlv2-base-patch16-ensemble")         pro...

[View in documentation](test_processing_owlv2.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True) ...

[View in documentation](test_processing_owlv2.py_docs.md)

### `processor_class`

Occurrences: 2

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = Owlv2Processor      @classmethod     def setUpC...

[View in documentation](test_processing_owlv2.py_docs.md)

### `require_scipy`

Occurrences: 2

Context: ...2Processor from transformers.testing_utils import require_scipy  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_owlv2.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...e/owlv2-base-patch16-ensemble")         processor.save_pretrained(cls.tmpdirname)      @classmethod     def tearDow...

[View in documentation](test_processing_owlv2.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ..._class = Owlv2Processor      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_owlv2.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...import shutil import tempfile import unittest  from transformer...

[View in documentation](test_processing_owlv2.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...trained(cls.tmpdirname)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_owlv2.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...import shutil import tempfile import unittest  from transformers import Owlv2Pr...

[View in documentation](test_processing_owlv2.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...rmers.testing_utils import require_scipy  from ...test_processing_common import ProcessorTesterMixin   @require_scipy clas...

[View in documentation](test_processing_owlv2.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...nsformers import Owlv2Processor from transformers.testing_utils import require_scipy  from ...test_processing_com...

[View in documentation](test_processing_owlv2.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...port shutil import tempfile import unittest  from transformers import Owlv2Processor from transformers.testing_u...

[View in documentation](test_processing_owlv2.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...est  from transformers import Owlv2Processor from transformers.testing_utils import require_scipy  from ...test_processing_com...

[View in documentation](test_processing_owlv2.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...import shutil import tempfile import unittest  from transformers import Owlv2Processor from tra...

[View in documentation](test_processing_owlv2.py_docs.md)

