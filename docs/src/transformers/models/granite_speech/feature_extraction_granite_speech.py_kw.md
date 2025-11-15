# Keywords: feature_extraction_granite_speech.py

**File**: `src/transformers/models/granite_speech/feature_extraction_granite_speech.py`
**Keywords extracted**: 63

---

## Keyword Index

### `AudioInput`

Occurrences: 4

Context: ...ctionMixin from ...tokenization_utils_base import AudioInput from ...utils import is_torch_available, is_torch...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `BatchFeature`

Occurrences: 3

Context: ...py as np  from ...feature_extraction_utils import BatchFeature, FeatureExtractionMixin from ...tokenization_util...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `FeatureExtractionMixin`

Occurrences: 2

Context: ... ...feature_extraction_utils import BatchFeature, FeatureExtractionMixin from ...tokenization_utils_base import AudioInput...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `GraniteSpeechFeatureExtractor`

Occurrences: 2

Context: ...haudio_available():     import torchaudio   class GraniteSpeechFeatureExtractor(FeatureExtractionMixin):     model_input_names = ...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2025 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `MelSpectrogram`

Occurrences: 1

Context: ...         self.mel_filters = torchaudio.transforms.MelSpectrogram(**self.melspec_kwargs)         self.projector_win...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `Optional`

Occurrences: 2

Context: ...ollections.abc import Sequence from typing import Optional  import numpy as np  from ...feature_extraction_u...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...es_backends(self, ["torch"])          # Coerce to PyTorch tensors if we have numpy arrays, since         # ...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `Sequence`

Occurrences: 9

Context: ...eech."""  import math from collections.abc import Sequence from typing import Optional  import numpy as np  ...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ...            return audios, lengths          raise TypeError("Invalid audio provided. Audio should be a one or...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ....is_floating_point(audios):                 raise ValueError("Invalid audio provided. Audio should be a floati...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...nsample_rate = projector_downsample_rate      def __call__(         self,         audios: AudioInput,       ...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...  model_input_names = ["input_features"]      def __init__(         self,         sampling_rate: int = 16000...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `_extract_mel_spectrograms`

Occurrences: 2

Context: ...s)         speech_inputs["input_features"] = self._extract_mel_spectrograms(             batched_audio,             device=de...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `_get_audios_and_audio_lengths`

Occurrences: 2

Context: ... = {}         batched_audio, audio_lengths = self._get_audios_and_audio_lengths(audios)         speech_inputs["input_features"] =...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `_get_num_audio_features`

Occurrences: 2

Context: ...evice,         )         audio_embed_sizes = self._get_num_audio_features(audio_lengths)         speech_inputs["audio_embed...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `audio_embed_sizes`

Occurrences: 5

Context: ...dio,             device=device,         )         audio_embed_sizes = self._get_num_audio_features(audio_lengths)    ...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `audio_lengths`

Occurrences: 5

Context: ...        speech_inputs = {}         batched_audio, audio_lengths = self._get_audios_and_audio_lengths(audios)     ...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `batch_first`

Occurrences: 1

Context: ... audios = torch.nn.utils.rnn.pad_sequence(audios, batch_first=True, padding_value=0.0)             return audio...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `batched_audio`

Occurrences: 2

Context: ...torchaudio"])          speech_inputs = {}         batched_audio, audio_lengths = self._get_audios_and_audio_lengt...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...or class for Granite Speech."""  import math from collections.abc import Sequence from typing import Optional  impo...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `effective_window_size`

Occurrences: 2

Context: ...ength = self.melspec_kwargs["hop_length"]         effective_window_size = self.projector_window_size // self.projector_do...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `encoder_length`

Occurrences: 2

Context: ... encoder frame takes two mel features             encoder_length = mel_length // 2             nblocks = math.ceil...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...ping import Optional  import numpy as np  from ...feature_extraction_utils import BatchFeature, FeatureExtractionMixin from ...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `from_numpy`

Occurrences: 2

Context: ...e(audios, np.ndarray):             audios = torch.from_numpy(audios)         elif isinstance(audios, Sequence)...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...utils import requires_backends   logger = logging.get_logger(__name__)  if is_torch_available():     import to...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `hop_length`

Occurrences: 6

Context: ...int = 512,         win_length: int = 400,         hop_length: int = 160,         n_mels: int = 80,         pro...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `import_utils`

Occurrences: 1

Context: ...e, is_torchaudio_available, logging from ...utils.import_utils import requires_backends   logger = logging.get_l...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `input_feature_mask`

Occurrences: 1

Context: ...     # and qwen2audio and refactor this to ensure input_feature_mask         # has the same dimensionality as input_fe...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `input_features`

Occurrences: 4

