# Keywords: processing_mctct.py

**File**: `src/transformers/models/deprecated/mctct/processing_mctct.py`
**Keywords extracted**: 23

---

## Keyword Index

### `AutoTokenizer`

Occurrences: 7

Context: ...unctionalities of [`MCTCTFeatureExtractor`] and [`AutoTokenizer`]. See the     [`~MCTCTProcessor.__call__`] and [...

[View in documentation](processing_mctct.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_mctct.py_docs.md)

### `MCTCTProcessor`

Occurrences: 7

Context: ......processing_utils import ProcessorMixin   class MCTCTProcessor(ProcessorMixin):     r"""     Constructs a MCTCT ...

[View in documentation](processing_mctct.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 3

Context: ...essor`] this method forwards all its arguments to PreTrainedTokenizer's         [`~PreTrainedTokenizer.pad`]. Please re...

[View in documentation](processing_mctct.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ... contextmanager  from ....processing_utils import ProcessorMixin   class MCTCTProcessor(ProcessorMixin):     r""" ...

[View in documentation](processing_mctct.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...audio is None and text is None:             raise ValueError("You need to specify either an `audio` or `text` ...

[View in documentation](processing_mctct.py_docs.md)

### `__call__`

Occurrences: 5

Context: ... [`AutoTokenizer`]. See the     [`~MCTCTProcessor.__call__`] and [`~MCTCTProcessor.decode`] for more informa...

[View in documentation](processing_mctct.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...r"     tokenizer_class = "AutoTokenizer"      def __init__(self, feature_extractor, tokenizer):         supe...

[View in documentation](processing_mctct.py_docs.md)

### `as_target_processor`

Occurrences: 4

Context: ... If used in the context         [`~MCTCTProcessor.as_target_processor`] this method forwards all its arguments to AutoT...

[View in documentation](processing_mctct.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ...essor class for M-CTC-T """  import warnings from contextlib import contextmanager  from ....processing_utils ...

[View in documentation](processing_mctct.py_docs.md)

### `contextmanager`

Occurrences: 2

Context: ...CTC-T """  import warnings from contextlib import contextmanager  from ....processing_utils import ProcessorMixin ...

[View in documentation](processing_mctct.py_docs.md)

### `current_processor`

Occurrences: 5

Context: ...init__(feature_extractor, tokenizer)         self.current_processor = self.feature_extractor         self._in_target_...

[View in documentation](processing_mctct.py_docs.md)

### `decode`

Occurrences: 4

Context: ...`~MCTCTProcessor.__call__`] and [`~MCTCTProcessor.decode`] for more information.      Args:         featur...

[View in documentation](processing_mctct.py_docs.md)

### `feature_extractor`

Occurrences: 7

Context: ...decode`] for more information.      Args:         feature_extractor (`MCTCTFeatureExtractor`):             An instanc...

[View in documentation](processing_mctct.py_docs.md)

### `feature_extractor_class`

Occurrences: 1

Context: .... The tokenizer is a required input.     """      feature_extractor_class = "MCTCTFeatureExtractor"     tokenizer_class = "...

[View in documentation](processing_mctct.py_docs.md)

### `input_features`

Occurrences: 10

Context: ...f.current_processor.pad(*args, **kwargs)          input_features = kwargs.pop("input_features", None)         labe...

[View in documentation](processing_mctct.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...  else:             inputs["labels"] = encodings["input_ids"]             return inputs      def pad(self, *a...

[View in documentation](processing_mctct.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...s from contextlib import contextmanager  from ....processing_utils import ProcessorMixin   class MCTCTProcessor(Proc...

[View in documentation](processing_mctct.py_docs.md)

### `raw_speech`

Occurrences: 3

Context: ...f.current_processor(*args, **kwargs)          if "raw_speech" in kwargs:             warnings.warn("Using `raw...

[View in documentation](processing_mctct.py_docs.md)

### `sampling_rate`

Occurrences: 4

Context: ...        audio = kwargs.pop("audio", None)         sampling_rate = kwargs.pop("sampling_rate", None)         text ...

[View in documentation](processing_mctct.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...ure_extractor_class = "MCTCTFeatureExtractor"     tokenizer_class = "AutoTokenizer"      def __init__(self, feature...

[View in documentation](processing_mctct.py_docs.md)

### `warnings`

Occurrences: 3

Context: ..."" Speech processor class for M-CTC-T """  import warnings from contextlib import contextmanager  from ....p...

[View in documentation](processing_mctct.py_docs.md)

