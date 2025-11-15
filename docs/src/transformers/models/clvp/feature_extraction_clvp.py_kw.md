# Keywords: feature_extraction_clvp.py

**File**: `src/transformers/models/clvp/feature_extraction_clvp.py`
**Keywords extracted**: 59

---

## Keyword Index

### `BatchFeature`

Occurrences: 3

Context: ...Extractor from ...feature_extraction_utils import BatchFeature from ...utils import TensorType, logging   logger...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `ClvpFeatureExtractor`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class ClvpFeatureExtractor(SequenceFeatureExtractor):     r"""     Construct...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. # # Licensed under the Apache License,...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `Optional`

Occurrences: 7

Context: ... extractor class for CLVP """  from typing import Optional, Union  import numpy as np  from ...audio_utils i...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 3

Context: ... from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeat...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...on_utils import BatchFeature from ...utils import TensorType, logging   logger = logging.get_logger(__name__) ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...rate != self.sampling_rate:                 raise ValueError(                     f"The model corresponding to...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...io in seconds. If `max_length` is not set during `__call__` then it will             automatically be set to...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...s = ["input_features", "attention_mask"]      def __init__(         self,         feature_size=80,         s...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `_np_extract_fbank_features`

Occurrences: 2

Context: ...,             mel_scale="htk",         )      def _np_extract_fbank_features(self, waveform: np.ndarray) -> np.ndarray:       ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `a_max`

Occurrences: 1

Context: ...  log_spec = np.log(np.clip(log_spec, a_min=1e-5, a_max=None))          if self.mel_norms is not None:   ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `a_min`

Occurrences: 1