Context: ...eatureExtractionMixin):     model_input_names = ["input_features"]      def __init__(         self,         sampli...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `input_features_mask`

Occurrences: 3

Context: ...sizes         # TODO (@alex-jw-brooks): Currently input_features_mask is not         # a great name, because input_feat...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `is_floating_point`

Occurrences: 2

Context: ...os = audios.unsqueeze(0)             if not torch.is_floating_point(audios):                 raise ValueError("Invali...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `is_torch_available`

Occurrences: 2

Context: ...utils_base import AudioInput from ...utils import is_torch_available, is_torchaudio_available, logging from ...utils.i...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `is_torchaudio_available`

Occurrences: 2

Context: ...dioInput from ...utils import is_torch_available, is_torchaudio_available, logging from ...utils.import_utils import requir...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `math`

Occurrences: 2

Context: ...re extractor class for Granite Speech."""  import math from collections.abc import Sequence from typing ...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `mel_filters`

Occurrences: 3

Context: ...uires_backends(self, ["torchaudio"])         self.mel_filters = torchaudio.transforms.MelSpectrogram(**self.mel...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `mel_length`

Occurrences: 2

Context: ...    # mel sequence length computation             mel_length = raw_length // hop_length + 1             # enco...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `melspec_kwargs`

Occurrences: 3

Context: ...  self.sampling_rate = sampling_rate         self.melspec_kwargs = {             "sample_rate": sampling_rate,    ...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...eechFeatureExtractor(FeatureExtractionMixin):     model_input_names = ["input_features"]      def __init__(         s...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `n_fft`

Occurrences: 3

Context: ...self,         sampling_rate: int = 16000,         n_fft: int = 512,         win_length: int = 400,       ...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `n_mels`

Occurrences: 3

Context: ...int = 400,         hop_length: int = 160,         n_mels: int = 80,         projector_window_size: int = 1...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `no_grad`

Occurrences: 1

Context: ...          bsz = audio.shape[0]         with torch.no_grad():             # Compute mel features            ...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...port Sequence from typing import Optional  import numpy as np  from ...feature_extraction_utils import Ba...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `pad_sequence`

Occurrences: 1

Context: ...n audios]             audios = torch.nn.utils.rnn.pad_sequence(audios, batch_first=True, padding_value=0.0)     ...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `padding_value`

Occurrences: 1

Context: ....utils.rnn.pad_sequence(audios, batch_first=True, padding_value=0.0)             return audios, lengths          ...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `projector_downsample_rate`

Occurrences: 4

Context: ...         projector_window_size: int = 15,         projector_downsample_rate: int = 5,         **kwargs,     ):         super(...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `projector_length`

Occurrences: 2

Context: ...            # projector output length             projector_length = nblocks * effective_window_size             pro...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `projector_lengths`

Occurrences: 3

Context: ...w_size // self.projector_downsample_rate          projector_lengths = []         for raw_length in audio_lengths:    ...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `projector_window_size`

Occurrences: 5

Context: ...gth: int = 160,         n_mels: int = 80,         projector_window_size: int = 15,         projector_downsample_rate: int...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `raw_length`

Occurrences: 2

Context: ..._rate          projector_lengths = []         for raw_length in audio_lengths:             # mel sequence leng...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `requires_backends`

Occurrences: 5

Context: ...ilable, logging from ...utils.import_utils import requires_backends   logger = logging.get_logger(__name__)  if is_to...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `sample_rate`

Occurrences: 1

Context: ...rate         self.melspec_kwargs = {             "sample_rate": sampling_rate,             "n_fft": n_fft,     ...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `sampling_rate`

Occurrences: 4

Context: ...atures"]      def __init__(         self,         sampling_rate: int = 16000,         n_fft: int = 512,         w...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `speech_inputs`

Occurrences: 5

Context: ... requires_backends(self, ["torchaudio"])          speech_inputs = {}         batched_audio, audio_lengths = self....

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `tokenization_utils_base`

Occurrences: 1

Context: ...port BatchFeature, FeatureExtractionMixin from ...tokenization_utils_base import AudioInput from ...utils import is_torch_a...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `torch`

Occurrences: 19

Context: ...er(__name__)  if is_torch_available():     import torch  if is_torchaudio_available():     import torchau...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `torchaudio`

Occurrences: 6

Context: ...t torch  if is_torchaudio_available():     import torchaudio   class GraniteSpeechFeatureExtractor(FeatureExtr...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Sequence from typing import Optional  import numpy as np  from ...feat...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

### `win_length`

Occurrences: 3

Context: ...e: int = 16000,         n_fft: int = 512,         win_length: int = 400,         hop_length: int = 160,       ...

[View in documentation](feature_extraction_granite_speech.py_docs.md)

