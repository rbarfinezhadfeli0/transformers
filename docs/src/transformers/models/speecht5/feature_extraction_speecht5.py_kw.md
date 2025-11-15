# Keywords: feature_extraction_speecht5.py

**File**: `src/transformers/models/speecht5/feature_extraction_speecht5.py`
**Keywords extracted**: 80

---

## Keyword Index

### `BatchFeature`

Occurrences: 5

Context: ...Extractor from ...feature_extraction_utils import BatchFeature from ...utils import PaddingStrategy, TensorType,...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `FutureWarning`

Occurrences: 2

Context: ... version 4.30.0 of Transformers",                 FutureWarning,             )         if reduction_factor != 2.0...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# coding=utf-8 # Copyright 2023 The HuggingFace Inc. team. All rights reserved. # # Licensed unde...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `PaddingStrategy`

Occurrences: 5

Context: ...on_utils import BatchFeature from ...utils import PaddingStrategy, TensorType, logging   logger = logging.get_logge...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.Tensor` objects.                 - `'np'`:...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 3

Context: ... from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeat...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `SpeechT5FeatureExtractor`

Occurrences: 3

Context: ...g   logger = logging.get_logger(__name__)   class SpeechT5FeatureExtractor(SequenceFeatureExtractor):     r"""     Construct...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `TensorType`

Occurrences: 4

Context: ...atchFeature from ...utils import PaddingStrategy, TensorType, logging   logger = logging.get_logger(__name__) ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ... None and audio_target is None:             raise ValueError("You must provide either `audio` or `audio_target...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `__call__`

Occurrences: 2

