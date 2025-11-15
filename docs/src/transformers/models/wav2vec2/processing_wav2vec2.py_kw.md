# Keywords: processing_wav2vec2.py

**File**: `src/transformers/models/wav2vec2/processing_wav2vec2.py`
**Keywords extracted**: 30

---

## Keyword Index

### `AudioInput`

Occurrences: 2

Context: ...in, Unpack from ...tokenization_utils_base import AudioInput, PreTokenizedInput, TextInput   class Wav2Vec2Pro...

[View in documentation](processing_wav2vec2.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2021 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_wav2vec2.py_docs.md)

### `Optional`

Occurrences: 3

Context: ... Wav2Vec2 """  import warnings from typing import Optional, Union  from ...processing_utils import Processin...

[View in documentation](processing_wav2vec2.py_docs.md)

### `PreTokenizedInput`

Occurrences: 2

Context: ...rom ...tokenization_utils_base import AudioInput, PreTokenizedInput, TextInput   class Wav2Vec2ProcessorKwargs(Proces...

[View in documentation](processing_wav2vec2.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 9

Context: ...tionalities of [`Wav2Vec2FeatureExtractor`] and [`PreTrainedTokenizer`].     See the docstring of [`~Wav2Vec2Processor....

[View in documentation](processing_wav2vec2.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ... Optional, Union  from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_wav2vec2.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Au...

[View in documentation](processing_wav2vec2.py_docs.md)

### `TextInput`

Occurrences: 2

Context: ..._utils_base import AudioInput, PreTokenizedInput, TextInput   class Wav2Vec2ProcessorKwargs(ProcessingKwargs,...

[View in documentation](processing_wav2vec2.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...audio is None and text is None:             raise ValueError("You need to specify either an `audio` or `text` ...

[View in documentation](processing_wav2vec2.py_docs.md)

### `Wav2Vec2Processor`

Occurrences: 5

Context: ...gKwargs, total=False):     _defaults = {}   class Wav2Vec2Processor(ProcessorMixin):     r"""     Constructs a Wav2Ve...

[View in documentation](processing_wav2vec2.py_docs.md)

### `Wav2Vec2ProcessorKwargs`

Occurrences: 3

Context: ... AudioInput, PreTokenizedInput, TextInput   class Wav2Vec2ProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_wav2vec2.py_docs.md)

### `__call__`

Occurrences: 8

Context: ...`].     See the docstring of [`~Wav2Vec2Processor.__call__`] and [`~Wav2Vec2Processor.decode`] for more info...

[View in documentation](processing_wav2vec2.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, feature_extractor, tokenizer):         supe...

[View in documentation](processing_wav2vec2.py_docs.md)

### `audio_kwargs`

Occurrences: 1

Context: ... = self.feature_extractor(audio, **output_kwargs["audio_kwargs"])         if text is not None:             encod...

[View in documentation](processing_wav2vec2.py_docs.md)

### `feature_extractor`

Occurrences: 6

Context: ...decode`] for more information.      Args:         feature_extractor (`Wav2Vec2FeatureExtractor`):             An inst...

[View in documentation](processing_wav2vec2.py_docs.md)

### `feature_extractor_input_names`

Occurrences: 2

Context: ... ids and the model seems to not need them         feature_extractor_input_names = self.feature_extractor.model_input_names       ...

[View in documentation](processing_wav2vec2.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          if audi...

[View in documentation](processing_wav2vec2.py_docs.md)

### `input_features`

Occurrences: 12

Context: ...izer.pad`] are called.          Args:             input_features:                 When the first argument is a dic...

[View in documentation](processing_wav2vec2.py_docs.md)

### `input_ids`

Occurrences: 2

Context: ...  else:             inputs["labels"] = encodings["input_ids"]             return inputs      def pad(self, *a...

[View in documentation](processing_wav2vec2.py_docs.md)

### `model_input_names`

Occurrences: 2

Context: ...     return input_features      @property     def model_input_names(self):         # The processor doesn't return tex...

[View in documentation](processing_wav2vec2.py_docs.md)

### `output_kwargs`

Occurrences: 3

Context: ...an `audio` or `text` input to process.")          output_kwargs = self._merge_kwargs(             Wav2Vec2Process...

[View in documentation](processing_wav2vec2.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...nings from typing import Optional, Union  from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack f...

[View in documentation](processing_wav2vec2.py_docs.md)

### `raw_speech`

Occurrences: 3

Context: ...ning the results of both.         """         if "raw_speech" in kwargs:             warnings.warn("Using `raw...

[View in documentation](processing_wav2vec2.py_docs.md)

### `text_kwargs`

Occurrences: 1

Context: ...encodings = self.tokenizer(text, **output_kwargs["text_kwargs"])          if text is None:             return i...

[View in documentation](processing_wav2vec2.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import AudioInput, PreTokenizedInput, TextInput  ...

[View in documentation](processing_wav2vec2.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...             Wav2Vec2ProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_wav2vec2.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ssor class for Wav2Vec2 """  import warnings from typing import Optional, Union  from ...processing_utils ...

[View in documentation](processing_wav2vec2.py_docs.md)

### `warnings`

Occurrences: 2

Context: ..." Speech processor class for Wav2Vec2 """  import warnings from typing import Optional, Union  from ...proce...

[View in documentation](processing_wav2vec2.py_docs.md)

