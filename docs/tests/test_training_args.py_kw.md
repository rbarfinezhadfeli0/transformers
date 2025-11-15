# Keywords: test_training_args.py

**File**: `tests/test_training_args.py`
**Keywords extracted**: 21

---

## Keyword Index

### `TemporaryDirectory`

Occurrences: 2

Context: ...espected when specified."""         with tempfile.TemporaryDirectory() as tmp_dir:             args = TrainingArgument...

[View in documentation](test_training_args.py_docs.md)

### `TestCase`

Occurrences: 1

Context: ...gArguments   class TestTrainingArguments(unittest.TestCase):     def test_default_output_dir(self):         ...

[View in documentation](test_training_args.py_docs.md)

### `TestTrainingArguments`

Occurrences: 1

Context: ...rom transformers import TrainingArguments   class TestTrainingArguments(unittest.TestCase):     def test_default_output_d...

[View in documentation](test_training_args.py_docs.md)

### `TrainingArguments`

Occurrences: 10

Context: ...empfile import unittest  from transformers import TrainingArguments   class TestTrainingArguments(unittest.TestCase):...

[View in documentation](test_training_args.py_docs.md)

### `ValueError`

Occurrences: 4

Context: ...t is unacceptable:         with self.assertRaises(ValueError):             TrainingArguments(torch_empty_cache...

[View in documentation](test_training_args.py_docs.md)

### `do_train`

Occurrences: 1

Context: ...           output_dir=output_dir,                 do_train=True,                 save_strategy="no",        ...

[View in documentation](test_training_args.py_docs.md)

### `output_dir`

Occurrences: 13

Context: ...st_default_output_dir(self):         """Test that output_dir defaults to 'trainer_output' when not specified."...

[View in documentation](test_training_args.py_docs.md)

### `report_to`

Occurrences: 1

Context: ...              save_strategy="no",                 report_to=None,             )             self.assertFalse(...

[View in documentation](test_training_args.py_docs.md)

### `save_steps`

Occurrences: 1

Context: ...    args.save_strategy = "steps"             args.save_steps = 1             self.assertFalse(os.path.exists(o...

[View in documentation](test_training_args.py_docs.md)

### `save_strategy`

Occurrences: 4

Context: ...ists(output_dir))              # Create args with save_strategy="no" - should not create directory             ar...

[View in documentation](test_training_args.py_docs.md)

### `tempfile`

Occurrences: 3

Context: ...import os import tempfile import unittest  from transformers import Trainin...

[View in documentation](test_training_args.py_docs.md)

### `test_custom_output_dir`

Occurrences: 1

Context: ...Equal(args.output_dir, "trainer_output")      def test_custom_output_dir(self):         """Test that output_dir is respect...

[View in documentation](test_training_args.py_docs.md)

### `test_default_output_dir`

Occurrences: 1

Context: ...TestTrainingArguments(unittest.TestCase):     def test_default_output_dir(self):         """Test that output_dir defaults t...

[View in documentation](test_training_args.py_docs.md)

### `test_output`

Occurrences: 1

Context: ...:             output_dir = os.path.join(tmp_dir, "test_output")              # Directory should not exist befor...

[View in documentation](test_training_args.py_docs.md)

### `test_output_dir_creation`

Occurrences: 1

Context: ...lf.assertEqual(args.output_dir, tmp_dir)      def test_output_dir_creation(self):         """Test that output_dir is created...

[View in documentation](test_training_args.py_docs.md)

### `test_torch_empty_cache_steps_requirements`

Occurrences: 1

Context: ...d when actually needed (e.g. in Trainer)      def test_torch_empty_cache_steps_requirements(self):         """Test that torch_empty_cache_ste...

[View in documentation](test_training_args.py_docs.md)

### `tmp_dir`

Occurrences: 5

Context: ..."""         with tempfile.TemporaryDirectory() as tmp_dir:             args = TrainingArguments(output_dir=...

[View in documentation](test_training_args.py_docs.md)

### `torch_empty_cache_steps`

Occurrences: 9

Context: ...he_steps_requirements(self):         """Test that torch_empty_cache_steps is a positive integer or None."""          # None...

[View in documentation](test_training_args.py_docs.md)

### `trainer_output`

Occurrences: 2

Context: ...lf):         """Test that output_dir defaults to 'trainer_output' when not specified."""         args = TrainingAr...

[View in documentation](test_training_args.py_docs.md)

### `transformers`

Occurrences: 1

Context: ...import os import tempfile import unittest  from transformers import TrainingArguments   class TestTrainingArgu...

[View in documentation](test_training_args.py_docs.md)

### `unittest`

Occurrences: 2

Context: ...import os import tempfile import unittest  from transformers import TrainingArguments   cla...

[View in documentation](test_training_args.py_docs.md)

