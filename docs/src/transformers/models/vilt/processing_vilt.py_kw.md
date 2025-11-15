# Keywords: processing_vilt.py

**File**: `src/transformers/models/vilt/processing_vilt.py`
**Keywords extracted**: 18

---

## Keyword Index

### `BertTokenizerFast`

Occurrences: 3

Context: ...e functionalities of [`ViltImageProcessor`] and [`BertTokenizerFast`]. See the     docstring of [`~ViltProcessor.__ca...

[View in documentation](processing_vilt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_vilt.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...ss for ViLT. """  from ...processing_utils import ProcessingKwargs, ProcessorMixin   class ViltProcessorKwargs(Proce...

[View in documentation](processing_vilt.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin   class ViltProcessorKwargs(ProcessingKwargs, tot...

[View in documentation](processing_vilt.py_docs.md)

### `ViltImageProcessor`

Occurrences: 3

Context: ...ltProcessor`] offers all the functionalities of [`ViltImageProcessor`] and [`BertTokenizerFast`]. See the     docstrin...

[View in documentation](processing_vilt.py_docs.md)

### `ViltProcessor`

Occurrences: 5

Context: ...        "verbose": True,         },     }   class ViltProcessor(ProcessorMixin):     r"""     Constructs a ViLT p...

[View in documentation](processing_vilt.py_docs.md)

### `ViltProcessorKwargs`

Occurrences: 2

Context: ...s import ProcessingKwargs, ProcessorMixin   class ViltProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_vilt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...d_processor_kwargs = ViltProcessorKwargs      def __init__(self, image_processor=None, tokenizer=None, **kwa...

[View in documentation](processing_vilt.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...efaults = {         "text_kwargs": {             "add_special_tokens": True,             "padding": False,            ...

[View in documentation](processing_vilt.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...decode`] for more information.      Args:         image_processor (`ViltImageProcessor`, *optional*):             A...

[View in documentation](processing_vilt.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...cense. """ Processor class for ViLT. """  from ...processing_utils import ProcessingKwargs, ProcessorMixin   class V...

[View in documentation](processing_vilt.py_docs.md)

### `return_length`

Occurrences: 1

Context: ...    "return_offsets_mapping": False,             "return_length": False,             "verbose": True,         }, ...

[View in documentation](processing_vilt.py_docs.md)

### `return_offsets_mapping`

Occurrences: 1

Context: ..."return_special_tokens_mask": False,             "return_offsets_mapping": False,             "return_length": False,     ...

[View in documentation](processing_vilt.py_docs.md)

### `return_overflowing_tokens`

Occurrences: 1

Context: ...ng": False,             "stride": 0,             "return_overflowing_tokens": False,             "return_special_tokens_mask"...

[View in documentation](processing_vilt.py_docs.md)

### `return_special_tokens_mask`

Occurrences: 1

Context: ... "return_overflowing_tokens": False,             "return_special_tokens_mask": False,             "return_offsets_mapping": Fa...

[View in documentation](processing_vilt.py_docs.md)

### `text_kwargs`

Occurrences: 1

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "add_special_tokens": True,      ...

[View in documentation](processing_vilt.py_docs.md)

### `valid_processor_kwargs`

Occurrences: 1

Context: .... The tokenizer is a required input.     """      valid_processor_kwargs = ViltProcessorKwargs      def __init__(self, ima...

[View in documentation](processing_vilt.py_docs.md)

