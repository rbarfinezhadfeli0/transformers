# Keywords: feature_extraction_univnet.py

**File**: `src/transformers/models/univnet/feature_extraction_univnet.py`
**Keywords extracted**: 104

---

## Keyword Index

### `BatchFeature`

Occurrences: 3

Context: ...Extractor from ...feature_extraction_utils import BatchFeature from ...utils import PaddingStrategy, TensorType,...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `FloatTensor`

Occurrences: 2

Context: ...ing.          Args:             waveforms (`torch.FloatTensor` of shape `(batch_size, sequence_length)`):      ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Team. All rights reserved. # # Licensed under the...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `PaddingStrategy`

Occurrences: 3

Context: ...on_utils import BatchFeature from ...utils import PaddingStrategy, TensorType, logging   logger = logging.get_logge...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...ble values are:                  - `'pt'`: Return PyTorch `torch.np.array` objects.                 - `'np'...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 3

Context: ... from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeat...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `TacoTron`

Occurrences: 1

Context: ...TFT). The     STFT implementation follows that of TacoTron 2 and Hifi-GAN.      This feature extractor inher...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...atchFeature from ...utils import PaddingStrategy, TensorType, logging   logger = logging.get_logger(__name__) ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `UnivNet`

Occurrences: 2

Context: ...uenceFeatureExtractor):     r"""     Constructs a UnivNet feature extractor.      This class extracts log-m...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `UnivNetFeatureExtractor`

Occurrences: 5

Context: ...g   logger = logging.get_logger(__name__)   class UnivNetFeatureExtractor(SequenceFeatureExtractor):     r"""     Construct...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `UnivNetGan`

Occurrences: 1

Context: ... the                 `model_in_channels` of the [`UnivNetGan`] model. If not set, this will default to        ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `UnivNetModel`

Occurrences: 8

Context: ...under the License. """Feature extractor class for UnivNetModel."""  from typing import Any, Optional, Union  imp...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `ValueError`

Occurrences: 2

Context: ...rate != self.sampling_rate:                 raise ValueError(                     f"The model corresponding to...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `__call__`

Occurrences: 4

Context: ...argument to             [`UnivNetFeatureExtractor.__call__`]. Should correspond to audio silence. The `pad_e...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `__init__`

Occurrences: 2

Context: ...ures", "noise_sequence", "padding_mask"]      def __init__(         self,         feature_size: int = 1,    ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `a_max`

Occurrences: 1

Context: ...mel_spectrogram, a_min=self.compression_clip_val, a_max=None) * self.compression_factor         )        ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `a_min`

Occurrences: 1

