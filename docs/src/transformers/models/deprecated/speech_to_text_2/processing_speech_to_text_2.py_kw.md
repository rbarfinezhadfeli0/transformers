# Keywords: processing_speech_to_text_2.py

**File**: `src/transformers/models/deprecated/speech_to_text_2/processing_speech_to_text_2.py`
**Keywords extracted**: 20

---

## Keyword Index

### `AutoFeatureExtractor`

Occurrences: 6

Context: ...t2Processor`] offers all the functionalities of [`AutoFeatureExtractor`] and [`Speech2Text2Tokenizer`].     See the [`~S...

[View in documentation](processing_speech_to_text_2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_speech_to_text_2.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ... contextmanager  from ....processing_utils import ProcessorMixin   class Speech2Text2Processor(ProcessorMixin):   ...

[View in documentation](processing_speech_to_text_2.py_docs.md)

### `Speech2Text2Processor`

Occurrences: 6

Context: ......processing_utils import ProcessorMixin   class Speech2Text2Processor(ProcessorMixin):     r"""     Constructs a Speech...

[View in documentation](processing_speech_to_text_2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...audio is None and text is None:             raise ValueError("You need to specify either an `audio` or `text` ...

[View in documentation](processing_speech_to_text_2.py_docs.md)

### `__call__`

Occurrences: 5

Context: ...Tokenizer`].     See the [`~Speech2Text2Processor.__call__`] and [`~Speech2Text2Processor.decode`] for more ...

[View in documentation](processing_speech_to_text_2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...okenizer_class = "Speech2Text2Tokenizer"      def __init__(self, feature_extractor, tokenizer):         supe...

[View in documentation](processing_speech_to_text_2.py_docs.md)

### `as_target_processor`

Occurrences: 3

Context: ...d in the context         [`~Speech2Text2Processor.as_target_processor`] this method forwards all its arguments to      ...

[View in documentation](processing_speech_to_text_2.py_docs.md)

### `contextlib`

Occurrences: 1

Context: ... class for Speech2Text2 """  import warnings from contextlib import contextmanager  from ....processing_utils ...

[View in documentation](processing_speech_to_text_2.py_docs.md)

### `contextmanager`

Occurrences: 2

Context: ...Text2 """  import warnings from contextlib import contextmanager  from ....processing_utils import ProcessorMixin ...

[View in documentation](processing_speech_to_text_2.py_docs.md)

### `current_processor`

Occurrences: 4

Context: ...init__(feature_extractor, tokenizer)         self.current_processor = self.feature_extractor         self._in_target_...

[View in documentation](processing_speech_to_text_2.py_docs.md)

### `feature_extractor`

Occurrences: 6

Context: ...decode`] for more information.      Args:         feature_extractor (`AutoFeatureExtractor`):             An instance...

[View in documentation](processing_speech_to_text_2.py_docs.md)

### `feature_extractor_class`

Occurrences: 1

Context: .... The tokenizer is a required input.     """      feature_extractor_class = "AutoFeatureExtractor"     tokenizer_class = "S...

[View in documentation](processing_speech_to_text_2.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...  else:             inputs["labels"] = encodings["input_ids"]             return inputs      @contextmanager ...

[View in documentation](processing_speech_to_text_2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...s from contextlib import contextmanager  from ....processing_utils import ProcessorMixin   class Speech2Text2Process...

[View in documentation](processing_speech_to_text_2.py_docs.md)

### `raw_speech`

Occurrences: 3

Context: ...f.current_processor(*args, **kwargs)          if "raw_speech" in kwargs:             warnings.warn("Using `raw...

[View in documentation](processing_speech_to_text_2.py_docs.md)

### `sampling_rate`

Occurrences: 4

Context: ...        audio = kwargs.pop("audio", None)         sampling_rate = kwargs.pop("sampling_rate", None)         text ...

[View in documentation](processing_speech_to_text_2.py_docs.md)

### `tokenizer_class`

Occurrences: 1

Context: ...ture_extractor_class = "AutoFeatureExtractor"     tokenizer_class = "Speech2Text2Tokenizer"      def __init__(self,...

[View in documentation](processing_speech_to_text_2.py_docs.md)

### `warnings`

Occurrences: 3

Context: ...eech processor class for Speech2Text2 """  import warnings from contextlib import contextmanager  from ....p...

[View in documentation](processing_speech_to_text_2.py_docs.md)

