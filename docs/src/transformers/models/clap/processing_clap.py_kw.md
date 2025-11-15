# Keywords: processing_clap.py

**File**: `src/transformers/models/clap/processing_clap.py`
**Keywords extracted**: 13

---

## Keyword Index

### `ClapFeatureExtractor`

Occurrences: 2

Context: ...apProcessor`] offers all the functionalities of [`ClapFeatureExtractor`] and [`RobertaTokenizerFast`]. See the     [`~Cl...

[View in documentation](processing_clap.py_docs.md)

### `ClapProcessor`

Occurrences: 5

Context: ...g   logger = logging.get_logger(__name__)   class ClapProcessor(ProcessorMixin):     r"""     Constructs a CLAP p...

[View in documentation](processing_clap.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_clap.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ass for CLAP """  from ...processing_utils import ProcessorMixin from ...utils import logging   logger = logging.g...

[View in documentation](processing_clap.py_docs.md)

### `RoBerta`

Occurrences: 1

Context: ...cessor which wraps a CLAP feature extractor and a RoBerta tokenizer into a single processor.      [`ClapPro...

[View in documentation](processing_clap.py_docs.md)

### `RobertaTokenizerFast`

Occurrences: 2

Context: ...functionalities of [`ClapFeatureExtractor`] and [`RobertaTokenizerFast`]. See the     [`~ClapProcessor.__call__`] and [`...

[View in documentation](processing_clap.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, feature_extractor, tokenizer):         supe...

[View in documentation](processing_clap.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...decode`] for more information.      Args:         feature_extractor ([`ClapFeatureExtractor`]):             The audio...

[View in documentation](processing_clap.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...n from ...utils import logging   logger = logging.get_logger(__name__)   class ClapProcessor(ProcessorMixin): ...

[View in documentation](processing_clap.py_docs.md)

### `logging`

Occurrences: 2

Context: ..._utils import ProcessorMixin from ...utils import logging   logger = logging.get_logger(__name__)   class C...

[View in documentation](processing_clap.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... Audio/Text processor class for CLAP """  from ...processing_utils import ProcessorMixin from ...utils import loggin...

[View in documentation](processing_clap.py_docs.md)

