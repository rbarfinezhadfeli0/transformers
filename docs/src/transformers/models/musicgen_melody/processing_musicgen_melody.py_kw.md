# Keywords: processing_musicgen_melody.py

**File**: `src/transformers/models/musicgen_melody/processing_musicgen_melody.py`
**Keywords extracted**: 45

---

## Keyword Index

### `EncodecFeatureExtractor`

Occurrences: 2

Context: ...     """         Forwards the `audio` argument to EncodecFeatureExtractor's [`~EncodecFeatureExtractor.__call__`] and the `...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2024 Meta AI and The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `MusicGen`

Occurrences: 3

Context: ...r the License. """ Text/audio processor class for MusicGen Melody """  from typing import Any  import numpy ...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `MusicgenMelodyFeatureExtractor`

Occurrences: 3

Context: ...enProcessor`] offers all the functionalities of [`MusicgenMelodyFeatureExtractor`] and [`T5Tokenizer`]. See     [`~MusicgenProcess...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `MusicgenMelodyForConditionalGeneration`

Occurrences: 2

Context: ...   ```python         >>> from transformers import MusicgenMelodyForConditionalGeneration, MusicgenMelodyProcessor          >>> model = Mus...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `MusicgenMelodyProcessor`

Occurrences: 4

Context: ...uires   @requires(backends=("torchaudio",)) class MusicgenMelodyProcessor(ProcessorMixin):     r"""     Constructs a MusicG...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `MusicgenProcessor`

Occurrences: 6

Context: ...kenizer into a single processor     class.      [`MusicgenProcessor`] offers all the functionalities of [`MusicgenMel...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `PreTrainedTokenizer`

Occurrences: 1

Context: ...rds all its arguments to T5Tokenizer's         [`~PreTrainedTokenizer.batch_decode`]. Please refer to the docstring of ...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `ProcessorMixin`

Occurrences: 2

Context: ...port numpy as np  from ...processing_utils import ProcessorMixin from ...utils import to_numpy from ...utils.impor...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `__call__`

Occurrences: 5

Context: ...and [`T5Tokenizer`]. See     [`~MusicgenProcessor.__call__`] and [`~MusicgenProcessor.decode`] for more info...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...e tokenizer is a required input.     """      def __init__(self, feature_extractor, tokenizer):         supe...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `_decode_audio`

Occurrences: 3

Context: ...audio_values is not None:             return self._decode_audio(audio_values, attention_mask=attention_mask)     ...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `attention_mask`

Occurrences: 15

Context: ...MusicgenProcessor.batch_decode with padding_mask->attention_mask     def batch_decode(self, *args, **kwargs):     ...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `audio_samples`

Occurrences: 1

Context: ..._unconditional_inputs(num_samples=1)          >>> audio_samples = model.generate(**unconditional_inputs, max_new_...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `audio_values`

Occurrences: 14

Context: ... method for more information.         """         audio_values = kwargs.pop("audio", None)         attention_mas...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `batch_decode`

Occurrences: 4

Context: ...ls.musicgen.processing_musicgen.MusicgenProcessor.batch_decode with padding_mask->attention_mask     def batch_d...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `constant_values`

Occurrences: 1

Context: ...tion_mask, ((0, 0), (0, difference)), "constant", constant_values=padding_value)          audio_values = audio_valu...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `feature_extractor`

Occurrences: 5

Context: ...decode`] for more information.      Args:         feature_extractor (`MusicgenMelodyFeatureExtractor`):             A...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `from_pretrained`

Occurrences: 2

Context: ...>> model = MusicgenMelodyForConditionalGeneration.from_pretrained("facebook/musicgen-melody")          >>> # get th...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `get_decoder_prompt_ids`

Occurrences: 3

