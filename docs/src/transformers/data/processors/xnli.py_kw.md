# Keywords: xnli.py

**File**: `src/transformers/data/processors/xnli.py`
**Keywords extracted**: 22

---

## Keyword Index

### `DataProcessor`

Occurrences: 2

Context: ...  from ...utils import logging from .utils import DataProcessor, InputExample   logger = logging.get_logger(__nam...

[View in documentation](xnli.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ... 2018 The Google AI Language Team Authors and The HuggingFace Inc. team. # Copyright (c) 2018, NVIDIA CORPORATI...

[View in documentation](xnli.py_docs.md)

### `InputExample`

Occurrences: 3

Context: ... import logging from .utils import DataProcessor, InputExample   logger = logging.get_logger(__name__)   class X...

[View in documentation](xnli.py_docs.md)

### `TypeError`

Occurrences: 6

Context: ...ot isinstance(text_a, str):                 raise TypeError(f"Training input {text_a} is not a string")      ...

[View in documentation](xnli.py_docs.md)

### `XnliProcessor`

Occurrences: 2

Context: ...e   logger = logging.get_logger(__name__)   class XnliProcessor(DataProcessor):     """     Processor for the XNL...

[View in documentation](xnli.py_docs.md)

### `__init__`

Occurrences: 1

Context: ...07a6c052b/run_classifier.py#L207     """      def __init__(self, language, train_language=None):         sel...

[View in documentation](xnli.py_docs.md)

### `data_dir`

Occurrences: 4

Context: ... train_language      def get_train_examples(self, data_dir):         """See base class."""         lg = self...

[View in documentation](xnli.py_docs.md)

### `get_labels`

Occurrences: 1

Context: ...b, label=label))         return examples      def get_labels(self):         """See base class."""         retu...

[View in documentation](xnli.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...rt DataProcessor, InputExample   logger = logging.get_logger(__name__)   class XnliProcessor(DataProcessor):  ...

[View in documentation](xnli.py_docs.md)

### `get_test_examples`

Occurrences: 1

Context: ...b, label=label))         return examples      def get_test_examples(self, data_dir):         """See base class."""   ...

[View in documentation](xnli.py_docs.md)

### `get_train_examples`

Occurrences: 1

Context: ...    self.train_language = train_language      def get_train_examples(self, data_dir):         """See base class."""   ...

[View in documentation](xnli.py_docs.md)

### `https`

Occurrences: 1

Context: ... Processor for the XNLI dataset. Adapted from     https://github.com/google-research/bert/blob/f39e881b16...

[View in documentation](xnli.py_docs.md)

### `logging`

Occurrences: 2

Context: ...d evaluation)"""  import os  from ...utils import logging from .utils import DataProcessor, InputExample   ...

[View in documentation](xnli.py_docs.md)

### `run_classifier`

Occurrences: 1

Context: ...ert/blob/f39e881b169b9d53bea03d2d341b31707a6c052b/run_classifier.py#L207     """      def __init__(self, language,...

[View in documentation](xnli.py_docs.md)

### `text_a`

Occurrences: 10

Context: ...tinue             guid = f"train-{i}"             text_a = line[0]             text_b = line[1]           ...

[View in documentation](xnli.py_docs.md)

### `text_b`

Occurrences: 10

Context: ...ain-{i}"             text_a = line[0]             text_b = line[1]             label = "contradiction" if ...

[View in documentation](xnli.py_docs.md)

### `train_language`

Occurrences: 5

Context: ...py#L207     """      def __init__(self, language, train_language=None):         self.language = language         s...

[View in documentation](xnli.py_docs.md)

### `xnli_output_modes`

Occurrences: 1

Context: ...xnli_processors = {     "xnli": XnliProcessor, }  xnli_output_modes = {     "xnli": "classification", }  xnli_tasks_n...

[View in documentation](xnli.py_docs.md)

### `xnli_processors`

Occurrences: 1

Context: ...turn ["contradiction", "entailment", "neutral"]   xnli_processors = {     "xnli": XnliProcessor, }  xnli_output_mod...

[View in documentation](xnli.py_docs.md)

### `xnli_tasks_num_labels`

Occurrences: 1

Context: ...output_modes = {     "xnli": "classification", }  xnli_tasks_num_labels = {     "xnli": 3, } ...

[View in documentation](xnli.py_docs.md)

