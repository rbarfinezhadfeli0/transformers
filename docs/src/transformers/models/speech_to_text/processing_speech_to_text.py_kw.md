# Keywords: processing_speech_to_text.py

**File**: `src/transformers/models/speech_to_text/processing_speech_to_text.py`
**Keywords extracted**: 14

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_speech_to_text.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ... import warnings  from ...processing_utils import ProcessorMixin   class Speech2TextProcessor(ProcessorMixin):    ...

[View in documentation](processing_speech_to_text.py_docs.md)

### `Speech2TextProcessor`

Occurrences: 6

Context: ......processing_utils import ProcessorMixin   class Speech2TextProcessor(ProcessorMixin):     r"""     Constructs a Speech...

[View in documentation](processing_speech_to_text.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...audio is None and text is None:             raise ValueError("You need to specify either an `audio` or `text` ...

[View in documentation](processing_speech_to_text.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...2TextTokenizer`]. See the [`~Speech2TextProcessor.__call__`] and [`~Speech2TextProcessor.decode`] for more  ...

[View in documentation](processing_speech_to_text.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, feature_extractor, tokenizer):         supe...

[View in documentation](processing_speech_to_text.py_docs.md)

### `as_target_processor`

Occurrences: 1

Context: ...ed in the context         [`~Speech2TextProcessor.as_target_processor`] this method forwards all its arguments to Speec...

[View in documentation](processing_speech_to_text.py_docs.md)

### `feature_extractor`

Occurrences: 4

Context: ...de`] for more     information.      Args:         feature_extractor (`Speech2TextFeatureExtractor`):             An i...

[View in documentation](processing_speech_to_text.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...  else:             inputs["labels"] = encodings["input_ids"]             return inputs   __all__ = ["Speech2...

[View in documentation](processing_speech_to_text.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ass for Speech2Text """  import warnings  from ...processing_utils import ProcessorMixin   class Speech2TextProcesso...

[View in documentation](processing_speech_to_text.py_docs.md)

### `raw_speech`

Occurrences: 3

Context: ...more         information.         """         if "raw_speech" in kwargs:             warnings.warn("Using `raw...

[View in documentation](processing_speech_to_text.py_docs.md)

### `sampling_rate`

Occurrences: 4

Context: ...        audio = kwargs.pop("audio", None)         sampling_rate = kwargs.pop("sampling_rate", None)         text ...

[View in documentation](processing_speech_to_text.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...peech processor class for Speech2Text """  import warnings  from ...processing_utils import ProcessorMixin  ...

[View in documentation](processing_speech_to_text.py_docs.md)

