# Keywords: test_processing_parakeet.py

**File**: `tests/models/parakeet/test_processing_parakeet.py`
**Keywords extracted**: 27

---

## Keyword Index

### `AutoProcessor`

Occurrences: 4

Context: ...empfile import unittest  from transformers import AutoProcessor, ParakeetProcessor from transformers.testing_util...

[View in documentation](test_processing_parakeet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2025 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](test_processing_parakeet.py_docs.md)

### `ParakeetProcessor`

Occurrences: 3

Context: ...unittest  from transformers import AutoProcessor, ParakeetProcessor from transformers.testing_utils import require_to...

[View in documentation](test_processing_parakeet.py_docs.md)

### `ParakeetProcessorTest`

Occurrences: 1

Context: ...rMixin   @require_torch @require_torchaudio class ParakeetProcessorTest(ProcessorTesterMixin, unittest.TestCase):     pro...

[View in documentation](test_processing_parakeet.py_docs.md)

### `ProcessorTesterMixin`

Occurrences: 2

Context: ...torchaudio  from ...test_processing_common import ProcessorTesterMixin   @require_torch @require_torchaudio class Parake...

[View in documentation](test_processing_parakeet.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...akeetProcessorTest(ProcessorTesterMixin, unittest.TestCase):     processor_class = ParakeetProcessor     tex...

[View in documentation](test_processing_parakeet.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...cessor.from_pretrained(self.tmpdirname, **kwargs).feature_extractor      def get_processor(self, **kwargs):         r...

[View in documentation](test_processing_parakeet.py_docs.md)

### `from_pretrained`

Occurrences: 4

Context: ...t-ctc-1.1b"         processor = ParakeetProcessor.from_pretrained(cls.checkpoint)         processor.save_pretrained...

[View in documentation](test_processing_parakeet.py_docs.md)

### `get_feature_extractor`

Occurrences: 1

Context: ...ned(self.tmpdirname, **kwargs).tokenizer      def get_feature_extractor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_parakeet.py_docs.md)

### `get_processor`

Occurrences: 1

Context: ....tmpdirname, **kwargs).feature_extractor      def get_processor(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_parakeet.py_docs.md)

### `get_tokenizer`

Occurrences: 1

Context: ...rocessor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kwargs):         return AutoProcessor.fro...

[View in documentation](test_processing_parakeet.py_docs.md)

### `ignore_errors`

Occurrences: 1

Context: ...Class(cls):         shutil.rmtree(cls.tmpdirname, ignore_errors=True) ...

[View in documentation](test_processing_parakeet.py_docs.md)

### `processor_class`

Occurrences: 1

Context: ...est(ProcessorTesterMixin, unittest.TestCase):     processor_class = ParakeetProcessor     text_input_name = "labels...

[View in documentation](test_processing_parakeet.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...tProcessor from transformers.testing_utils import require_torch, require_torchaudio  from ...test_processing_comm...

[View in documentation](test_processing_parakeet.py_docs.md)

### `require_torchaudio`

Occurrences: 2

Context: ... transformers.testing_utils import require_torch, require_torchaudio  from ...test_processing_common import ProcessorT...

[View in documentation](test_processing_parakeet.py_docs.md)

### `save_pretrained`

Occurrences: 1

Context: ...from_pretrained(cls.checkpoint)         processor.save_pretrained(cls.tmpdirname)      def get_tokenizer(self, **kw...

[View in documentation](test_processing_parakeet.py_docs.md)

### `setUpClass`

Occurrences: 1

Context: ...t_input_name = "labels"      @classmethod     def setUpClass(cls):         cls.tmpdirname = tempfile.mkdtemp()...

[View in documentation](test_processing_parakeet.py_docs.md)

### `shutil`

Occurrences: 2

Context: ...ions and # limitations under the License.  import shutil import tempfile import unittest  from transformer...

[View in documentation](test_processing_parakeet.py_docs.md)

### `tearDownClass`

Occurrences: 1

Context: ...f.tmpdirname, **kwargs)      @classmethod     def tearDownClass(cls):         shutil.rmtree(cls.tmpdirname, ignor...

[View in documentation](test_processing_parakeet.py_docs.md)

### `tempfile`

Occurrences: 2

Context: ...itations under the License.  import shutil import tempfile import unittest  from transformers import AutoPro...

[View in documentation](test_processing_parakeet.py_docs.md)

### `test_processing_common`

Occurrences: 1

Context: ...import require_torch, require_torchaudio  from ...test_processing_common import ProcessorTesterMixin   @require_torch @req...

[View in documentation](test_processing_parakeet.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...utoProcessor, ParakeetProcessor from transformers.testing_utils import require_torch, require_torchaudio  from .....

[View in documentation](test_processing_parakeet.py_docs.md)

### `text_input_name`

Occurrences: 1

Context: ...ase):     processor_class = ParakeetProcessor     text_input_name = "labels"      @classmethod     def setUpClass(c...

[View in documentation](test_processing_parakeet.py_docs.md)

### `transformers`

Occurrences: 2

Context: ...port shutil import tempfile import unittest  from transformers import AutoProcessor, ParakeetProcessor from tran...

[View in documentation](test_processing_parakeet.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...mers import AutoProcessor, ParakeetProcessor from transformers.testing_utils import require_torch, require_torchaudio  from .....

[View in documentation](test_processing_parakeet.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...he License.  import shutil import tempfile import unittest  from transformers import AutoProcessor, Parakeet...

[View in documentation](test_processing_parakeet.py_docs.md)

