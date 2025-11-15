# Keywords: feature_extraction_tvlt.py

**File**: `src/transformers/models/deprecated/tvlt/feature_extraction_tvlt.py`
**Keywords extracted**: 64

---

## Keyword Index

### `BatchFeature`

Occurrences: 6

Context: ...from ....feature_extraction_sequence_utils import BatchFeature, SequenceFeatureExtractor from ....utils import T...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `FeatureExtractionMixin`

Occurrences: 1

Context: ...odel.      This feature extractor inherits from [`FeatureExtractionMixin`] which contains most of the main methods. Users ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `Optional`

Occurrences: 4

Context: ...VLT."""  from math import ceil from typing import Optional, Union  import numpy as np  from ....audio_utils ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...able values are:                 - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 2

Context: ...re_extraction_sequence_utils import BatchFeature, SequenceFeatureExtractor from ....utils import TensorType, logging   logge...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...e, SequenceFeatureExtractor from ....utils import TensorType, logging   logger = logging.get_logger(__name__) ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `TvltFeatureExtractor`

Occurrences: 2

Context: ...g   logger = logging.get_logger(__name__)   class TvltFeatureExtractor(SequenceFeatureExtractor):     r"""     Construct...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `TvltTransformer`

Occurrences: 1

Context: ...mask)                  <Tip>                  For TvltTransformer models, `attention_mask` should always be passed ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...rate != self.sampling_rate:                 raise ValueError(                     "This feature extractor is s...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...-2.0, 0.0) + 1.0         return log_spec      def __call__(         self,         raw_speech: Union[np.ndarr...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...t_names = ["audio_values", "audio_mask"]      def __init__(         self,         spectrogram_length=2048,  ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `_np_extract_fbank_features`

Occurrences: 2

Context: ...         mel_scale="slaney",         ).T      def _np_extract_fbank_features(self, waveform: np.ndarray) -> np.ndarray:       ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `attention_mask`

Occurrences: 1

Context: ...ip>                  For TvltTransformer models, `attention_mask` should always be passed for batched inference, t...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `audio_features`

Occurrences: 9

