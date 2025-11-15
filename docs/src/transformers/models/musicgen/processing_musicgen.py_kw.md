# Keywords: processing_musicgen.py

**File**: `src/transformers/models/musicgen/processing_musicgen.py`
**Keywords extracted**: 26

---

## Keyword Index

### `EnCodec`

Occurrences: 1

Context: ...   Constructs a MusicGen processor which wraps an EnCodec feature extractor and a T5 tokenizer into a singl...

[View in documentation](processing_musicgen.py_docs.md)

### `EncodecFeatureExtractor`

Occurrences: 5

Context: ...enProcessor`] offers all the functionalities of [`EncodecFeatureExtractor`] and [`TTokenizer`]. See     [`~MusicgenProcesso...

[View in documentation](processing_musicgen.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](processing_musicgen.py_docs.md)

### `MusicGen`

Occurrences: 3

Context: ...r the License. """ Text/audio processor class for MusicGen """  from typing import Any  import numpy as np  ...

[View in documentation](processing_musicgen.py_docs.md)

### `MusicgenProcessor`

Occurrences: 5

Context: ...cessorMixin from ...utils import to_numpy   class MusicgenProcessor(ProcessorMixin):     r"""     Constructs a MusicG...

[View in documentation](processing_musicgen.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...rds all its arguments to T5Tokenizer's         [`~PreTrainedTokenizer.batch_decode`]. Please refer to the docstring of ...

[View in documentation](processing_musicgen.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...port numpy as np  from ...processing_utils import ProcessorMixin from ...utils import to_numpy   class MusicgenPro...

[View in documentation](processing_musicgen.py_docs.md)

### `__call__`

Occurrences: 5

Context: ... and [`TTokenizer`]. See     [`~MusicgenProcessor.__call__`] and [`~MusicgenProcessor.decode`] for more info...

[View in documentation](processing_musicgen.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, feature_extractor, tokenizer):         supe...

[View in documentation](processing_musicgen.py_docs.md)

### `_decode_audio`

Occurrences: 2

Context: ...audio_values is not None:             return self._decode_audio(audio_values, padding_mask=padding_mask)         ...

[View in documentation](processing_musicgen.py_docs.md)

### `audio_values`

Occurrences: 14

Context: ... method for more information.         """         audio_values = kwargs.pop("audio", None)         padding_mask ...

[View in documentation](processing_musicgen.py_docs.md)

### `batch_decode`

Occurrences: 3

Context: ...return super().__call__(*args, **kwargs)      def batch_decode(self, *args, **kwargs):         """         This ...

[View in documentation](processing_musicgen.py_docs.md)

### `constant_values`

Occurrences: 1

Context: ...ding_mask, ((0, 0), (0, difference)), "constant", constant_values=padding_value)          audio_values = audio_valu...

[View in documentation](processing_musicgen.py_docs.md)

### `feature_extractor`

Occurrences: 5

Context: ...decode`] for more information.      Args:         feature_extractor (`EncodecFeatureExtractor`):             An insta...

[View in documentation](processing_musicgen.py_docs.md)

### `get_decoder_prompt_ids`

Occurrences: 2

Context: ...).__init__(feature_extractor, tokenizer)      def get_decoder_prompt_ids(self, task=None, language=None, no_timestamps=Tru...

[View in documentation](processing_musicgen.py_docs.md)

### `no_timestamps`

Occurrences: 3

Context: ...ecoder_prompt_ids(self, task=None, language=None, no_timestamps=True):         return self.tokenizer.get_decoder_...

[View in documentation](processing_musicgen.py_docs.md)

### `numpy`

Occurrences: 2

Context: ... for MusicGen """  from typing import Any  import numpy as np  from ...processing_utils import ProcessorM...

[View in documentation](processing_musicgen.py_docs.md)

### `padding_mask`

Occurrences: 12

Context: ... audio_values = kwargs.pop("audio", None)         padding_mask = kwargs.pop("padding_mask", None)          if le...

[View in documentation](processing_musicgen.py_docs.md)

### `padding_value`

Occurrences: 4

Context: ...erence = seq_len - padding_mask.shape[-1]         padding_value = 1 - self.feature_extractor.padding_value       ...

[View in documentation](processing_musicgen.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...om typing import Any  import numpy as np  from ...processing_utils import ProcessorMixin from ...utils import to_num...

[View in documentation](processing_musicgen.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...s = to_numpy(audio_values)         bsz, channels, seq_len = audio_values.shape          if padding_mask is ...

[View in documentation](processing_musicgen.py_docs.md)

### `sliced_audio`

Occurrences: 2

Context: ...tolist()         for i in range(bsz):             sliced_audio = np.asarray(audio_values[i])[                 pa...

[View in documentation](processing_musicgen.py_docs.md)

### `to_numpy`

Occurrences: 3

Context: ..._utils import ProcessorMixin from ...utils import to_numpy   class MusicgenProcessor(ProcessorMixin):     r"...

[View in documentation](processing_musicgen.py_docs.md)

### `typing`

Occurrences: 1

Context: ...Text/audio processor class for MusicGen """  from typing import Any  import numpy as np  from ...processin...

[View in documentation](processing_musicgen.py_docs.md)

