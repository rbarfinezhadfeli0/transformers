# Keywords: processing_siglip2.py

**File**: `src/transformers/models/siglip2/processing_siglip2.py`
**Keywords extracted**: 16

---

## Keyword Index

### `GemmaTokenizerFast`

Occurrences: 2

Context: ...unctionalities of [`Siglip2ImageProcessor`] and [`GemmaTokenizerFast`]. See the     [`~Siglip2Processor.__call__`] and...

[View in documentation](processing_siglip2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_siglip2.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...for SigLIP2. """  from ...processing_utils import ProcessingKwargs, ProcessorMixin   class Siglip2ProcessorKwargs(Pr...

[View in documentation](processing_siglip2.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin   class Siglip2ProcessorKwargs(ProcessingKwargs, ...

[View in documentation](processing_siglip2.py_docs.md)

### `Siglip2Processor`

Occurrences: 5

Context: ...       "patch_size": 16,         },     }   class Siglip2Processor(ProcessorMixin):     r"""     Constructs a Siglip...

[View in documentation](processing_siglip2.py_docs.md)

### `Siglip2ProcessorKwargs`

Occurrences: 2

Context: ...s import ProcessingKwargs, ProcessorMixin   class Siglip2ProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_siglip2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...rocessor_kwargs = Siglip2ProcessorKwargs      def __init__(self, image_processor, tokenizer):         super(...

[View in documentation](processing_siglip2.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...decode`] for more information.      Args:         image_processor ([`Siglip2ImageProcessor`]):             The imag...

[View in documentation](processing_siglip2.py_docs.md)

### `images_kwargs`

Occurrences: 1

Context: ...            "max_length": 64,         },         "images_kwargs": {             "max_num_patches": 256,          ...

[View in documentation](processing_siglip2.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...         "text_kwargs": {             "padding": "max_length",             "truncation": True,             "ma...

[View in documentation](processing_siglip2.py_docs.md)

### `max_num_patches`

Occurrences: 1

Context: ...       },         "images_kwargs": {             "max_num_patches": 256,             "patch_size": 16,         },  ...

[View in documentation](processing_siglip2.py_docs.md)

### `patch_size`

Occurrences: 1

Context: ...             "max_num_patches": 256,             "patch_size": 16,         },     }   class Siglip2Processor(P...

[View in documentation](processing_siglip2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ge/Text processor class for SigLIP2. """  from ...processing_utils import ProcessingKwargs, ProcessorMixin   class S...

[View in documentation](processing_siglip2.py_docs.md)

### `text_kwargs`

Occurrences: 1

Context: ...gKwargs, total=False):     _defaults = {         "text_kwargs": {             "padding": "max_length",         ...

[View in documentation](processing_siglip2.py_docs.md)

### `valid_processor_kwargs`

Occurrences: 1

Context: ...  The tokenizer is a required input.     """      valid_processor_kwargs = Siglip2ProcessorKwargs      def __init__(self, ...

[View in documentation](processing_siglip2.py_docs.md)

