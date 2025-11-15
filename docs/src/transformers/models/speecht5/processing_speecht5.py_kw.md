# Keywords: processing_speecht5.py

**File**: `src/transformers/models/speecht5/processing_speecht5.py`
**Keywords extracted**: 19

---

## Keyword Index

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_speecht5.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...for SpeechT5."""  from ...processing_utils import ProcessorMixin   class SpeechT5Processor(ProcessorMixin):     r"...

[View in documentation](processing_speecht5.py_docs.md)

### `SpeechT5Processor`

Occurrences: 5

Context: ......processing_utils import ProcessorMixin   class SpeechT5Processor(ProcessorMixin):     r"""     Constructs a Speech...

[View in documentation](processing_speecht5.py_docs.md)

### `ValueError`

Occurrences: 5

Context: ... not None and text is not None:             raise ValueError(                 "Cannot process both `audio` and...

[View in documentation](processing_speecht5.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...`]. See     the docstring of [`~SpeechT5Processor.__call__`] and [`~SpeechT5Processor.decode`] for more info...

[View in documentation](processing_speecht5.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, feature_extractor, tokenizer):         supe...

[View in documentation](processing_speecht5.py_docs.md)

### `attention_mask`

Occurrences: 2

Context: ...            decoder_attention_mask = targets.get("attention_mask")             if decoder_attention_mask is not No...

[View in documentation](processing_speecht5.py_docs.md)

### `audio_target`

Occurrences: 14

Context: ...cess audio targets by using the argument         `audio_target`. This forwards the arguments to SpeechT5FeatureE...

[View in documentation](processing_speecht5.py_docs.md)

### `decoder_attention_mask`

Occurrences: 8

Context: ...           inputs["labels"] = labels              decoder_attention_mask = targets.get("attention_mask")             if de...

[View in documentation](processing_speecht5.py_docs.md)

### `feature_extractor`

Occurrences: 11

Context: ...decode`] for more information.      Args:         feature_extractor (`SpeechT5FeatureExtractor`):             An inst...

[View in documentation](processing_speecht5.py_docs.md)

### `feature_size`

Occurrences: 3

Context: ...       feature_size_hack = self.feature_extractor.feature_size                 self.feature_extractor.feature_si...

[View in documentation](processing_speecht5.py_docs.md)

### `feature_size_hack`

Occurrences: 2

Context: ...ts["input_ids"]             else:                 feature_size_hack = self.feature_extractor.feature_size            ...

[View in documentation](processing_speecht5.py_docs.md)

### `input_ids`

Occurrences: 14

Context: ...t_target, **kwargs)             labels = targets["input_ids"]         else:             targets = None       ...

[View in documentation](processing_speecht5.py_docs.md)

### `input_values`

Occurrences: 12

Context: ...ing_rate, **kwargs)             labels = targets["input_values"]         elif text_target is not None:          ...

[View in documentation](processing_speecht5.py_docs.md)

### `num_mel_bins`

Occurrences: 1

Context: ...e_extractor.feature_size = self.feature_extractor.num_mel_bins                 targets = self.feature_extractor....

[View in documentation](processing_speecht5.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ..."Speech processor class for SpeechT5."""  from ...processing_utils import ProcessorMixin   class SpeechT5Processor(P...

[View in documentation](processing_speecht5.py_docs.md)

### `sampling_rate`

Occurrences: 6

Context: ...target = kwargs.pop("audio_target", None)         sampling_rate = kwargs.pop("sampling_rate", None)          if a...

[View in documentation](processing_speecht5.py_docs.md)

### `text_target`

Occurrences: 13

Context: ...t`, or process text labels by using the argument `text_target`.         This forwards the arguments to SpeechT5...

[View in documentation](processing_speecht5.py_docs.md)