Context: ...       Whether or not [`~SpeechT5FeatureExtractor.__call__`] should return `attention_mask`.     """      mo...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...mes = ["input_values", "attention_mask"]      def __init__(         self,         feature_size: int = 1,    ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `_extract_mel_features`

Occurrences: 2

Context: ...ues]          return normed_input_values      def _extract_mel_features(         self,         one_waveform: np.ndarray, ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `_process_audio`

Occurrences: 3

Context: ...  if audio is not None:             inputs = self._process_audio(                 audio,                 False,   ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `attention_mask`

Occurrences: 18

Context: ...peechT5FeatureExtractor.__call__`] should return `attention_mask`.     """      model_input_names = ["input_values...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `audio_target`

Occurrences: 8

Context: ...[np.ndarray], list[list[float]]]] = None,         audio_target: Optional[Union[np.ndarray, list[float], list[np....

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ...Any, Optional, Union  import numpy as np  from ...audio_utils import mel_filter_bank, optimal_fft_length, spect...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `convert_to_tensors`

Occurrences: 1

Context: ...t None:             padded_inputs = padded_inputs.convert_to_tensors(return_tensors)          return padded_inputs    ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `decoder_attention_mask`

Occurrences: 4

Context: ...] = inputs_target["input_values"]                 decoder_attention_mask = inputs_target.get("attention_mask")            ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `do_normalize`

Occurrences: 5

Context: ... that is used to fill the padding values.         do_normalize (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `encoded_inputs`

Occurrences: 3

Context: ...res(waveform) for waveform in speech]             encoded_inputs = BatchFeature({"input_values": features})       ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 2

Context: ..._fft_length, spectrogram, window_function from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_e...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nce_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeature from ...utils import PaddingS...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...on mask according                 to the specific feature_extractor's default.                  [What are attention m...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `feature_size`

Occurrences: 7

Context: ...ation regarding those methods.      Args:         feature_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `feature_size_hack`

Occurrences: 2

Context: ... to make pad() work on spectrogram inputs         feature_size_hack = self.feature_size          # convert into corre...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `fft_length`

Occurrences: 1

Context: ...       hop_length=self.sample_stride,             fft_length=self.n_fft,             mel_filters=self.mel_filt...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `frame_length`

Occurrences: 1

Context: ...form,             window=self.window,             frame_length=self.sample_size,             hop_length=self.sam...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `frame_signal_scale`

Occurrences: 6

Context: ... be accessible via `torch.{win_function}`         frame_signal_scale (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...gStrategy, TensorType, logging   logger = logging.get_logger(__name__)   class SpeechT5FeatureExtractor(Sequen...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `hann_window`

Occurrences: 2

Context: ...   win_function (`str`, *optional*, defaults to `"hann_window"`):             Name for the window function used...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `having`

Occurrences: 1

Context: ...  `>= 7.5` (Volta), or on TPUs which benefit from having sequence lengths be a multiple of 128.           ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `hop_length`

Occurrences: 6

Context: ...ns in the extracted spectrogram features.         hop_length (`int`, *optional*, defaults to 16):             ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `input_values`

Occurrences: 23

Context: ...tention_mask`.     """      model_input_names = ["input_values", "attention_mask"]      def __init__(         se...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `inputs_target`

Occurrences: 4

Context: ...         if audio_target is not None:             inputs_target = self._process_audio(                 audio_targ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ... audio is supported for input to {self}")         is_batched = is_batched_numpy or (             isinstance(sp...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `is_batched_numpy`

Occurrences: 3

Context: ...         **kwargs,     ) -> BatchFeature:         is_batched_numpy = isinstance(speech, np.ndarray) and len(speech.s...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `is_target`

Occurrences: 3

Context: ...t], list[np.ndarray], list[list[float]]],         is_target: bool = False,         padding: Union[bool, str, ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `log_mel`

Occurrences: 1

Context: ...            mel_floor=self.mel_floor,             log_mel="log10",         )         return log_mel_spec.T ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `log_mel_spec`

Occurrences: 2

Context: ...e waveform array (unbatched).         """         log_mel_spec = spectrogram(             one_waveform,         ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `max_frequency`

Occurrences: 1

Context: ...             min_frequency=self.fmin,             max_frequency=self.fmax,             sampling_rate=self.samplin...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `max_length`

Occurrences: 13

Context: ...nion[bool, str, PaddingStrategy] = False,         max_length: Optional[int] = None,         truncation: bool =...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `mel_filter_bank`

Occurrences: 2

Context: ...n  import numpy as np  from ...audio_utils import mel_filter_bank, optimal_fft_length, spectrogram, window_function...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `mel_filters`

Occurrences: 4

Context: ...e=self.win_function, periodic=True)          self.mel_filters = mel_filter_bank(             num_frequency_bins...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `mel_floor`

Occurrences: 6

Context: ...             Maximum mel frequency in Hz.         mel_floor (`float`, *optional*, defaults to 1e-10):        ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `mel_scale`

Occurrences: 1

Context: ...ling_rate,             norm="slaney",             mel_scale="slaney",         )          if frame_signal_scal...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `min_frequency`

Occurrences: 1

Context: ...   num_mel_filters=self.num_mel_bins,             min_frequency=self.fmin,             max_frequency=self.fmax,  ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...__`] should return `attention_mask`.     """      model_input_names = ["input_values", "attention_mask"]      def __i...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `n_fft`

Occurrences: 4

Context: ...= hop_length * sampling_rate // 1000         self.n_fft = optimal_fft_length(self.sample_size)         se...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `n_freqs`

Occurrences: 3

Context: ...optimal_fft_length(self.sample_size)         self.n_freqs = (self.n_fft // 2) + 1          self.window = wi...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `normed_input_values`

Occurrences: 4

Context: ... = np.array(attention_mask, np.int32)             normed_input_values = []              for vector, length in zip(input...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `normed_slice`

Occurrences: 4

Context: ..._values, attention_mask.sum(-1)):                 normed_slice = (vector - vector[:length].mean()) / np.sqrt(vec...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `num_frequency_bins`

Occurrences: 1

Context: ...  self.mel_filters = mel_filter_bank(             num_frequency_bins=self.n_freqs,             num_mel_filters=self.nu...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `num_mel_bins`

Occurrences: 6

Context: ... improve the performance for some models.         num_mel_bins (`int`, *optional*, defaults to 80):             ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `num_mel_filters`

Occurrences: 1

Context: ...     num_frequency_bins=self.n_freqs,             num_mel_filters=self.num_mel_bins,             min_frequency=self...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `numpy`

Occurrences: 5

Context: ...s from typing import Any, Optional, Union  import numpy as np  from ...audio_utils import mel_filter_bank...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `one_waveform`

Occurrences: 2

Context: ... def _extract_mel_features(         self,         one_waveform: np.ndarray,     ) -> np.ndarray:         """    ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `optimal_fft_length`

Occurrences: 2

Context: ...s np  from ...audio_utils import mel_filter_bank, optimal_fft_length, spectrogram, window_function from ...feature_ext...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 7

Context: ...= None,         truncation: bool = False,         pad_to_multiple_of: Optional[int] = None,         return_attention_m...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `padded_inputs`

Occurrences: 12

Context: ...= BatchFeature({"input_values": speech})          padded_inputs = self.pad(             encoded_inputs,          ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `padding_value`

Occurrences: 8

Context: ...d be digitalized expressed in hertz (Hz).         padding_value (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `reduction_factor`

Occurrences: 6

Context: ...    Minimum value of mel frequency banks.         reduction_factor (`int`, *optional*, defaults to 2):             S...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `return_attention_mask`

Occurrences: 11

Context: ...tion factor. This argument is deprecated.         return_attention_mask (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `return_tensors`

Occurrences: 7

Context: ...rn_attention_mask: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `sample_size`

Occurrences: 5

Context: ...reduction_factor = reduction_factor          self.sample_size = win_length * sampling_rate // 1000         self...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `sample_stride`

Occurrences: 3

Context: ...= win_length * sampling_rate // 1000         self.sample_stride = hop_length * sampling_rate // 1000         self...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `sampling_rate`

Occurrences: 18

Context: ...ture dimension of the extracted features.         sampling_rate (`int`, *optional*, defaults to 16000):          ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ...n_tensors)          return padded_inputs      def to_dict(self) -> dict[str, Any]:         output = super()...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `transformers.models.wav2vec2.feature_extraction_wav2vec2.Wav2Vec2FeatureExtractor.zero_mean_unit_var_norm`

Occurrences: 1

Context: ...           )      @staticmethod     # Copied from transformers.models.wav2vec2.feature_extraction_wav2vec2.Wav2Vec2FeatureExtractor.zero_mean_unit_var_norm     def zero_mean_unit_var_norm(         input_va...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `typing`

Occurrences: 1

Context: ...ctor class for SpeechT5."""  import warnings from typing import Any, Optional, Union  import numpy as np  ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `warnings`

Occurrences: 3

Context: ..."Feature extractor class for SpeechT5."""  import warnings from typing import Any, Optional, Union  import n...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `win_function`

Occurrences: 6

Context: ...64):             Number of ms per window.         win_function (`str`, *optional*, defaults to `"hann_window"`):...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `win_length`

Occurrences: 5

Context: ...se referred to as "shift" in many papers.         win_length (`int`, *optional*, defaults to 64):             ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `window_function`

Occurrences: 2

Context: ...mel_filter_bank, optimal_fft_length, spectrogram, window_function from ...feature_extraction_sequence_utils import ...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `window_length`

Occurrences: 1

Context: ... // 2) + 1          self.window = window_function(window_length=self.sample_size, name=self.win_function, periodi...

[View in documentation](feature_extraction_speecht5.py_docs.md)

### `zero_mean_unit_var_norm`

Occurrences: 3

Context: ...ture_extraction_wav2vec2.Wav2Vec2FeatureExtractor.zero_mean_unit_var_norm     def zero_mean_unit_var_norm(         input_va...

[View in documentation](feature_extraction_speecht5.py_docs.md)

