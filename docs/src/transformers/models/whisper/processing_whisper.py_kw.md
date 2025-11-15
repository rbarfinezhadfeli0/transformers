# Keywords: processing_whisper.py

**File**: `src/transformers/models/whisper/processing_whisper.py`
**Keywords extracted**: 17

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2022 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_whisper.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ... for Whisper """  from ...processing_utils import ProcessorMixin   class WhisperProcessor(ProcessorMixin):     r""...

[View in documentation](processing_whisper.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...audio is None and text is None:             raise ValueError("You need to specify either an `audio` or `text` ...

[View in documentation](processing_whisper.py_docs.md)

### `WhisperFeatureExtractor`

Occurrences: 5

Context: ...erProcessor`] offers all the functionalities of [`WhisperFeatureExtractor`] and [`WhisperTokenizer`]. See     the [`~Whispe...

[View in documentation](processing_whisper.py_docs.md)

### `WhisperProcessor`

Occurrences: 5

Context: ......processing_utils import ProcessorMixin   class WhisperProcessor(ProcessorMixin):     r"""     Constructs a Whispe...

[View in documentation](processing_whisper.py_docs.md)

### `WhisperTokenizer`

Occurrences: 4

Context: ...ctionalities of [`WhisperFeatureExtractor`] and [`WhisperTokenizer`]. See     the [`~WhisperProcessor.__call__`] and...

[View in documentation](processing_whisper.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...isperTokenizer`]. See     the [`~WhisperProcessor.__call__`] and [`~WhisperProcessor.decode`] for more infor...

[View in documentation](processing_whisper.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, feature_extractor, tokenizer):         supe...

[View in documentation](processing_whisper.py_docs.md)

### `feature_extractor`

Occurrences: 4

Context: ...decode`] for more information.      Args:         feature_extractor (`WhisperFeatureExtractor`):             An insta...

[View in documentation](processing_whisper.py_docs.md)

### `get_decoder_prompt_ids`

Occurrences: 2

Context: ...).__init__(feature_extractor, tokenizer)      def get_decoder_prompt_ids(self, task=None, language=None, no_timestamps=Tru...

[View in documentation](processing_whisper.py_docs.md)

### `get_prompt_ids`

Occurrences: 2

Context: ...s["input_ids"]             return inputs      def get_prompt_ids(self, text: str, return_tensors="np"):         re...

[View in documentation](processing_whisper.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...  else:             inputs["labels"] = encodings["input_ids"]             return inputs      def get_prompt_i...

[View in documentation](processing_whisper.py_docs.md)

### `no_timestamps`

Occurrences: 3

Context: ...ecoder_prompt_ids(self, task=None, language=None, no_timestamps=True):         return self.tokenizer.get_decoder_...

[View in documentation](processing_whisper.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ..." Speech processor class for Whisper """  from ...processing_utils import ProcessorMixin   class WhisperProcessor(Pr...

[View in documentation](processing_whisper.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...n inputs      def get_prompt_ids(self, text: str, return_tensors="np"):         return self.tokenizer.get_prompt_i...

[View in documentation](processing_whisper.py_docs.md)

### `sampling_rate`

Occurrences: 4

Context: ...        audio = kwargs.pop("audio", None)         sampling_rate = kwargs.pop("sampling_rate", None)         text ...

[View in documentation](processing_whisper.py_docs.md)