Context: ...ls.musicgen.processing_musicgen.MusicgenProcessor.get_decoder_prompt_ids     def get_decoder_prompt_ids(self, task=None, l...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `get_unconditional_inputs`

Occurrences: 2

Context: ...annels, -1)          return audio_values      def get_unconditional_inputs(self, num_samples=1, return_tensors="pt"):       ...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...Mixin from ...utils import to_numpy from ...utils.import_utils import requires   @requires(backends=("torchaudio...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `max_new_tokens`

Occurrences: 1

Context: ..._samples = model.generate(**unconditional_inputs, max_new_tokens=256)         ```"""         inputs = self.tokeniz...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `no_timestamps`

Occurrences: 3

Context: ...ecoder_prompt_ids(self, task=None, language=None, no_timestamps=True):         return self.tokenizer.get_decoder_...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `num_samples`

Occurrences: 4

Context: ...io_values      def get_unconditional_inputs(self, num_samples=1, return_tensors="pt"):         """         Help...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `numpy`

Occurrences: 2

Context: ...sicGen Melody """  from typing import Any  import numpy as np  from ...processing_utils import ProcessorM...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `padding_mask`

Occurrences: 2

Context: ...sing_musicgen.MusicgenProcessor.batch_decode with padding_mask->attention_mask     def batch_decode(self, *args,...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `padding_value`

Occurrences: 4

Context: ...ence = seq_len - attention_mask.shape[-1]         padding_value = 1 - self.feature_extractor.padding_value       ...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `processing_musicgen`

Occurrences: 3

Context: ...)      # Copied from transformers.models.musicgen.processing_musicgen.MusicgenProcessor.get_decoder_prompt_ids     def ...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `processing_utils`

Occurrences: 1

Context: ...om typing import Any  import numpy as np  from ...processing_utils import ProcessorMixin from ...utils import to_num...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `requires`

Occurrences: 2

Context: ...import to_numpy from ...utils.import_utils import requires   @requires(backends=("torchaudio",)) class Music...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `return_attention_mask`

Occurrences: 1

Context: ...""] * num_samples, return_tensors=return_tensors, return_attention_mask=True)         inputs["attention_mask"][:] = 0    ...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...def get_unconditional_inputs(self, num_samples=1, return_tensors="pt"):         """         Helper function to get...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `seq_len`

Occurrences: 2

Context: ...s = to_numpy(audio_values)         bsz, channels, seq_len = audio_values.shape          if attention_mask i...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `sliced_audio`

Occurrences: 2

Context: ...tolist()         for i in range(bsz):             sliced_audio = np.asarray(audio_values[i])[                 at...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `to_numpy`

Occurrences: 3

Context: ..._utils import ProcessorMixin from ...utils import to_numpy from ...utils.import_utils import requires   @req...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `transformers`

Occurrences: 4

Context: ...(feature_extractor, tokenizer)      # Copied from transformers.models.musicgen.processing_musicgen.MusicgenProce...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `transformers.models.musicgen.processing_musicgen.MusicgenProcessor._decode_audio`

Occurrences: 1

Context: ....batch_decode(*args, **kwargs)      # Copied from transformers.models.musicgen.processing_musicgen.MusicgenProcessor._decode_audio with padding_mask->attention_mask     def _decode...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `transformers.models.musicgen.processing_musicgen.MusicgenProcessor.batch_decode`

Occurrences: 1

Context: ...er().__call__(*args, **kwargs)      # Copied from transformers.models.musicgen.processing_musicgen.MusicgenProcessor.batch_decode with padding_mask->attention_mask     def batch_d...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `transformers.models.musicgen.processing_musicgen.MusicgenProcessor.get_decoder_prompt_ids`

Occurrences: 1

Context: ...(feature_extractor, tokenizer)      # Copied from transformers.models.musicgen.processing_musicgen.MusicgenProcessor.get_decoder_prompt_ids     def get_decoder_prompt_ids(self, task=None, l...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `typing`

Occurrences: 1

Context: ...dio processor class for MusicGen Melody """  from typing import Any  import numpy as np  from ...processin...

[View in documentation](processing_musicgen_melody.py_docs.md)

### `unconditional_inputs`

Occurrences: 2

Context: ...retrained("facebook/musicgen-melody")         >>> unconditional_inputs = processor.get_unconditional_inputs(num_samples=...

[View in documentation](processing_musicgen_melody.py_docs.md)

