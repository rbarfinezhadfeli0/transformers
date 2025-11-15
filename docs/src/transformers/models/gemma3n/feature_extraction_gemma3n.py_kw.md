# Keywords: feature_extraction_gemma3n.py

**File**: `src/transformers/models/gemma3n/feature_extraction_gemma3n.py`
**Keywords extracted**: 92

---

## Keyword Index

### `BatchFeature`

Occurrences: 4

Context: ...Extractor from ...feature_extraction_utils import BatchFeature from ...utils import PaddingStrategy, TensorType,...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `Gemma3nAudioFeatureExtractor`

Occurrences: 2

Context: ...ape=output_shape, strides=output_strides)   class Gemma3nAudioFeatureExtractor(SequenceFeatureExtractor):     """An audio featur...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `NumFrames`

Occurrences: 1

Context: ...+ 1          # NumPy equivalent of unfold for [B, NumFrames, frame_size_for_unfold]         frames_to_process...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `NumPy`

Occurrences: 4

Context: ...    r"""Create a frequency bin conversion matrix (NumPy version).      Args:         n_freqs (int): Numbe...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `Optional`

Occurrences: 11

Context: ...ollections.abc import Sequence from typing import Optional, Union  import numpy as np  from ...feature_extra...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `PaddingStrategy`

Occurrences: 3

Context: ...on_utils import BatchFeature from ...utils import PaddingStrategy, TensorType, logging   logger = logging.get_logge...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `PyTorch`

Occurrences: 1

Context: ...-> np.ndarray:     """A basic NumPy equivalent of PyTorch's unfold for 2D arrays along the last dim."""    ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `Sequence`

Occurrences: 7

Context: ...License.  import math from collections.abc import Sequence from typing import Optional, Union  import numpy ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `SequenceFeatureExtractor`

Occurrences: 2

Context: ... from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeat...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `TensorType`

Occurrences: 3

Context: ...atchFeature from ...utils import PaddingStrategy, TensorType, logging   logger = logging.get_logger(__name__) ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `ValueError`

Occurrences: 3

Context: ...m is not None and norm != "slaney":         raise ValueError("norm must be one of None or 'slaney'")      # fr...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `__call__`

Occurrences: 1

