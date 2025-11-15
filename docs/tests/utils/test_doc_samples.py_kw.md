# Keywords: test_doc_samples.py

**File**: `tests/utils/test_doc_samples.py`
**Keywords extracted**: 30

---

## Keyword Index

### `AttributeError`

Occurrences: 1

Context: ...s(len(result.failures), 0)                 except AttributeError:                     logger.info(f"{module_identi...

[View in documentation](test_doc_samples.py_docs.md)

### `DocTestSuite`

Occurrences: 1

Context: ...e_identifier)                     suite = doctest.DocTestSuite(module_identifier)                     result = u...

[View in documentation](test_doc_samples.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2019-present, the HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](test_doc_samples.py_docs.md)

### `Path`

Occurrences: 8

Context: ...ing import os import unittest from pathlib import Path  import transformers from transformers.testing_ut...

[View in documentation](test_doc_samples.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...quire_torch @slow class TestCodeExamples(unittest.TestCase):     def analyze_directory(         self,       ...

[View in documentation](test_doc_samples.py_docs.md)

### `TestCodeExamples`

Occurrences: 1

Context: ...sable the doc tests.") @require_torch @slow class TestCodeExamples(unittest.TestCase):     def analyze_directory(   ...

[View in documentation](test_doc_samples.py_docs.md)

### `TextTestRunner`

Occurrences: 1

Context: ...identifier)                     result = unittest.TextTestRunner().run(suite)                     self.assertIs(le...

[View in documentation](test_doc_samples.py_docs.md)

### `analyze_directory`

Occurrences: 6

Context: ...lass TestCodeExamples(unittest.TestCase):     def analyze_directory(         self,         directory: Path,         i...

[View in documentation](test_doc_samples.py_docs.md)

### `doc_source_directory`

Occurrences: 2

Context: ...tifiers)      def test_doc_sources(self):         doc_source_directory = Path("docs/source")         ignore_files = ["fa...

[View in documentation](test_doc_samples.py_docs.md)

### `doctest`

Occurrences: 4

Context: ...sions and # limitations under the License. import doctest import logging import os import unittest from pat...

[View in documentation](test_doc_samples.py_docs.md)

### `ignore_files`

Occurrences: 12

Context: ...h,         identifier: str | None = None,         ignore_files: list[str] | None = None,         n_identifier: s...

[View in documentation](test_doc_samples.py_docs.md)

### `logging`

Occurrences: 2

Context: ...itations under the License. import doctest import logging import os import unittest from pathlib import Pat...

[View in documentation](test_doc_samples.py_docs.md)

### `modeling_ctrl`

Occurrences: 1

Context: ... "modeling"         ignore_files = [             "modeling_ctrl.py",             "modeling_tf_ctrl.py",         ]...

[View in documentation](test_doc_samples.py_docs.md)

### `modeling_tf_ctrl`

Occurrences: 1

Context: ... = [             "modeling_ctrl.py",             "modeling_tf_ctrl.py",         ]         self.analyze_directory(tra...

[View in documentation](test_doc_samples.py_docs.md)

### `module_identifier`

Occurrences: 5

Context: ...le)              if only_modules:                 module_identifier = file.split(".")[0]                 try:        ...

[View in documentation](test_doc_samples.py_docs.md)

### `n_identifier`

Occurrences: 7

Context: ...   ignore_files: list[str] | None = None,         n_identifier: str | list[str] | None = None,         only_modu...

[View in documentation](test_doc_samples.py_docs.md)

### `n_identifiers`

Occurrences: 2

Context: ...mers_directory = Path("src/transformers")         n_identifiers = ["configuration", "modeling", "tokenization"]  ...

[View in documentation](test_doc_samples.py_docs.md)

### `only_modules`

Occurrences: 4

Context: ...dentifier: str | list[str] | None = None,         only_modules: bool = True,     ):         """         Runs thr...

[View in documentation](test_doc_samples.py_docs.md)

### `pathlib`

Occurrences: 1

Context: ...est import logging import os import unittest from pathlib import Path  import transformers from transformer...

[View in documentation](test_doc_samples.py_docs.md)

### `require_torch`

Occurrences: 2

Context: ...ansformers from transformers.testing_utils import require_torch, slow   logger = logging.getLogger()   @unittest....

[View in documentation](test_doc_samples.py_docs.md)

### `test_configuration_examples`

Occurrences: 1

Context: ...ransformers_directory, identifier=files)      def test_configuration_examples(self):         transformers_directory = Path("src...

[View in documentation](test_doc_samples.py_docs.md)

### `test_doc_sources`

Occurrences: 1

Context: ...s_directory, n_identifier=n_identifiers)      def test_doc_sources(self):         doc_source_directory = Path("docs/...

[View in documentation](test_doc_samples.py_docs.md)

### `test_modeling_examples`

Occurrences: 1

Context: ...         self.assertIs(result.failed, 0)      def test_modeling_examples(self):         transformers_directory = Path("src...

[View in documentation](test_doc_samples.py_docs.md)

### `test_remaining_examples`

Occurrences: 1

Context: ...ransformers_directory, identifier=files)      def test_remaining_examples(self):         transformers_directory = Path("src...

[View in documentation](test_doc_samples.py_docs.md)

### `test_tokenization_examples`

Occurrences: 1

Context: ...tifier=files, ignore_files=ignore_files)      def test_tokenization_examples(self):         transformers_directory = Path("src...

[View in documentation](test_doc_samples.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...mport Path  import transformers from transformers.testing_utils import require_torch, slow   logger = logging.get...

[View in documentation](test_doc_samples.py_docs.md)

### `transformers`

Occurrences: 7

Context: ... import unittest from pathlib import Path  import transformers from transformers.testing_utils import require_to...

[View in documentation](test_doc_samples.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...rom pathlib import Path  import transformers from transformers.testing_utils import require_torch, slow   logger = logging.get...

[View in documentation](test_doc_samples.py_docs.md)

### `transformers_directory`

Occurrences: 8

Context: ...0)      def test_modeling_examples(self):         transformers_directory = Path("src/transformers")         files = "model...

[View in documentation](test_doc_samples.py_docs.md)

### `unittest`

Occurrences: 4

Context: ...e. import doctest import logging import os import unittest from pathlib import Path  import transformers fro...

[View in documentation](test_doc_samples.py_docs.md)