Context: ...am = np.log(             np.clip(mel_spectrogram, a_min=self.compression_clip_val, a_max=None) * self.com...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `amplitude_spectrogram`

Occurrences: 2

Context: ... uses a slightly different implementation         amplitude_spectrogram = np.sqrt(             np.real(complex_spectrogra...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `attention_mask`

Occurrences: 6

Context: ...UnivNetFeatureExtractor.__call__`] should return `attention_mask`.     """      model_input_names = ["input_featur...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `audio_utils`

Occurrences: 3

Context: ...Any, Optional, Union  import numpy as np  from ...audio_utils import mel_filter_bank, optimal_fft_length, spect...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `batch_decode`

Occurrences: 1

Context: ... dtype=np.float32)          return noise      def batch_decode(self, waveforms, waveform_lengths=None) -> list[n...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...        waveforms (`torch.FloatTensor` of shape `(batch_size, sequence_length)`):                 The batched ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `batched_speech`

Occurrences: 12

Context: ...for waveform in raw_speech             ]          batched_speech = BatchFeature({"input_features": raw_speech})   ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `complex_spectrogram`

Occurrences: 3

Context: ...o the implementation of spectrogram(...).         complex_spectrogram = spectrogram(             waveform,             ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `compression_clip_val`

Occurrences: 5

Context: ...ompression during spectral normalization.         compression_clip_val (`float`, *optional*, defaults to 1e-05):        ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `compression_factor`

Occurrences: 5

Context: ... `t` will start at time `t * hop_length`.         compression_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `constant_values`

Occurrences: 1

Context: ....pad(waveform, (0, pad_length * self.hop_length), constant_values=self.padding_value)                 for waveform ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `convert_to_tensors`

Occurrences: 1

Context: ...None:             batched_speech = batched_speech.convert_to_tensors(return_tensors)          return batched_speech   ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `default_rng`

Occurrences: 1

Context: ...erator is None:             generator = np.random.default_rng()          noise_shape = (noise_length, self.mode...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `denormalize`

Occurrences: 1

Context: ...normalize_max - self.normalize_min)) - 1      def denormalize(self, spectrogram):         return self.normalize...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `do_normalize`

Occurrences: 12

Context: ...call__` will also use this padding value.         do_normalize (`bool`, *optional*, defaults to `False`):       ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `do_not_pad`

Occurrences: 1

Context: ...t is not provided.                 - `False` or `'do_not_pad'` (default): No padding (i.e., can output a batch...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `extracts`

Occurrences: 1

Context: ...ucts a UnivNet feature extractor.      This class extracts log-mel-filter bank features from raw speech usin...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 2

Context: ..._fft_length, spectrogram, window_function from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_e...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nce_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeature from ...utils import PaddingS...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `feature_extractor`

Occurrences: 1

Context: ...on mask according                 to the specific feature_extractor's default.                  [What are attention m...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `feature_size`

Occurrences: 4

Context: ...ation regarding those methods.      Args:         feature_size (`int`, *optional*, defaults to 1):             T...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `fft_length`

Occurrences: 1

Context: ...          hop_length=self.hop_length,             fft_length=self.n_fft,             power=None,             c...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `filter_length`

Occurrences: 6

Context: ... be accessible via `torch.{win_function}`         filter_length (`int`, *optional*, defaults to 1024):           ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `frame_length`

Occurrences: 1

Context: ...form,             window=self.window,             frame_length=self.n_fft,             hop_length=self.hop_lengt...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `generate_noise`

Occurrences: 2

Context: ...ast         return log_mel_spectrogram.T      def generate_noise(         self,         noise_length: int,        ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `generated`

Occurrences: 4

Context: ...`int`):                 The length (dim 0) of the generated noise.             model_in_channels (`int`, *opt...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...gStrategy, TensorType, logging   logger = logging.get_logger(__name__)   class UnivNetFeatureExtractor(Sequenc...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `hann_window`

Occurrences: 2

Context: ...   win_function (`str`, *optional*, defaults to `"hann_window"`):             Name for the window function used...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `having`

Occurrences: 1

Context: ...  `>= 7.5` (Volta), or on TPUs which benefit from having sequence lengths be a multiple of 128.           ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `hop_length`

Occurrences: 14

Context: ...      `UnivNetModel.config.num_mel_bins`.         hop_length (`int`, *optional*, defaults to 256):            ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `input_features`

Occurrences: 13

Context: ...tention_mask`.     """      model_input_names = ["input_features", "noise_sequence", "padding_mask"]      def __in...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `is_batched`

Occurrences: 4

Context: ... audio is supported for input to {self}")         is_batched = is_batched_numpy or (             isinstance(ra...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `is_batched_numpy`

Occurrences: 3

Context: ...t might be hard to debug."             )          is_batched_numpy = isinstance(raw_speech, np.ndarray) and len(raw_...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `log_mel_spectrogram`

Occurrences: 2

Context: ...alization to get the log mel spectrogram.         log_mel_spectrogram = np.log(             np.clip(mel_spectrogram, a_...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `max_frequency`

Occurrences: 1

Context: ...             min_frequency=self.fmin,             max_frequency=self.fmax,             sampling_rate=self.samplin...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `max_length`

Occurrences: 9

Context: ...Union[bool, str, PaddingStrategy] = True,         max_length: Optional[int] = None,         truncation: bool =...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `max_length_s`

Occurrences: 5

Context: ...sformers.audio_utils.optimal_fft_length`.         max_length_s (`int`, *optional*, defaults to 10):             ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `mel_filter_bank`

Occurrences: 2

Context: ...n  import numpy as np  from ...audio_utils import mel_filter_bank, optimal_fft_length, spectrogram, window_function...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `mel_filters`

Occurrences: 4

Context: ...e=self.win_function, periodic=True)          self.mel_filters = mel_filter_bank(             num_frequency_bins...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `mel_floor`

Occurrences: 7

Context: ...not set, defaults to `sampling_rate / 2`.         mel_floor (`float`, *optional*, defaults to 1e-09):        ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `mel_scale`

Occurrences: 1

Context: ...ling_rate,             norm="slaney",             mel_scale="slaney",         )          self.center = center...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `mel_spectrogram`

Occurrences: 4

Context: ...normalize_min) * ((spectrogram + 1) / 2)      def mel_spectrogram(self, waveform: np.ndarray) -> np.ndarray:       ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `mel_spectrograms`

Occurrences: 3

Context: ...es = padded_inputs.get("input_features")          mel_spectrograms = [self.mel_spectrogram(waveform) for waveform in...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `min_frequency`

Occurrences: 1

Context: ...   num_mel_filters=self.num_mel_bins,             min_frequency=self.fmin,             max_frequency=self.fmax,  ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `model_in_channels`

Occurrences: 10

Context: ...he             Tacotron 2 implementation.         model_in_channels (`int`, *optional*, defaults to 64):             ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...__`] should return `attention_mask`.     """      model_input_names = ["input_features", "noise_sequence", "padding_m...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `n_fft`

Occurrences: 9

Context: ...  if self.filter_length is None:             self.n_fft = optimal_fft_length(self.win_length)         els...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `n_freqs`

Occurrences: 3

Context: ...     self.n_fft = self.filter_length         self.n_freqs = (self.n_fft // 2) + 1          self.window = wi...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `noise_length`

Occurrences: 3

Context: ....T      def generate_noise(         self,         noise_length: int,         generator: Optional[np.random.Gener...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `noise_sequence`

Occurrences: 3

Context: ... """      model_input_names = ["input_features", "noise_sequence", "padding_mask"]      def __init__(         self...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `noise_shape`

Occurrences: 2

Context: ...     generator = np.random.default_rng()          noise_shape = (noise_length, self.model_in_channels)         ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `normalize`

Occurrences: 2

Context: ...    self.pad_end_length = pad_end_length      def normalize(self, spectrogram):         return 2 * ((spectrog...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `normalize_max`

Occurrences: 6

Context: ...he             Tacotron 2 implementation.         normalize_max (`float`, *optional*, defaults to 2.3143386840820...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `normalize_min`

Occurrences: 8

Context: ...uring spectral             normalization.         normalize_min (`float`, *optional*, defaults to -11.51292514801...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `num_frames`

Occurrences: 1

Context: ...Array containing a log-mel spectrogram of shape `(num_frames, num_mel_bins)`.         """         # Do custom ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `num_frequency_bins`

Occurrences: 1

Context: ...  self.mel_filters = mel_filter_bank(             num_frequency_bins=self.n_freqs,             num_mel_filters=self.nu...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `num_max_samples`

Occurrences: 3

Context: ...    self.max_length_s = max_length_s         self.num_max_samples = max_length_s * sampling_rate          if self.f...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `num_mel_bins`

Occurrences: 8

Context: ...             performance for some models.         num_mel_bins (`int`, *optional*, defaults to 100):            ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `num_mel_filters`

Occurrences: 1

Context: ...     num_frequency_bins=self.n_freqs,             num_mel_filters=self.num_mel_bins,             min_frequency=self...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `numpy`

Occurrences: 10

Context: ...  from typing import Any, Optional, Union  import numpy as np  from ...audio_utils import mel_filter_bank...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `optimal_fft_length`

Occurrences: 3

Context: ...s np  from ...audio_utils import mel_filter_bank, optimal_fft_length, spectrogram, window_function from ...feature_ext...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `other`

Occurrences: 3

Context: ...ers. Note             that this is different from other audio feature extractors such as [`SpeechT5Featur...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `pad_end`

Occurrences: 5

Context: ...all__`]. Should correspond to audio silence. The `pad_end` argument to             `__call__` will also use...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `pad_end_length`

Occurrences: 7

Context: ... `UnivNetModel.config.model_in_channels`.         pad_end_length (`int`, *optional*, defaults to 10):             ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `pad_length`

Occurrences: 6

Context: ...r] = None,         pad_end: bool = False,         pad_length: Optional[int] = None,         do_normalize: Opti...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 4

Context: ... = None,         truncation: bool = True,         pad_to_multiple_of: Optional[int] = None,         return_noise: bool...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `padded_inputs`

Occurrences: 4

Context: ...hFeature({"input_features": raw_speech})          padded_inputs = self.pad(             batched_speech,          ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `padding_mask`

Occurrences: 2

Context: ...put_names = ["input_features", "noise_sequence", "padding_mask"]      def __init__(         self,         featur...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `padding_value`

Occurrences: 5

Context: ...d be digitalized expressed in hertz (Hz).         padding_value (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `raw_speech`

Occurrences: 24

Context: ...aveforms      def __call__(         self,         raw_speech: Union[np.ndarray, list[float], list[np.ndarray],...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `return_attention_mask`

Occurrences: 8

Context: ...es will be `pad_end_length * hop_length`.         return_attention_mask (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `return_noise`

Occurrences: 3

Context: ...pad_to_multiple_of: Optional[int] = None,         return_noise: bool = True,         generator: Optional[np.rand...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `return_tensors`

Occurrences: 4

Context: ...rn_attention_mask: Optional[bool] = None,         return_tensors: Optional[Union[str, TensorType]] = None,     ) -...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `sampling_rate`

Occurrences: 19

Context: ...ture dimension of the extracted features.         sampling_rate (`int`, *optional*, defaults to 24000):          ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `sequence_length`

Occurrences: 1

Context: ...forms (`torch.FloatTensor` of shape `(batch_size, sequence_length)`):                 The batched output waveforms ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `spectrogram_length`

Occurrences: 1

Context: ...nivNetModel.forward`].          Args:             spectrogram_length (`int`):                 The length (dim 0) of th...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `standard_normal`

Occurrences: 1

Context: ...self.model_in_channels)         noise = generator.standard_normal(noise_shape, dtype=np.float32)          return no...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `to_dict`

Occurrences: 2

Context: ..._tensors)          return batched_speech      def to_dict(self) -> dict[str, Any]:         output = super()...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `typing`

Occurrences: 1

Context: ...eature extractor class for UnivNetModel."""  from typing import Any, Optional, Union  import numpy as np  ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `waveform_lengths`

Occurrences: 4

Context: ...turn noise      def batch_decode(self, waveforms, waveform_lengths=None) -> list[np.ndarray]:         r"""         R...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `win_function`

Occurrences: 6

Context: ...ctor`] which take the `win_length` in ms.         win_function (`str`, *optional*, defaults to `"hann_window"`):...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `win_length`

Occurrences: 7

Context: ... take             the `hop_length` in ms.         win_length (`int`, *optional*, defaults to 1024):           ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `window_function`

Occurrences: 2

Context: ...mel_filter_bank, optimal_fft_length, spectrogram, window_function from ...feature_extraction_sequence_utils import ...

[View in documentation](feature_extraction_univnet.py_docs.md)

### `window_length`

Occurrences: 1

Context: ... // 2) + 1          self.window = window_function(window_length=self.win_length, name=self.win_function, periodic...

[View in documentation](feature_extraction_univnet.py_docs.md)