Context: ...rogram, mask[: mel_spectrogram.shape[0]]      def __call__(         self,         raw_speech: Union[np.ndarr...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `__init__`

Occurrences: 2

Context: ..."input_features", "input_features_mask"]      def __init__(         self,         feature_size: int = 128,  ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `_extract_spectrogram`

Occurrences: 2

Context: ...:             self.per_bin_stddev = None      def _extract_spectrogram(self, waveform: np.ndarray, attention_mask: np.nd...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `_unfold`

Occurrences: 2

Context: ... *= np.expand_dims(enorm, 0)      return fb   def _unfold(array: np.ndarray, dimension: int, size: int, ste...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `all_freqs`

Occurrences: 2

Context: ...be one of None or 'slaney'")      # freq bins     all_freqs = np.arange(n_freqs, dtype=np.float32) * (sample_...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `as_strided`

Occurrences: 1

Context: ...rray.strides[1])      return np.lib.stride_tricks.as_strided(array, shape=output_shape, strides=output_strides...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `attention_mask`

Occurrences: 3

Context: ... _extract_spectrogram(self, waveform: np.ndarray, attention_mask: np.ndarray) -> tuple[np.ndarray, np.ndarray]:   ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `audio_utils`

Occurrences: 1

Context: ...is compared to the built-in         `transformers.audio_utils.spectrogram()` function that _will_ result in dif...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `batch_size`

Occurrences: 3

Context: ...nly supports unfolding the last dimension.")      batch_size, original_length = array.shape     num_frames = (...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `batched_speech`

Occurrences: 3

Context: ...np.asarray([rs]).T for rs in raw_speech]          batched_speech = self.pad(             BatchFeature({"input_feat...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ... limitations under the License.  import math from collections.abc import Sequence from typing import Optional, Unio...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `create_fb_matrix`

Occurrences: 2

Context: ...ing   logger = logging.get_logger(__name__)   def create_fb_matrix(     n_freqs: int,     f_min: float,     f_max: f...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `create_fb_matrix_numpy`

Occurrences: 1

Context: ...eqs``), the applied result would be         ``A @ create_fb_matrix_numpy(A.shape[-1], ...)``.     """      if norm is not ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `down_slopes`

Occurrences: 2

Context: ...gles     zero = np.zeros(1, dtype=np.float32)     down_slopes = (-1.0 * slopes[:, :-2]) / f_diff[:-1]  # (n_fre...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `expand_dims`

Occurrences: 4

Context: ...[1:] - f_pts[:-1]  # (n_mels + 1)     slopes = np.expand_dims(f_pts, 0) - np.expand_dims(all_freqs, 1)  # (n_fr...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `f_diff`

Occurrences: 3

Context: ...each mel point and each stft freq point in Hz     f_diff = f_pts[1:] - f_pts[:-1]  # (n_mels + 1)     slop...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `f_max`

Occurrences: 4

Context: ...b_matrix(     n_freqs: int,     f_min: float,     f_max: float,     n_mels: int,     sample_rate: int,   ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `f_min`

Occurrences: 4

Context: ...__)   def create_fb_matrix(     n_freqs: int,     f_min: float,     f_max: float,     n_mels: int,     sa...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `f_pts`

Occurrences: 6

Context: ...hertz(mel) is 700. * (10**(mel / 2595.) - 1.)     f_pts = 700.0 * (10 ** (m_pts / 2595.0) - 1.0)     # ca...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `feature_extraction_sequence_utils`

Occurrences: 1

Context: ...port Optional, Union  import numpy as np  from ...feature_extraction_sequence_utils import SequenceFeatureExtractor from ...feature_e...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `feature_extraction_utils`

Occurrences: 1

Context: ...nce_utils import SequenceFeatureExtractor from ...feature_extraction_utils import BatchFeature from ...utils import PaddingS...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `feature_size`

Occurrences: 7

Context: ...gingface.co/papers/2303.01037.      Args:         feature_size (`int`, *optional*, defaults to 128):            ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `fft_length`

Occurrences: 11

Context: ...float,     n_mels: int,     sample_rate: int,     fft_length: int,     norm: Optional[str] = None, ) -> np.nda...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `fft_overdrive`

Occurrences: 5

Context: ...    Whether to use HTK-style preemphasis.         fft_overdrive (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `first_in_frame`

Occurrences: 2

Context: ...  if self.preemphasis_htk_flavor:                 first_in_frame = frames_to_process[..., :1] * (1.0 - self.preemp...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `frame_length`

Occurrences: 5

Context: ...ut_scale_factor = input_scale_factor         self.frame_length = int(round(sampling_rate * frame_length_ms / 100...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `frame_length_ms`

Occurrences: 3

Context: ... mask for the generated MEL spectrograms.         frame_length_ms (`float`, *optional*, defaults to 32.0):         ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `frame_size_for_unfold`

Occurrences: 3

Context: ...orm = waveform * self.input_scale_factor          frame_size_for_unfold = self.frame_length + 1          # NumPy equivale...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `frames_to_process`

Occurrences: 7

Context: ...for [B, NumFrames, frame_size_for_unfold]         frames_to_process = _unfold(waveform, dimension=-1, size=frame_size...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `get_logger`

Occurrences: 1

Context: ...gStrategy, TensorType, logging   logger = logging.get_logger(__name__)   def create_fb_matrix(     n_freqs: in...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `hann_arange`

Occurrences: 2

Context: ...= 2         self.fft_length = fft_length          hann_arange = np.arange(self.frame_length, dtype=np.float32) ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `hop_length`

Occurrences: 3

Context: ...ng_rate * frame_length_ms / 1000.0))         self.hop_length = int(round(sampling_rate * hop_length_ms / 1000....

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `hop_length_ms`

Occurrences: 3

Context: ...   The length of a frame in milliseconds.         hop_length_ms (`float`, *optional*, defaults to 10.0):         ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `input_features`

Occurrences: 4

Context: ...normalization.     """      model_input_names = ["input_features", "input_features_mask"]      def __init__(      ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `input_features_mask`

Occurrences: 2

Context: ... """      model_input_names = ["input_features", "input_features_mask"]      def __init__(         self,         featur...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `input_scale_factor`

Occurrences: 6

Context: ...when VAD cutoff is present in the signal.         input_scale_factor (`float`, *optional*, defaults to 1.0):          ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `is_batched`

Occurrences: 2

Context: ...ce(raw_speech[0], (np.ndarray, Sequence))         is_batched = is_batched_numpy or is_batched_sequence        ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `is_batched_numpy`

Occurrences: 2

Context: ... generated MEL spectrograms.         """          is_batched_numpy = isinstance(raw_speech, np.ndarray) and len(raw_...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `is_batched_sequence`

Occurrences: 2

Context: ...np.ndarray) and len(raw_speech.shape) > 1         is_batched_sequence = isinstance(raw_speech, Sequence) and isinstance...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `log_mel_fbank`

Occurrences: 1

Context: ...(mel_floor=...)`. It reduces             the high log_mel_fbank values for signals with hard-zero sections,      ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `log_mel_spec`

Occurrences: 6

Context: ....matmul(magnitude_spec, self.mel_filters)         log_mel_spec = np.log(np.maximum(mel_spec, self.mel_floor))   ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `m_max`

Occurrences: 2

Context: ... = 2595.0 * math.log10(1.0 + (f_min / 700.0))     m_max = 2595.0 * math.log10(1.0 + (f_max / 700.0))     ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `m_min`

Occurrences: 2

Context: ...mel(f) is 2595. * math.log10(1. + (f / 700.))     m_min = 2595.0 * math.log10(1.0 + (f_min / 700.0))     ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `m_pts`

Occurrences: 2

Context: ... = 2595.0 * math.log10(1.0 + (f_max / 700.0))     m_pts = np.linspace(m_min, m_max, n_mels + 2)     # mel...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `magnitude_spec`

Occurrences: 2

Context: ...rfft(frames, n=self.fft_length, axis=-1)          magnitude_spec = np.abs(stft)          mel_spec = np.matmul(magn...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `math`

Occurrences: 6

Context: ...ions and # limitations under the License.  import math from collections.abc import Sequence from typing ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `max_frequency`

Occurrences: 5

Context: ...frequency (in Hz) for the Mel filterbank.         max_frequency (`float`, *optional*, defaults to 7600.0):       ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `max_length`

Occurrences: 5

Context: ...[bool, str, PaddingStrategy] = "longest",         max_length: Optional[int] = 480_000,         truncation: boo...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `mel_filters`

Occurrences: 2

Context: ....window = window.astype(np.float32)          self.mel_filters = create_fb_matrix(             n_freqs=self.fft_...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `mel_floor`

Occurrences: 6

Context: ...     Dithering has similar effect as `spectrogram(mel_floor=...)`. It reduces             the high log_mel_fb...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `mel_spec`

Occurrences: 2

Context: ...)          magnitude_spec = np.abs(stft)          mel_spec = np.matmul(magnitude_spec, self.mel_filters)    ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `mel_spectrogram`

Occurrences: 4

Context: ...ec / self.per_bin_stddev  # Broadcasting          mel_spectrogram = log_mel_spec.squeeze(0)         mask = attentio...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `min_frequency`

Occurrences: 5

Context: ...to obtain the Mel Frequency coefficients.         min_frequency (`float`, *optional*, defaults to 125.0):        ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `model_input_names`

Occurrences: 1

Context: ...on values for per-bin normalization.     """      model_input_names = ["input_features", "input_features_mask"]      ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `n_freqs`

Occurrences: 9

Context: ....get_logger(__name__)   def create_fb_matrix(     n_freqs: int,     f_min: float,     f_max: float,     n_m...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `n_mels`

Occurrences: 11

Context: ...eqs: int,     f_min: float,     f_max: float,     n_mels: int,     sample_rate: int,     fft_length: int, ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `num_frames`

Occurrences: 3

Context: ...    batch_size, original_length = array.shape     num_frames = (original_length - size) // step + 1      if nu...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `numpy`

Occurrences: 1

Context: ...quence from typing import Optional, Union  import numpy as np  from ...feature_extraction_sequence_utils ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `original_length`

Occurrences: 2

Context: ... unfolding the last dimension.")      batch_size, original_length = array.shape     num_frames = (original_length -...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `output_shape`

Occurrences: 2

Context: ...os((batch_size, 0, size), dtype=array.dtype)      output_shape = (batch_size, num_frames, size)     output_strid...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `output_strides`

Occurrences: 2

Context: ...output_shape = (batch_size, num_frames, size)     output_strides = (array.strides[0], array.strides[1] * step, arr...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `pad_to_multiple_of`

Occurrences: 4

Context: ...480_000,         truncation: bool = True,         pad_to_multiple_of: Optional[int] = 128,         return_tensors: Opt...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `padding_value`

Occurrences: 4

Context: ...d be digitalized expressed in hertz (Hz).         padding_value (`float`, *optional*, defaults to 0.0):          ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `per_bin_mean`

Occurrences: 8

Context: ...lue for Mel spectrograms to avoid log(0).         per_bin_mean (`Optional[Sequence[float]]`, *optional*):       ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `per_bin_stddev`

Occurrences: 8

Context: ...   Mean values for per-bin normalization.         per_bin_stddev (`Optional[Sequence[float]]`, *optional*):       ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `preemphasis_htk_flavor`

Occurrences: 5

Context: ...             The preemphasis coefficient.         preemphasis_htk_flavor (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `prepared_speech`

Occurrences: 3

Context: ...on_mask=return_attention_mask,         )          prepared_speech = []         prepared_speech_mask = []         fo...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `prepared_speech_mask`

Occurrences: 3

Context: ...,         )          prepared_speech = []         prepared_speech_mask = []         for speech, mask in zip(batched_spee...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `raw_speech`

Occurrences: 12

Context: ...ndard deviation 0.0001 (assuming [-1,+1] range of raw_speech).             The value 0.0 means no dithering.  ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `rest_in_frame`

Occurrences: 2

Context: ...., :1] * (1.0 - self.preemphasis)                 rest_in_frame = frames_to_process[..., 1:-1] - self.preemphasis...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `return_attention_mask`

Occurrences: 8

Context: ...the audio. Should correspond to silences.         return_attention_mask (`bool`, *optional*, defaults to `True`):        ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `return_tensors`

Occurrences: 3

Context: ... pad_to_multiple_of: Optional[int] = 128,         return_tensors: Optional[Union[str, TensorType]] = None,        ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `sample_rate`

Occurrences: 4

Context: ...in: float,     f_max: float,     n_mels: int,     sample_rate: int,     fft_length: int,     norm: Optional[str...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `sampling_rate`

Occurrences: 7

Context: ...ture dimension of the extracted features.         sampling_rate (`int`, *optional*, defaults to 16000):          ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `stride_tricks`

Occurrences: 1

Context: ...s[1] * step, array.strides[1])      return np.lib.stride_tricks.as_strided(array, shape=output_shape, strides=out...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `tensor_type`

Occurrences: 1

Context: ...eatures_mask": prepared_speech_mask},             tensor_type=return_tensors,         )   __all__ = ["Gemma3nAu...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `typing`

Occurrences: 1

Context: ...rt math from collections.abc import Sequence from typing import Optional, Union  import numpy as np  from ...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

### `up_slopes`

Occurrences: 2

Context: ...s[:, :-2]) / f_diff[:-1]  # (n_freqs, n_mels)     up_slopes = slopes[:, 2:] / f_diff[1:]  # (n_freqs, n_mels)...

[View in documentation](feature_extraction_gemma3n.py_docs.md)

