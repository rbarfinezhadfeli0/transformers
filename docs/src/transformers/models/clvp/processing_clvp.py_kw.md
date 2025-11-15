# Keywords: processing_clvp.py

**File**: `src/transformers/models/clvp/processing_clvp.py`
**Keywords extracted**: 16

---

## Keyword Index

### `ClvpFeatureExtractor`

Occurrences: 4

Context: ...vpProcessor`] offers all the functionalities of [`ClvpFeatureExtractor`] and [`ClvpTokenizer`]. See the     [`~ClvpProce...

[View in documentation](processing_clvp.py_docs.md)

### `ClvpProcessor`

Occurrences: 7

Context: ...g   logger = logging.get_logger(__name__)   class ClvpProcessor(ProcessorMixin):     r"""     Constructs a CLVP p...

[View in documentation](processing_clvp.py_docs.md)

### `ClvpTokenizer`

Occurrences: 4

Context: ...functionalities of [`ClvpFeatureExtractor`] and [`ClvpTokenizer`]. See the     [`~ClvpProcessor.__call__`], [`~Cl...

[View in documentation](processing_clvp.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_clvp.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...ass for CLVP """  from ...processing_utils import ProcessorMixin from ...utils import logging   logger = logging.g...

[View in documentation](processing_clvp.py_docs.md)

### `__call__`

Occurrences: 5

Context: ...d [`ClvpTokenizer`]. See the     [`~ClvpProcessor.__call__`], [`~ClvpProcessor.decode`] and [`~ClvpProcessor...

[View in documentation](processing_clvp.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, feature_extractor, tokenizer):         supe...

[View in documentation](processing_clvp.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ...], [`~ClvpProcessor.decode`] and [`~ClvpProcessor.batch_decode`] for more information.      Args:         featur...

[View in documentation](processing_clvp.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...decode`] for more information.      Args:         feature_extractor (`ClvpFeatureExtractor`):             An instance...

[View in documentation](processing_clvp.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...n from ...utils import logging   logger = logging.get_logger(__name__)   class ClvpProcessor(ProcessorMixin): ...

[View in documentation](processing_clvp.py_docs.md)

### `logging`

Occurrences: 2

Context: ..._utils import ProcessorMixin from ...utils import logging   logger = logging.get_logger(__name__)   class C...

[View in documentation](processing_clvp.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...cense.  """ Processor class for CLVP """  from ...processing_utils import ProcessorMixin from ...utils import loggin...

[View in documentation](processing_clvp.py_docs.md)

### `raw_speech`

Occurrences: 5

Context: ...for more         information.         """         raw_speech = kwargs.pop("raw_speech", None)         if raw_s...

[View in documentation](processing_clvp.py_docs.md)

### `sampling_rate`

Occurrences: 1

Context: ...s):         """         Forwards the `audio` and `sampling_rate` arguments to [`~ClvpFeatureExtractor.__call__`] ...

[View in documentation](processing_clvp.py_docs.md)

