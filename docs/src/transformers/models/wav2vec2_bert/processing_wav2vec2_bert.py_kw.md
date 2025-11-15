# Keywords: processing_wav2vec2_bert.py

**File**: `src/transformers/models/wav2vec2_bert/processing_wav2vec2_bert.py`
**Keywords extracted**: 33

---

## Keyword Index

### `AudioInput`

Occurrences: 2

Context: ...in, Unpack from ...tokenization_utils_base import AudioInput, PreTokenizedInput, TextInput   class Wav2Vec2Ber...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `BatchEncoding`

Occurrences: 2

Context: ...tch of sequences).         Returns:             [`BatchEncoding`]: A [`BatchEncoding`] with the following fields:...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...batch of audios to be prepared. Each audio can be NumPy array or PyTorch tensor. In case                 ...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `Optional`

Occurrences: 3

Context: ...r class for Wav2Vec2-BERT """  from typing import Optional, Union  from ...processing_utils import Processin...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `PreTokenizedInput`

Occurrences: 2

Context: ...rom ...tokenization_utils_base import AudioInput, PreTokenizedInput, TextInput   class Wav2Vec2BertProcessorKwargs(Pr...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 7

Context: ...nalities of [`SeamlessM4TFeatureExtractor`] and [`PreTrainedTokenizer`].     See the docstring of [`~Wav2Vec2Processor....

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ... Optional, Union  from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Au...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ... to be prepared. Each audio can be NumPy array or PyTorch tensor. In case                 of a NumPy array/...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `TextInput`

Occurrences: 2

Context: ..._utils_base import AudioInput, PreTokenizedInput, TextInput   class Wav2Vec2BertProcessorKwargs(ProcessingKwa...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...audio is None and text is None:             raise ValueError("You need to specify either an `audio` or `text` ...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertProcessor`

Occurrences: 2

Context: ...gKwargs, total=False):     _defaults = {}   class Wav2Vec2BertProcessor(ProcessorMixin):     r"""     Constructs a Wav2Ve...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `Wav2Vec2BertProcessorKwargs`

Occurrences: 3

Context: ... AudioInput, PreTokenizedInput, TextInput   class Wav2Vec2BertProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...`].     See the docstring of [`~Wav2Vec2Processor.__call__`] and [`~Wav2Vec2Processor.decode`] for more info...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, feature_extractor, tokenizer):         supe...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...urned when `audio` is not `None`.             - **attention_mask** -- List of indices specifying which timestamps ...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `audio_kwargs`

Occurrences: 1

Context: ... = self.feature_extractor(audio, **output_kwargs["audio_kwargs"])         if text is not None:             encod...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `feature_extractor`

Occurrences: 6

Context: ...decode`] for more information.      Args:         feature_extractor (`SeamlessM4TFeatureExtractor`):             An i...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `feature_extractor_input_names`

Occurrences: 2

Context: ... ids and the model seems to not need them         feature_extractor_input_names = self.feature_extractor.model_input_names       ...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          if audi...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `input_features`

Occurrences: 13

Context: ...ding`] with the following fields:             - **input_features** -- Audio input features to be fed to a model. R...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `input_ids`

Occurrences: 3

Context: ...text` and `audio` are not `None`.             - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `model_input_names`

Occurrences: 2

Context: ...     return input_features      @property     def model_input_names(self):         # The processor doesn't return tex...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `output_kwargs`

Occurrences: 3

Context: ... an `audio` or `text` input to process.")         output_kwargs = self._merge_kwargs(             Wav2Vec2BertPro...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ... """  from typing import Optional, Union  from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack f...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `text_kwargs`

Occurrences: 1

Context: ...encodings = self.tokenizer(text, **output_kwargs["text_kwargs"])          if text is None:             return i...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import AudioInput, PreTokenizedInput, TextInput  ...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...         Wav2Vec2BertProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

### `typing`

Occurrences: 1

Context: ...peech processor class for Wav2Vec2-BERT """  from typing import Optional, Union  from ...processing_utils ...

[View in documentation](processing_wav2vec2_bert.py_docs.md)

