# Keywords: processing_bros.py

**File**: `src/transformers/models/bros/processing_bros.py`
**Keywords extracted**: 17

---

## Keyword Index

### `BertTokenizerFast`

Occurrences: 3

Context: ...osProcessor`] offers all the functionalities of [`BertTokenizerFast`]. See the docstring of     [`~BrosProcessor.__ca...

[View in documentation](processing_bros.py_docs.md)

### `BrosProcessor`

Occurrences: 5

Context: ...        "verbose": True,         },     }   class BrosProcessor(ProcessorMixin):     r"""     Constructs a Bros p...

[View in documentation](processing_bros.py_docs.md)

### `BrosProcessorKwargs`

Occurrences: 2

Context: ...s import ProcessingKwargs, ProcessorMixin   class BrosProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_bros.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_bros.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...ss for Bros. """  from ...processing_utils import ProcessingKwargs, ProcessorMixin   class BrosProcessorKwargs(Proce...

[View in documentation](processing_bros.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin   class BrosProcessorKwargs(ProcessingKwargs, tot...

[View in documentation](processing_bros.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...:         if tokenizer is None:             raise ValueError("You need to specify a `tokenizer`.")          su...

[View in documentation](processing_bros.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...d_processor_kwargs = BrosProcessorKwargs      def __init__(self, tokenizer=None, **kwargs):         if token...

[View in documentation](processing_bros.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...efaults = {         "text_kwargs": {             "add_special_tokens": True,             "padding": False,            ...

[View in documentation](processing_bros.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...cense. """ Processor class for Bros. """  from ...processing_utils import ProcessingKwargs, ProcessorMixin   class B...

[View in documentation](processing_bros.py_docs.md)

### `return_length`

Occurrences: 1

Context: ...    "return_offsets_mapping": False,             "return_length": False,             "verbose": True,         }, ...

[View in documentation](processing_bros.py_docs.md)

### `return_offsets_mapping`

Occurrences: 1

Context: ..."return_special_tokens_mask": False,             "return_offsets_mapping": False,             "return_length": False,     ...

[View in documentation](processing_bros.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 1

Context: ...ng": False,             "stride": 0,             "return_overflowing_tokens": False,             "return_special_tokens_mask"...

[View in documentation](processing_bros.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 1

Context: ... "return_overflowing_tokens": False,             "return_special_tokens_mask": False,             "return_offsets_mapping": Fa...

[View in documentation](processing_bros.py_docs.md)

### `text_kwargs`

Occurrences: 1

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "add_special_tokens": True,      ...

[View in documentation](processing_bros.py_docs.md)

### `valid_processor_kwargs`

Occurrences: 1

Context: .... The tokenizer is a required input.     """      valid_processor_kwargs = BrosProcessorKwargs      def __init__(self, tok...

[View in documentation](processing_bros.py_docs.md)

