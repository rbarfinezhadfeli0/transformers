# Keywords: processing_parakeet.py

**File**: `src/transformers/models/parakeet/processing_parakeet.py`
**Keywords extracted**: 38

---

## Keyword Index

### `AudioInput`

Occurrences: 2

Context: ...mport Optional, Union  from ...audio_utils import AudioInput, make_list_of_audio from ...processing_utils impo...

[View in documentation](processing_parakeet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_parakeet.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...limitations under the License. from typing import Optional, Union  from ...audio_utils import AudioInput, ma...

[View in documentation](processing_parakeet.py_docs.md)

### `ParakeetProcessor`

Occurrences: 2

Context: ..._kwargs": {"return_tensors": "pt"},     }   class ParakeetProcessor(ProcessorMixin):     def __init__(self, feature_e...

[View in documentation](processing_parakeet.py_docs.md)

### `ParakeetProcessorKwargs`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class ParakeetProcessorKwargs(ProcessingKwargs, total=False):     _defaults = {...

[View in documentation](processing_parakeet.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ...in, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging   logger ...

[View in documentation](processing_parakeet.py_docs.md)

### `ProcessingKwargs`

Occurrences: 2

Context: ...ake_list_of_audio from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_util...

[View in documentation](processing_parakeet.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import Pr...

[View in documentation](processing_parakeet.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils import logging   logger = logging.g...

[View in documentation](processing_parakeet.py_docs.md)

### `ValueError`

Occurrences: 1

Context: ...udio_kwargs"]["sampling_rate"]:             raise ValueError(                 f"The sampling rate of the audio...

[View in documentation](processing_parakeet.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...).__init__(feature_extractor, tokenizer)      def __call__(         self,         audio: AudioInput,        ...

[View in documentation](processing_parakeet.py_docs.md)

### `__init__`

Occurrences: 2

Context: ... class ParakeetProcessor(ProcessorMixin):     def __init__(self, feature_extractor, tokenizer):         supe...

[View in documentation](processing_parakeet.py_docs.md)

### `add_special_tokens`

Occurrences: 1

Context: ...            "padding_side": "right",             "add_special_tokens": False,         },         "common_kwargs": {"re...

[View in documentation](processing_parakeet.py_docs.md)

### `audio_kwargs`

Occurrences: 5

Context: ...gKwargs, total=False):     _defaults = {         "audio_kwargs": {             "sampling_rate": 16000,          ...

[View in documentation](processing_parakeet.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ...ense. from typing import Optional, Union  from ...audio_utils import AudioInput, make_list_of_audio from ...pro...

[View in documentation](processing_parakeet.py_docs.md)

### `common_kwargs`

Occurrences: 1

Context: ... "add_special_tokens": False,         },         "common_kwargs": {"return_tensors": "pt"},     }   class Parakee...

[View in documentation](processing_parakeet.py_docs.md)

### `feature_extractor`

Occurrences: 4

Context: ...Processor(ProcessorMixin):     def __init__(self, feature_extractor, tokenizer):         super().__init__(feature_ext...

[View in documentation](processing_parakeet.py_docs.md)

### `feature_extractor_input_names`

Occurrences: 2

Context: ...property     def model_input_names(self):         feature_extractor_input_names = self.feature_extractor.model_input_names       ...

[View in documentation](processing_parakeet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...t from ...utils import logging   logger = logging.get_logger(__name__)   class ParakeetProcessorKwargs(Process...

[View in documentation](processing_parakeet.py_docs.md)

### `init_kwargs`

Occurrences: 1

Context: ...             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,         )          if samp...

[View in documentation](processing_parakeet.py_docs.md)

### `input_ids`

Occurrences: 1

Context: ...  else:             inputs["labels"] = encodings["input_ids"]             return inputs      @property     de...

[View in documentation](processing_parakeet.py_docs.md)

### `logging`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import logging   logger = logging.get_logger(__name__)   class P...

[View in documentation](processing_parakeet.py_docs.md)

### `make_list_of_audio`

Occurrences: 2

Context: ...al, Union  from ...audio_utils import AudioInput, make_list_of_audio from ...processing_utils import ProcessingKwargs,...

[View in documentation](processing_parakeet.py_docs.md)

### `model_input_names`

Occurrences: 2

Context: ...             return inputs      @property     def model_input_names(self):         feature_extractor_input_names = se...

[View in documentation](processing_parakeet.py_docs.md)

### `output_kwargs`

Occurrences: 6

Context: ...       audio = make_list_of_audio(audio)          output_kwargs = self._merge_kwargs(             ParakeetProcess...

[View in documentation](processing_parakeet.py_docs.md)

### `padding_side`

Occurrences: 1

Context: ...rgs": {             "padding": True,             "padding_side": "right",             "add_special_tokens": Fals...

[View in documentation](processing_parakeet.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ils import AudioInput, make_list_of_audio from ...processing_utils import ProcessingKwargs, ProcessorMixin, Unpack f...

[View in documentation](processing_parakeet.py_docs.md)

### `return_tensors`

Occurrences: 1

Context: ...ns": False,         },         "common_kwargs": {"return_tensors": "pt"},     }   class ParakeetProcessor(Processo...

[View in documentation](processing_parakeet.py_docs.md)

### `sampling_rate`

Occurrences: 8

Context: ...faults = {         "audio_kwargs": {             "sampling_rate": 16000,             "padding": "longest",       ...

[View in documentation](processing_parakeet.py_docs.md)

### `text_kwargs`

Occurrences: 2

Context: ...        "padding": "longest",         },         "text_kwargs": {             "padding": True,             "pad...

[View in documentation](processing_parakeet.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ... ProcessingKwargs, ProcessorMixin, Unpack from ...tokenization_utils_base import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_parakeet.py_docs.md)

### `tokenizer_init_kwargs`

Occurrences: 1

Context: ...             ParakeetProcessorKwargs,             tokenizer_init_kwargs=self.tokenizer.init_kwargs,             **kwargs,...

[View in documentation](processing_parakeet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...issions and # limitations under the License. from typing import Optional, Union  from ...audio_utils impor...

[View in documentation](processing_parakeet.py_docs.md)

### `warning_once`

Occurrences: 1

Context: ...     if sampling_rate is None:             logger.warning_once(                 f"You've provided audio without ...

[View in documentation](processing_parakeet.py_docs.md)

