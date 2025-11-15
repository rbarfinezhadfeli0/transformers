# Keywords: processing_granite_speech.py

**File**: `src/transformers/models/granite_speech/processing_granite_speech.py`
**Keywords extracted**: 35

---

## Keyword Index

### `BatchFeature`

Occurrences: 3

Context: ...rt Union  from ...feature_extraction_utils import BatchFeature from ...processing_utils import ProcessorMixin fr...

[View in documentation](processing_granite_speech.py_docs.md)

### `GraniteSpeechProcessor`

Occurrences: 2

Context: ...ch  logger = logging.get_logger(__name__)   class GraniteSpeechProcessor(ProcessorMixin):     def __init__(         self, ...

[View in documentation](processing_granite_speech.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_granite_speech.py_docs.md)

### `PreTokenizedInput`

Occurrences: 3

Context: ... ProcessorMixin from ...tokenization_utils import PreTokenizedInput, TextInput from ...utils import is_torch_availabl...

[View in documentation](processing_granite_speech.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...port BatchFeature from ...processing_utils import ProcessorMixin from ...tokenization_utils import PreTokenizedInp...

[View in documentation](processing_granite_speech.py_docs.md)

### `TextInput`

Occurrences: 3

Context: ...m ...tokenization_utils import PreTokenizedInput, TextInput from ...utils import is_torch_available, logging ...

[View in documentation](processing_granite_speech.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...t[0], str):             return text         raise TypeError("Invalid text provided! Text should be a string o...

[View in documentation](processing_granite_speech.py_docs.md)

### `Union`

Occurrences: 4

Context: ... class for Granite Speech."""  from typing import Union  from ...feature_extraction_utils import BatchFea...

[View in documentation](processing_granite_speech.py_docs.md)

### `__call__`

Occurrences: 1

Context: ... tokenizer, chat_template=chat_template)      def __call__(         self,         text: Union[TextInput, Pre...

[View in documentation](processing_granite_speech.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...s GraniteSpeechProcessor(ProcessorMixin):     def __init__(         self,         audio_processor,         t...

[View in documentation](processing_granite_speech.py_docs.md)

### `_get_validated_text`

Occurrences: 2

Context: ...es_backends(self, ["torch"])          text = self._get_validated_text(text)         prompt_strings = text          if a...

[View in documentation](processing_granite_speech.py_docs.md)

### `audio_embed_sizes`

Occurrences: 3

Context: ...        # from the feature extractor.             audio_embed_sizes = audio_inputs.pop("audio_embed_sizes")          ...

[View in documentation](processing_granite_speech.py_docs.md)

### `audio_inputs`

Occurrences: 4

Context: ...            # processors, e.g., vLLM.             audio_inputs = self.audio_processor(audio, device=device)     ...

[View in documentation](processing_granite_speech.py_docs.md)

### `audio_processor`

Occurrences: 3

Context: ...orMixin):     def __init__(         self,         audio_processor,         tokenizer,         audio_token="<|audio|...

[View in documentation](processing_granite_speech.py_docs.md)

### `audio_token`

Occurrences: 8

Context: ...      audio_processor,         tokenizer,         audio_token="<|audio|>",         chat_template=None,     ):  ...

[View in documentation](processing_granite_speech.py_docs.md)

### `chat_template`

Occurrences: 3

Context: ...kenizer,         audio_token="<|audio|>",         chat_template=None,     ):         self.audio_token = tokenizer...

[View in documentation](processing_granite_speech.py_docs.md)

### `feature`

Occurrences: 3

Context: ...a util to get_num_audio_tokens             # from feature lengths and call it here, rather than returning i...

[View in documentation](processing_granite_speech.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...ite Speech."""  from typing import Union  from ...feature_extraction_utils import BatchFeature from ...processing_utils impo...

[View in documentation](processing_granite_speech.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...h_available():     import torch  logger = logging.get_logger(__name__)   class GraniteSpeechProcessor(Processo...

[View in documentation](processing_granite_speech.py_docs.md)

### `get_num_audio_tokens`

Occurrences: 1

Context: ...# TODO (@alex-jw-brooks); we should add a util to get_num_audio_tokens             # from feature lengths and call it he...

[View in documentation](processing_granite_speech.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ... import is_torch_available, logging from ...utils.import_utils import requires_backends   if is_torch_available(...

[View in documentation](processing_granite_speech.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...PreTokenizedInput, TextInput from ...utils import is_torch_available, logging from ...utils.import_utils import requir...

[View in documentation](processing_granite_speech.py_docs.md)

### `num_replaced`

Occurrences: 3

Context: ... next             prompt_strings = []             num_replaced = 0             for sample in text:              ...

[View in documentation](processing_granite_speech.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...ture_extraction_utils import BatchFeature from ...processing_utils import ProcessorMixin from ...tokenization_utils ...

[View in documentation](processing_granite_speech.py_docs.md)

### `prompt_strings`

Occurrences: 6

Context: ...    text = self._get_validated_text(text)         prompt_strings = text          if audio is not None:            ...

[View in documentation](processing_granite_speech.py_docs.md)

### `requires_backends`

Occurrences: 2

Context: ...ilable, logging from ...utils.import_utils import requires_backends   if is_torch_available():     import torch  logg...

[View in documentation](processing_granite_speech.py_docs.md)

### `text_inputs`

Occurrences: 2

Context: ...rgs:             kwargs["padding"] = True         text_inputs = self.tokenizer(prompt_strings, **kwargs)       ...

[View in documentation](processing_granite_speech.py_docs.md)

### `tokenization_utils`

Occurrences: 1

Context: ......processing_utils import ProcessorMixin from ...tokenization_utils import PreTokenizedInput, TextInput from ...utils...

[View in documentation](processing_granite_speech.py_docs.md)

### `torch`

Occurrences: 4

Context: ...es_backends   if is_torch_available():     import torch  logger = logging.get_logger(__name__)   class Gr...

[View in documentation](processing_granite_speech.py_docs.md)

### `typing`

Occurrences: 1

Context: .... """Processor class for Granite Speech."""  from typing import Union  from ...feature_extraction_utils im...

[View in documentation](processing_granite_speech.py_docs.md)

