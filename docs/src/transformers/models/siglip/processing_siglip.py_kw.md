# Keywords: processing_siglip.py

**File**: `src/transformers/models/siglip/processing_siglip.py`
**Keywords extracted**: 9

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_siglip.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ... for SigLIP. """  from ...processing_utils import ProcessorMixin   class SiglipProcessor(ProcessorMixin):     r"""...

[View in documentation](processing_siglip.py_docs.md)

### `SiglipImageProcessor`

Occurrences: 2

Context: ...ipProcessor`] offers all the functionalities of [`SiglipImageProcessor`] and [`SiglipTokenizer`]. See the     [`~SiglipP...

[View in documentation](processing_siglip.py_docs.md)

### `SiglipProcessor`

Occurrences: 5

Context: ......processing_utils import ProcessorMixin   class SiglipProcessor(ProcessorMixin):     r"""     Constructs a Siglip...

[View in documentation](processing_siglip.py_docs.md)

### `SiglipTokenizer`

Occurrences: 2

Context: ...functionalities of [`SiglipImageProcessor`] and [`SiglipTokenizer`]. See the     [`~SiglipProcessor.__call__`] and ...

[View in documentation](processing_siglip.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, image_processor, tokenizer):         super(...

[View in documentation](processing_siglip.py_docs.md)

### `image_processor`

Occurrences: 3

Context: ...decode`] for more information.      Args:         image_processor ([`SiglipImageProcessor`]):             The image...

[View in documentation](processing_siglip.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...age/Text processor class for SigLIP. """  from ...processing_utils import ProcessorMixin   class SiglipProcessor(Pro...

[View in documentation](processing_siglip.py_docs.md)

