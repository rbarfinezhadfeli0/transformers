# Keywords: processing_seamless_m4t.py

**File**: `src/transformers/models/seamless_m4t/processing_seamless_m4t.py`
**Keywords extracted**: 38

---

## Keyword Index

### `AudioInput`

Occurrences: 2

Context: ...mport Optional, Union  from ...audio_utils import AudioInput from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `BatchEncoding`

Occurrences: 2

Context: ...ngth of the audio.         Returns:             [`BatchEncoding`]: A [`BatchEncoding`] with the following fields:...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `NumPy`

Occurrences: 2

Context: ...batch of audios to be prepared. Each audio can be NumPy array or PyTorch tensor. In case                 ...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `Optional`

Occurrences: 5

Context: ...sor class for SeamlessM4T """  from typing import Optional, Union  from ...audio_utils import AudioInput fro...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...gs, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging   logger ...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `ProcessingKwargs`

Occurrences: 3

Context: ...import AudioInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, TextKwargs, Unpack from ...token...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, TextKwargs, Unpack from ...tokenization_utils_ba...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `PyTorch`

Occurrences: 2

Context: ... to be prepared. Each audio can be NumPy array or PyTorch tensor. In case                 of a NumPy array/...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `SeamlessM4TProcessor`

Occurrences: 5

Context: ... SeamlessM4TTextKwargs     _defaults = {}   class SeamlessM4TProcessor(ProcessorMixin):     r"""     Constructs a Seamle...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `SeamlessM4TProcessorKwargs`

Occurrences: 2

Context: ...Optional[str]     tgt_lang: Optional[str]   class SeamlessM4TProcessorKwargs(ProcessingKwargs, total=False):     text_kwargs: ...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `SeamlessM4TTextKwargs`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class SeamlessM4TTextKwargs(TextKwargs):     src_lang: Optional[str]     tgt_...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging   logger = logging.g...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `TextKwargs`

Occurrences: 2

Context: ...ng_utils import ProcessingKwargs, ProcessorMixin, TextKwargs, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...not None and audio is not None:             raise ValueError(                 "Text and audios are mututally e...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `__call__`

Occurrences: 5

Context: ...TTokenizerFast`]. See the [`~SeamlessM4TProcessor.__call__`] and [`~SeamlessM4TProcessor.decode`] for     mo...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ssor_kwargs = SeamlessM4TProcessorKwargs      def __init__(self, feature_extractor, tokenizer):         supe...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...turned when `text` is not `None`.             - **attention_mask** -- List of indices specifying which tokens shou...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ... """  from typing import Optional, Union  from ...audio_utils import AudioInput from ...processing_utils import...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `feature_extractor`

Occurrences: 3

Context: ...de`] for     more information.      Args:         feature_extractor ([`SeamlessM4TFeatureExtractor`]):             Th...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t from ...utils import logging   logger = logging.get_logger(__name__)   class SeamlessM4TTextKwargs(TextKwarg...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `input_features`

Occurrences: 1

Context: ...xt` is not               `None`).             - **input_features** -- Audio input features to be fed to a model. R...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...ing`] with the following fields:              - **input_ids** -- List of token ids to be fed to a model. Retu...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `is_split_into_words`

Occurrences: 1

Context: ...ngs (pretokenized), you must set                 `is_split_into_words=True` (to lift the ambiguity with a batch of sequ...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `logging`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import logging   logger = logging.get_logger(__name__)   class S...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...n_mask=True` or if *"attention_mask"* is in `self.model_input_names` and if `text` is not               `None`).     ...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...on  from ...audio_utils import AudioInput from ...processing_utils import ProcessingKwargs, ProcessorMixin, TextKwar...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ... be attended to by the model (when               `return_attention_mask=True` or if *"attention_mask"* is in `self.model_...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `src_lang`

Occurrences: 1

Context: ..._)   class SeamlessM4TTextKwargs(TextKwargs):     src_lang: Optional[str]     tgt_lang: Optional[str]   clas...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `text_kwargs`

Occurrences: 1

Context: ...ocessorKwargs(ProcessingKwargs, total=False):     text_kwargs: SeamlessM4TTextKwargs     _defaults = {}   class...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `tgt_lang`

Occurrences: 1

Context: ...args(TextKwargs):     src_lang: Optional[str]     tgt_lang: Optional[str]   class SeamlessM4TProcessorKwargs...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...wargs, ProcessorMixin, TextKwargs, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `typing`

Occurrences: 1

Context: ...io/Text processor class for SeamlessM4T """  from typing import Optional, Union  from ...audio_utils impor...

[View in documentation](processing_seamless_m4t.py_docs.md)

### `valid_processor_kwargs`

Occurrences: 1

Context: ...  The tokenizer is a required input.     """      valid_processor_kwargs = SeamlessM4TProcessorKwargs      def __init__(se...

[View in documentation](processing_seamless_m4t.py_docs.md)