Context: ...   )          log_spec = np.log(np.clip(log_spec, a_min=1e-5, a_max=None))          if self.mel_norms is ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ... """      model_input_names = ["input_features", "attention_mask"]      def __init__(         self,         featur...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...audio_utils import mel_filter_bank, spectrogram, window_funct...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `batched_speech`

Occurrences: 2

Context: ...aw_speech = [np.asarray([raw_speech]).T]          batched_speech = BatchFeature({"input_features": raw_speech})   ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `chunk_length`

Occurrences: 5

Context: ...to obtain the Mel Frequency coefficients.         chunk_length (`int`, *optional*, defaults to 30):             ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `convert_to_tensors`

Occurrences: 1

Context: ..."] = input_features          return padded_inputs.convert_to_tensors(return_tensors)   __all__ = ["ClvpFeatureExtracto...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `default_audio_length`

Occurrences: 7

Context: ...d be digitalized expressed in hertz (Hz).         default_audio_length (`int`, *optional*, defaults to 6):             T...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `extracts`

Occurrences: 1

Context: ...ormation regarding those methods.      This class extracts log-mel-spectrogram features from raw speech usin...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 2

Context: ...filter_bank, spectrogram, window_function from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_e...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nce_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeature from ...utils import TensorTy...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `feature_size`

Occurrences: 6

Context: ...rch's `torch.stft` equivalent.      Args:         feature_size (`int`, *optional*, defaults to 80):             ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `frame_length`

Occurrences: 1

Context: ... window_function(self.n_fft, "hann"),             frame_length=self.n_fft,             hop_length=self.hop_lengt...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ils import TensorType, logging   logger = logging.get_logger(__name__)   class ClvpFeatureExtractor(SequenceFe...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `having`

Occurrences: 1

Context: ...  `>= 7.5` (Volta), or on TPUs which benefit from having sequence lengths be a multiple of 128.           ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `hop_length`

Occurrences: 7

Context: ...ault_audio_length * `self.sampling_rate`.         hop_length (`int`, *optional*, defaults to 256):            ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `input_features`

Occurrences: 11

Context: ...ttention-mask)     """      model_input_names = ["input_features", "attention_mask"]      def __init__(         se...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ... audio is supported for input to {self}")         is_batched = is_batched_numpy or (             isinstance(ra...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `is_batched_numpy`

Occurrences: 3

Context: ...t might be hard to debug."             )          is_batched_numpy = isinstance(raw_speech, np.ndarray) and len(raw_...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `log_mel`

Occurrences: 1

Context: ...        mel_filters=self.mel_filters,             log_mel=None,         )          log_spec = np.log(np.cli...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `log_spec`

Occurrences: 6

Context: ..., if `mel_norms` is provided.         """         log_spec = spectrogram(             waveform,             ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `max_frequency`

Occurrences: 1

Context: ..._size,             min_frequency=0.0,             max_frequency=8000.0,             sampling_rate=sampling_rate, ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `max_length`

Occurrences: 11

Context: ...  The default length of raw audio in seconds. If `max_length` is not set during `__call__` then it will       ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `mel_filter_bank`

Occurrences: 2

Context: ...n  import numpy as np  from ...audio_utils import mel_filter_bank, spectrogram, window_function from ...feature_ext...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `mel_filters`

Occurrences: 3

Context: ...h         self.mel_norms = mel_norms         self.mel_filters = mel_filter_bank(             num_frequency_bins...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `mel_norms`

Occurrences: 8

Context: ...the audio. Should correspond to silences.         mel_norms (`list` of length `feature_size`, *optional*):   ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `mel_scale`

Occurrences: 1

Context: ...ling_rate,             norm="slaney",             mel_scale="htk",         )      def _np_extract_fbank_featu...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `min_frequency`

Occurrences: 1

Context: ...        num_mel_filters=feature_size,             min_frequency=0.0,             max_frequency=8000.0,           ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ... masks?](../glossary#attention-mask)     """      model_input_names = ["input_features", "attention_mask"]      def _...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `n_fft`

Occurrences: 7

Context: ...r or shorter audio             sequences.         n_fft (`int`, *optional*, defaults to 1024):           ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `n_samples`

Occurrences: 2

Context: ...    self.chunk_length = chunk_length         self.n_samples = chunk_length * sampling_rate         self.nb_ma...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `nb_max_frames`

Occurrences: 1

Context: ...mples = chunk_length * sampling_rate         self.nb_max_frames = self.n_samples // hop_length         self.sampl...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `num_frequency_bins`

Occurrences: 1

Context: ...  self.mel_filters = mel_filter_bank(             num_frequency_bins=1 + (n_fft // 2),             num_mel_filters=fea...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `num_mel_filters`

Occurrences: 1

Context: ... num_frequency_bins=1 + (n_fft // 2),             num_mel_filters=feature_size,             min_frequency=0.0,     ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `numpy`

Occurrences: 4

Context: ...P """  from typing import Optional, Union  import numpy as np  from ...audio_utils import mel_filter_bank...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 4

Context: ... = None,         truncation: bool = True,         pad_to_multiple_of: Optional[int] = None,         return_tensors: Op...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `padded_inputs`

Occurrences: 5

Context: ...te if max_length is None else max_length          padded_inputs = self.pad(             batched_speech,          ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `padding_value`

Occurrences: 5

Context: ...           Size of the Fourier transform.         padding_value (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `raw_speech`

Occurrences: 22

Context: ...log_spec      def __call__(         self,         raw_speech: Union[np.ndarray, list[float], list[np.ndarray],...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `return_attention_mask`

Occurrences: 8

Context: ...ograms along each             mel-filter.         return_attention_mask (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...pad_to_multiple_of: Optional[int] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `sampling_rate`

Occurrences: 22

Context: ...ture dimension of the extracted features.         sampling_rate (`int`, *optional*, defaults to 22050):          ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `typing`

Occurrences: 1

Context: ....  """ Feature extractor class for CLVP """  from typing import Optional, Union  import numpy as np  from ...

[View in documentation](feature_extraction_clvp.py_docs.md)

### `window_function`

Occurrences: 2

Context: ....audio_utils import mel_filter_bank, spectrogram, window_function from ...feature_extraction_sequence_utils import ...

[View in documentation](feature_extraction_clvp.py_docs.md)

