# Keywords: test_convert_slow_tokenizer.py

**File**: `tests/utils/test_convert_slow_tokenizer.py`
**Keywords extracted**: 26

---

## Keyword Index

### `ConvertSlowTokenizerTest`

Occurrences: 1

Context: ...akeOriginalTokenizer:     vocab_file: str   class ConvertSlowTokenizerTest(unittest.TestCase):     def test_spm_converter_by...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `DeprecationWarning`

Occurrences: 2

Context: ...     w = [x for x in w if x.category.__name__ != "DeprecationWarning"]         self.assertEqual(len(w), 0)          or...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `FakeOriginalTokenizer`

Occurrences: 3

Context: ...ing_utils import get_tests_dir   @dataclass class FakeOriginalTokenizer:     vocab_file: str   class ConvertSlowTokenizer...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `SpmConverter`

Occurrences: 3

Context: ...  from transformers.convert_slow_tokenizer import SpmConverter from transformers.testing_utils import get_tests_...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...le: str   class ConvertSlowTokenizerTest(unittest.TestCase):     def test_spm_converter_bytefallback_warning...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `UserWarning`

Occurrences: 1

Context: ...ck)         # We are looking for if there is any `UserWarning` with         # `The sentencepiece tokenizer that...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `catch_warnings`

Occurrences: 2

Context: ...file_without_bytefallback)          with warnings.catch_warnings(record=True) as w:             _ = SpmConverter(o...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `class`

Occurrences: 2

Context: ...s.testing_utils import get_tests_dir   @dataclass class FakeOriginalTokenizer:     vocab_file: str   clas...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `convert_slow_tokenizer`

Occurrences: 1

Context: ...m dataclasses import dataclass  from transformers.convert_slow_tokenizer import SpmConverter from transformers.testing_uti...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `dataclass`

Occurrences: 2

Context: ... unittest import warnings from dataclasses import dataclass  from transformers.convert_slow_tokenizer import ...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `dataclasses`

Occurrences: 1

Context: ...import unittest import warnings from dataclasses import dataclass  from transformers.convert_slow_...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `from`

Occurrences: 3

Context: ...import unittest import warnings from dataclasses import dataclass  from transformers.c...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `get_tests_dir`

Occurrences: 3

Context: ...mConverter from transformers.testing_utils import get_tests_dir   @dataclass class FakeOriginalTokenizer:     voc...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `original_tokenizer_with_bytefallback`

Occurrences: 2

Context: ...ng"]         self.assertEqual(len(w), 0)          original_tokenizer_with_bytefallback = FakeOriginalTokenizer(vocab_file=spm_model_file...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `original_tokenizer_without_bytefallback`

Occurrences: 2

Context: ..._sentencepiece_with_bytefallback.model")          original_tokenizer_without_bytefallback = FakeOriginalTokenizer(vocab_file=spm_model_file...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `spm_model_file_with_bytefallback`

Occurrences: 2

Context: ..._dir("fixtures/test_sentencepiece.model")         spm_model_file_with_bytefallback = get_tests_dir("fixtures/test_sentencepiece_with...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `spm_model_file_without_bytefallback`

Occurrences: 2

Context: ...spm_converter_bytefallback_warning(self):         spm_model_file_without_bytefallback = get_tests_dir("fixtures/test_sentencepiece.mode...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `test_sentencepiece`

Occurrences: 1

Context: ...le_without_bytefallback = get_tests_dir("fixtures/test_sentencepiece.model")         spm_model_file_with_bytefallback ...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `test_sentencepiece_with_bytefallback`

Occurrences: 1

Context: ..._file_with_bytefallback = get_tests_dir("fixtures/test_sentencepiece_with_bytefallback.model")          original_tokenizer_without_bytef...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `test_spm_converter_bytefallback_warning`

Occurrences: 1

Context: ...vertSlowTokenizerTest(unittest.TestCase):     def test_spm_converter_bytefallback_warning(self):         spm_model_file_without_bytefallbac...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `testing_utils`

Occurrences: 1

Context: ...w_tokenizer import SpmConverter from transformers.testing_utils import get_tests_dir   @dataclass class FakeOrigi...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `transformers.convert_slow_tokenizer`

Occurrences: 1

Context: ... warnings from dataclasses import dataclass  from transformers.convert_slow_tokenizer import SpmConverter from transformers.testing_uti...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `transformers.testing_utils`

Occurrences: 1

Context: ...s.convert_slow_tokenizer import SpmConverter from transformers.testing_utils import get_tests_dir   @dataclass class FakeOrigi...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...import unittest import warnings from dataclasses import dataclass...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `vocab_file`

Occurrences: 3

Context: ...dir   @dataclass class FakeOriginalTokenizer:     vocab_file: str   class ConvertSlowTokenizerTest(unittest.Te...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...import unittest import warnings from dataclasses import dataclass  from transform...

[View in documentation](test_convert_slow_tokenizer.py_docs.md)