Context: ...g mel spectrograms, truncate by time axis         audio_features = [             self._np_extract_fbank_features(w...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `audio_mask`

Occurrences: 7

Context: ...   """      model_input_names = ["audio_values", "audio_mask"]      def __init__(         self,         spectr...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ...ort Optional, Union  import numpy as np  from ....audio_utils import mel_filter_bank, spectrogram, window_funct...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `audio_values`

Occurrences: 4

Context: ...d to silences.     """      model_input_names = ["audio_values", "audio_mask"]      def __init__(         self, ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...* -- Audio values to be fed to a model, of shape (batch_size, num_channels, height,               width).     ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `ceil`

Occurrences: 4

Context: ...re extractor class for TVLT."""  from math import ceil from typing import Optional, Union  import numpy ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `db_range`

Occurrences: 1

Context: ..._filters.T,             log_mel="dB",             db_range=80.0,         )         log_spec = log_spec[:, :-...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `encoded_inputs`

Occurrences: 2

Context: ... {"audio_values": padded_audio_features}          encoded_inputs = BatchFeature(data=data, tensor_type=return_tens...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 1

Context: ...ilter_bank, spectrogram, window_function from ....feature_extraction_sequence_utils import BatchFeature, SequenceFeatureExtractor fro...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...on mask according                 to the specific feature_extractor's default. [What are attention masks?](../glossar...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `feature_size`

Occurrences: 7

Context: ... The patch size of audio patch embedding.         feature_size (`int`, *optional*, defaults to 128):            ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `frame_length`

Occurrences: 1

Context: ... window_function(self.n_fft, "hann"),             frame_length=self.n_fft,             hop_length=self.hop_lengt...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `freq_len`

Occurrences: 5

Context: ...        self.patch_size = patch_size         self.freq_len = feature_size // self.patch_size[1]         self...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...ils import TensorType, logging   logger = logging.get_logger(__name__)   class TvltFeatureExtractor(SequenceFe...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `hop_length`

Occurrences: 3

Context: ...h_size[1]         self.n_fft = n_fft         self.hop_length = sampling_rate // hop_length_to_sampling_rate   ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `hop_length_to_sampling_rate`

Occurrences: 3

Context: ...d be digitalized expressed in Hertz (Hz).         hop_length_to_sampling_rate (`int`, *optional*, defaults to 86):             ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ... audio is supported for input to {self}")         is_batched = is_batched_numpy or (             isinstance(ra...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `is_batched_numpy`

Occurrences: 3

Context: ...t might be hard to debug."             )          is_batched_numpy = isinstance(raw_speech, np.ndarray) and len(raw_...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `log_mel`

Occurrences: 1

Context: ...      mel_filters=self.mel_filters.T,             log_mel="dB",             db_range=80.0,         )       ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `log_spec`

Occurrences: 8

Context: ...entation with 1e-5 tolerance.         """         log_spec = spectrogram(             waveform,             ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `mask_audio`

Occurrences: 2

Context: ...] = None,         resample: bool = False,         mask_audio: bool = False,         **kwargs,     ) -> BatchFe...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `math`

Occurrences: 1

Context: ...se. """Feature extractor class for TVLT."""  from math import ceil from typing import Optional, Union  i...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `max_frequency`

Occurrences: 1

Context: ..._size,             min_frequency=0.0,             max_frequency=22050.0,             sampling_rate=sampling_rate,...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `max_patch_len`

Occurrences: 3

Context: ...s]          # Create audio attention mask         max_patch_len = max(             ceil(feature.shape[0] / self.p...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `max_time_len`

Occurrences: 2

Context: ...# convert into correct format for padding         max_time_len = max_patch_len // self.freq_len * self.patch_siz...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `mel_filter_bank`

Occurrences: 2

Context: ...  import numpy as np  from ....audio_utils import mel_filter_bank, spectrogram, window_function from ....feature_ex...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `mel_filters`

Occurrences: 3

Context: ...  self.padding_value = padding_value         self.mel_filters = mel_filter_bank(             num_frequency_bins...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `mel_scale`

Occurrences: 1

Context: ...ling_rate,             norm="slaney",             mel_scale="slaney",         ).T      def _np_extract_fbank_...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `min_frequency`

Occurrences: 1

Context: ...        num_mel_filters=feature_size,             min_frequency=0.0,             max_frequency=22050.0,          ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...udio. Should correspond to silences.     """      model_input_names = ["audio_values", "audio_mask"]      def __init_...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `n_fft`

Occurrences: 7

Context: ... hop length is 512, with 44100 / 512 = 86         n_fft (`int`, *optional*, defaults to 2048):           ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `num_audio_patches`

Occurrences: 1

Context: ...masks to be fed to a model, of shape (batch_size, num_audio_patches).         """          if sampling_rate is not No...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `num_channels`

Occurrences: 5

Context: ...he time length of each audio spectrogram.         num_channels (`int` *optional*, defaults to 1):             Nu...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `num_frequency_bins`

Occurrences: 1

Context: ...  self.mel_filters = mel_filter_bank(             num_frequency_bins=1 + n_fft // 2,             num_mel_filters=featu...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `num_mel_filters`

Occurrences: 1

Context: ...   num_frequency_bins=1 + n_fft // 2,             num_mel_filters=feature_size,             min_frequency=0.0,     ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `numpy`

Occurrences: 3

Context: ...t ceil from typing import Optional, Union  import numpy as np  from ....audio_utils import mel_filter_ban...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `padded_audio_features`

Occurrences: 6

Context: ...e[0]  # The maximum audio size in a batch         padded_audio_features = np.ones([len(audio_features), 1, max_time_len, ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `padding_value`

Occurrences: 7

Context: ...           Size of the Fourier transform.         padding_value (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `patch_size`

Occurrences: 9

Context: ...1):             Number of audio channels.         patch_size (`list[int]` *optional*, defaults to `[16, 16]`):...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `raw_speech`

Occurrences: 21

Context: ...log_spec      def __call__(         self,         raw_speech: Union[np.ndarray, list[float], list[np.ndarray],...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `return_attention_mask`

Occurrences: 4

Context: ... Optional[Union[str, TensorType]] = None,         return_attention_mask: Optional[bool] = True,         sampling_rate: Op...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ...t], list[np.ndarray], list[list[float]]],         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `sampling_rate`

Occurrences: 19

Context: ...he frequency length of audio spectrogram.         sampling_rate (`int`, *optional*, defaults to 44100):          ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `spectrogram_length`

Occurrences: 5

Context: ...ation regarding those methods.      Args:         spectrogram_length (`dict[str, int]` *optional*, defaults to 2048): ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...         encoded_inputs = BatchFeature(data=data, tensor_type=return_tensors)         return encoded_inputs   _...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `typing`

Occurrences: 1

Context: ...or class for TVLT."""  from math import ceil from typing import Optional, Union  import numpy as np  from ...

[View in documentation](feature_extraction_tvlt.py_docs.md)

### `window_function`

Occurrences: 2

Context: ....audio_utils import mel_filter_bank, spectrogram, window_function from ....feature_extraction_sequence_utils import...

[View in documentation](feature_extraction_tvlt.py_docs.md)

