# Keywords: audio_utils.py

**File**: `src/transformers/audio_utils.py`
**Keywords extracted**: 135

---

## Keyword Index

### `A440`

Occurrences: 2

Context: ...       Tuning deviation from the Stuttgart pitch (A440) in (fractional) bins per octave.         bins_pe...

[View in documentation](audio_utils.py_docs.md)

### `AudioDecoder`

Occurrences: 2

Context: ...torchcodec"])     from torchcodec.decoders import AudioDecoder      # Set `num_channels` to `1` which is what mo...

[View in documentation](audio_utils.py_docs.md)

### `AudioInput`

Occurrences: 6

Context: ....parse(importlib.metadata.version("torchcodec"))  AudioInput = Union[np.ndarray, "torch.Tensor", Sequence[np.n...

[View in documentation](audio_utils.py_docs.md)

### `BytesIO`

Occurrences: 9

Context: ...om collections.abc import Sequence from io import BytesIO from typing import TYPE_CHECKING, Any, Optional, ...

[View in documentation](audio_utils.py_docs.md)

### `HuggingFace`

Occurrences: 1

Context: ...# Copyright 2023 The HuggingFace Inc. team and the librosa & torchaudio authors. #...

[View in documentation](audio_utils.py_docs.md)

### `Sequence`

Occurrences: 3

Context: ...rt os import warnings from collections.abc import Sequence from io import BytesIO from typing import TYPE_CH...

[View in documentation](audio_utils.py_docs.md)

### `SoundFile`

Occurrences: 1

Context: ...O(audio_bytes) as audio_file:             with sf.SoundFile(audio_file) as f:                 audio_array = f...

[View in documentation](audio_utils.py_docs.md)

### `TYPE_CHECKING`

Occurrences: 2

Context: ...equence from io import BytesIO from typing import TYPE_CHECKING, Any, Optional, Union  import httpx import numpy ...

[View in documentation](audio_utils.py_docs.md)

### `TypeError`

Occurrences: 1

Context: ... not isinstance(audio, np.ndarray):         raise TypeError(             "Incorrect format used for `audio`. ...

[View in documentation](audio_utils.py_docs.md)

### `ValueError`

Occurrences: 38

Context: ...ot in ["base64", "dict", "buffer"]:         raise ValueError(f"Invalid return_format: {return_format}. Must be...

[View in documentation](audio_utils.py_docs.md)

### `_create_triangular_filter_bank`

Occurrences: 2

Context: ...t(stuttgart_pitch) / 16))     return octave   def _create_triangular_filter_bank(fft_freqs: np.ndarray, filter_freqs: np.ndarray) ...

[View in documentation](audio_utils.py_docs.md)

### `a_max`

Occurrences: 8

Context: ...ectrogram = np.clip(spectrogram, a_min=min_value, a_max=None)     spectrogram = 10.0 * (np.log10(spectrog...

[View in documentation](audio_utils.py_docs.md)

### `a_min`

Occurrences: 8

Context: ...eference)      spectrogram = np.clip(spectrogram, a_min=min_value, a_max=None)     spectrogram = 10.0 * (...

[View in documentation](audio_utils.py_docs.md)

### `amplitude_to_db`

Occurrences: 2

Context: ...   if power == 1.0:                 spectrogram = amplitude_to_db(spectrogram, reference, min_value, db_range)     ...

[View in documentation](audio_utils.py_docs.md)

### `amplitude_to_db_batch`

Occurrences: 2

Context: ...   if power == 1.0:                 spectrogram = amplitude_to_db_batch(spectrogram, reference, min_value, db_range)     ...

[View in documentation](audio_utils.py_docs.md)

### `audio`

Occurrences: 82

Context: ...dio processing functions to extract features from audio waveforms. This code is pure numpy to support all...

[View in documentation](audio_utils.py_docs.md)

### `audio_array`

Occurrences: 7

Context: ...th sf.SoundFile(audio_file) as f:                 audio_array = f.read(dtype="float32")                 origina...

[View in documentation](audio_utils.py_docs.md)

### `audio_bytes`

Occurrences: 4

Context: ...      # Load audio bytes from URL or file         audio_bytes = None         if audio.startswith(("http://", "h...

[View in documentation](audio_utils.py_docs.md)

### `audio_file`

Occurrences: 4

Context: ...ile(audio):             with open(audio, "rb") as audio_file:                 audio_bytes = audio_file.read() ...

[View in documentation](audio_utils.py_docs.md)

### `audio_format`

Occurrences: 3

Context: ...       original_sr = f.samplerate                 audio_format = f.format                 if sampling_rate is no...

[View in documentation](audio_utils.py_docs.md)

### `audio_i`

Occurrences: 2

Context: ...o(audio):     return audio and all(is_valid_audio(audio_i) for audio_i in audio)   def make_list_of_audio( ...

[View in documentation](audio_utils.py_docs.md)

### `base64`

Occurrences: 9

Context: ... and remove unnecessary dependencies. """  import base64 import importlib import io import os import warni...

[View in documentation](audio_utils.py_docs.md)

### `batch_size`

Occurrences: 2

Context: ...h of power (mel) spectrograms. Expected shape is (batch_size, *spectrogram_shape).             Note that a pow...

[View in documentation](audio_utils.py_docs.md)

### `bins_per_octave`

Occurrences: 4

Context: ...q: Union[float, np.ndarray], tuning: float = 0.0, bins_per_octave: int = 12):     """     Convert frequency from he...

[View in documentation](audio_utils.py_docs.md)

### `bins_width`

Occurrences: 2

Context: ...req_bins[0] - 1.5 * num_chroma], freq_bins))      bins_width = np.concatenate((np.maximum(freq_bins[1:] - freq...

[View in documentation](audio_utils.py_docs.md)

### `chroma_filter_bank`

Occurrences: 1

Context: ...ros(1), np.minimum(down_slopes, up_slopes))   def chroma_filter_bank(     num_frequency_bins: int,     num_chroma: int...

[View in documentation](audio_utils.py_docs.md)

### `chroma_filters`

Occurrences: 12

Context: ...(freq_bins[1:] - freq_bins[:-1], 1.0), [1]))      chroma_filters = np.subtract.outer(freq_bins, np.arange(0, num_c...

[View in documentation](audio_utils.py_docs.md)

### `collections.abc`

Occurrences: 1

Context: ...mportlib import io import os import warnings from collections.abc import Sequence from io import BytesIO from typin...

[View in documentation](audio_utils.py_docs.md)

### `constant_values`

Occurrences: 1

Context: ...(0, max_length - len(waveform)), mode="constant", constant_values=0)             for waveform in waveform_list     ...

[View in documentation](audio_utils.py_docs.md)

### `db_range`

Occurrences: 39

Context: ...e: float = 1.0,     min_value: float = 1e-10,     db_range: Optional[float] = None,     remove_dc_offset: bo...

[View in documentation](audio_utils.py_docs.md)

### `down_slopes`

Occurrences: 2

Context: ...lter_freqs, 0) - np.expand_dims(fft_freqs, 1)     down_slopes = -slopes[:, :-2] / filter_diff[:-1]     up_slope...

[View in documentation](audio_utils.py_docs.md)

### `each`

Occurrences: 17

Context: ...defaults to 2.0):             If 12.0, normalizes each column with their L2 norm. If 1.0, normalizes eac...

[View in documentation](audio_utils.py_docs.md)

### `either`

Occurrences: 2

Context: ..., # WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. # See the License for the spe...

[View in documentation](audio_utils.py_docs.md)

### `expand_dims`

Occurrences: 3

Context: ...lter_diff = np.diff(filter_freqs)     slopes = np.expand_dims(filter_freqs, 0) - np.expand_dims(fft_freqs, 1)  ...

[View in documentation](audio_utils.py_docs.md)

### `fft_bin_width`

Occurrences: 2

Context: ..., but filters triangularized in mel space         fft_bin_width = sampling_rate / ((num_frequency_bins - 1) * 2) ...

[View in documentation](audio_utils.py_docs.md)

### `fft_freqs`

Occurrences: 6

Context: ...eturn octave   def _create_triangular_filter_bank(fft_freqs: np.ndarray, filter_freqs: np.ndarray) -> np.ndar...

[View in documentation](audio_utils.py_docs.md)

### `fft_func`

Occurrences: 4

Context: ...=np.complex64)      # rfft is faster than fft     fft_func = np.fft.rfft if onesided else np.fft.fft     buf...

[View in documentation](audio_utils.py_docs.md)

### `fft_length`

Occurrences: 25

Context: ...,     frame_length: int,     hop_length: int,     fft_length: Optional[int] = None,     power: Optional[float]...

[View in documentation](audio_utils.py_docs.md)

### `filter_diff`

Occurrences: 3

Context: ...num_frequency_bins, num_mel_filters)`     """     filter_diff = np.diff(filter_freqs)     slopes = np.expand_di...

[View in documentation](audio_utils.py_docs.md)

### `filter_freqs`

Occurrences: 9

Context: ...ate_triangular_filter_bank(fft_freqs: np.ndarray, filter_freqs: np.ndarray) -> np.ndarray:     """     Creates a...

[View in documentation](audio_utils.py_docs.md)

### `follow_redirects`

Occurrences: 2

Context: ...ibrosa.load(             BytesIO(httpx.get(audio, follow_redirects=True, timeout=timeout).content), sr=sampling_rate...

[View in documentation](audio_utils.py_docs.md)

### `force_mono`

Occurrences: 3

Context: ...rmat: str,     timeout: Optional[int] = None,     force_mono: bool = False,     sampling_rate: Optional[int] =...

[View in documentation](audio_utils.py_docs.md)

### `frame_idx`

Occurrences: 5

Context: ... = np.zeros(fft_length)      timestep = 0     for frame_idx in range(num_frames):         buffer[:frame_lengt...

[View in documentation](audio_utils.py_docs.md)

### `frame_length`

Occurrences: 65

Context: ...ame: str = "hann",     periodic: bool = True,     frame_length: Optional[int] = None,     center: bool = True, )...

[View in documentation](audio_utils.py_docs.md)

### `freq_bins`

Occurrences: 8

Context: ...ate, num_frequency_bins, endpoint=False)[1:]      freq_bins = num_chroma * hertz_to_octave(frequencies, tunin...

[View in documentation](audio_utils.py_docs.md)

### `get_all_samples`

Occurrences: 1

Context: ...ampling_rate, num_channels=1)     audio = decoder.get_all_samples().data[0].numpy()  # NOTE: feature extractors don...

[View in documentation](audio_utils.py_docs.md)

### `half_width`

Occurrences: 2

Context: ...weighting_parameters is not None:         center, half_width = weighting_parameters         chroma_filters *= ...

[View in documentation](audio_utils.py_docs.md)

### `hamming_window`

Occurrences: 1

Context: ...w = np.ones(length)     elif name in ["hamming", "hamming_window"]:         window = np.hamming(length)     elif n...

[View in documentation](audio_utils.py_docs.md)

### `hann_window`

Occurrences: 1

Context: ...w = np.hamming(length)     elif name in ["hann", "hann_window"]:         window = np.hanning(length)     elif n...

[View in documentation](audio_utils.py_docs.md)

### `hertz`

Occurrences: 6

Context: ..., np.ndarray]:     """     Convert frequency from hertz to mels.      Args:         freq (`float` or `np....

[View in documentation](audio_utils.py_docs.md)

### `hertz_to_mel`

Occurrences: 4

Context: ...Must be a single audio or a list of audio")   def hertz_to_mel(freq: Union[float, np.ndarray], mel_scale: str = ...

[View in documentation](audio_utils.py_docs.md)

### `hertz_to_octave`

Occurrences: 2

Context: ...ep * (mels - min_log_mel))      return freq   def hertz_to_octave(freq: Union[float, np.ndarray], tuning: float = 0...

[View in documentation](audio_utils.py_docs.md)

### `hop_length`

Occurrences: 17

Context: ...   window: np.ndarray,     frame_length: int,     hop_length: int,     fft_length: Optional[int] = None,     p...

[View in documentation](audio_utils.py_docs.md)

### `httpx`

Occurrences: 3

Context: ...mport TYPE_CHECKING, Any, Optional, Union  import httpx import numpy as np from packaging import version ...

[View in documentation](audio_utils.py_docs.md)

### `importlib`

Occurrences: 2

Context: ...necessary dependencies. """  import base64 import importlib import io import os import warnings from collecti...

[View in documentation](audio_utils.py_docs.md)

### `is_librosa_available`

Occurrences: 2

Context: ...ackaging import version  from .utils import (     is_librosa_available,     is_numpy_array,     is_soundfile_available, ...

[View in documentation](audio_utils.py_docs.md)

### `is_numpy_array`

Occurrences: 2

Context: ...rom .utils import (     is_librosa_available,     is_numpy_array,     is_soundfile_available,     is_torch_tensor,...

[View in documentation](audio_utils.py_docs.md)

### `is_soundfile_available`

Occurrences: 2

Context: ...    is_librosa_available,     is_numpy_array,     is_soundfile_available,     is_torch_tensor,     is_torchcodec_available...

[View in documentation](audio_utils.py_docs.md)

### `is_torch_tensor`

Occurrences: 2

Context: ...  is_numpy_array,     is_soundfile_available,     is_torch_tensor,     is_torchcodec_available,     requires_backen...

[View in documentation](audio_utils.py_docs.md)

### `is_torchcodec_available`

Occurrences: 3

Context: ... is_soundfile_available,     is_torch_tensor,     is_torchcodec_available,     requires_backends, )   if TYPE_CHECKING:    ...

[View in documentation](audio_utils.py_docs.md)

### `is_valid_audio`

Occurrences: 3

Context: ...ise ValueError(f"Error loading audio: {e}")   def is_valid_audio(audio):     return is_numpy_array(audio) or is_to...

[View in documentation](audio_utils.py_docs.md)

### `is_valid_list_of_audio`

Occurrences: 2

Context: ...umpy_array(audio) or is_torch_tensor(audio)   def is_valid_list_of_audio(audio):     return audio and all(is_valid_audio(a...

[View in documentation](audio_utils.py_docs.md)

### `librosa`

Occurrences: 22

Context: ... Copyright 2023 The HuggingFace Inc. team and the librosa & torchaudio authors. # # Licensed under the Apac...

[View in documentation](audio_utils.py_docs.md)

### `load_audio`

Occurrences: 1

Context: ...ence[np.ndarray], Sequence["torch.Tensor"]]   def load_audio(audio: Union[str, np.ndarray], sampling_rate=1600...

[View in documentation](audio_utils.py_docs.md)

### `load_audio_as`

Occurrences: 2

Context: ...udio, sr=sampling_rate)[0]     return audio   def load_audio_as(     audio: str,     return_format: str,     time...

[View in documentation](audio_utils.py_docs.md)

### `load_audio_librosa`

Occurrences: 3

Context: ...=sampling_rate)         else:             audio = load_audio_librosa(audio, sampling_rate=sampling_rate, timeout=timeo...

[View in documentation](audio_utils.py_docs.md)

### `load_audio_torchcodec`

Occurrences: 3

Context: ...ON >= version.parse("0.3.0"):             audio = load_audio_torchcodec(audio, sampling_rate=sampling_rate)         else:...

[View in documentation](audio_utils.py_docs.md)

### `log_mel`

Occurrences: 25

Context: ...darray] = None,     mel_floor: float = 1e-10,     log_mel: Optional[str] = None,     reference: float = 1.0...

[View in documentation](audio_utils.py_docs.md)

### `log_mel_fbank`

Occurrences: 1

Context: ...imilar effect as `mel_floor`. It reduces the high log_mel_fbank             values for signals with hard-zero sec...

[View in documentation](audio_utils.py_docs.md)

### `log_region`

Occurrences: 6

Context: ...0.0      if isinstance(freq, np.ndarray):         log_region = freq >= min_log_hertz         mels[log_region] ...

[View in documentation](audio_utils.py_docs.md)

### `make_list_of_audio`

Occurrences: 1

Context: ..._valid_audio(audio_i) for audio_i in audio)   def make_list_of_audio(     audio: Union[list[AudioInput], AudioInput], ...

[View in documentation](audio_utils.py_docs.md)

### `max_frequency`

Occurrences: 6

Context: ...m_mel_filters: int,     min_frequency: float,     max_frequency: float,     sampling_rate: int,     norm: Optiona...

[View in documentation](audio_utils.py_docs.md)

### `max_length`

Occurrences: 2

Context: ...e padding later      # Batch pad the waveform     max_length = max(original_waveform_lengths)     padded_wavef...

[View in documentation](audio_utils.py_docs.md)

### `max_values`

Occurrences: 4

Context: ... # Apply db_range clipping per batch item         max_values = spectrogram.max(axis=(1, 2), keepdims=True)    ...

[View in documentation](audio_utils.py_docs.md)

### `mel_filter_bank`

Occurrences: 1

Context: ...ters[:, : int(1 + num_frequency_bins / 2)])   def mel_filter_bank(     num_frequency_bins: int,     num_mel_filters...

[View in documentation](audio_utils.py_docs.md)

### `mel_filters`

Occurrences: 18

Context: ...e(0, sampling_rate // 2, num_frequency_bins)      mel_filters = _create_triangular_filter_bank(fft_freqs, filte...

[View in documentation](audio_utils.py_docs.md)

### `mel_floor`

Occurrences: 7

Context: ...    mel_filters: Optional[np.ndarray] = None,     mel_floor: float = 1e-10,     log_mel: Optional[str] = None...

[View in documentation](audio_utils.py_docs.md)

### `mel_freqs`

Occurrences: 3

Context: ...tz_to_mel(max_frequency, mel_scale=mel_scale)     mel_freqs = np.linspace(mel_min, mel_max, num_mel_filters +...

[View in documentation](audio_utils.py_docs.md)

### `mel_max`

Occurrences: 2

Context: ...tz_to_mel(min_frequency, mel_scale=mel_scale)     mel_max = hertz_to_mel(max_frequency, mel_scale=mel_scale...

[View in documentation](audio_utils.py_docs.md)

### `mel_min`

Occurrences: 2

Context: ...# center points of the triangular mel filters     mel_min = hertz_to_mel(min_frequency, mel_scale=mel_scale...

[View in documentation](audio_utils.py_docs.md)

### `mel_scale`

Occurrences: 22

Context: ... def hertz_to_mel(freq: Union[float, np.ndarray], mel_scale: str = "htk") -> Union[float, np.ndarray]:     ""...

[View in documentation](audio_utils.py_docs.md)

### `mel_to_hertz`

Occurrences: 2

Context: .../ min_log_hertz) * logstep      return mels   def mel_to_hertz(mels: Union[float, np.ndarray], mel_scale: str = ...

[View in documentation](audio_utils.py_docs.md)

### `mels`

Occurrences: 17

Context: ...ray]:     """     Convert frequency from hertz to mels.      Args:         freq (`float` or `np.ndarray`...

[View in documentation](audio_utils.py_docs.md)

### `melscale_fbanks`

Occurrences: 1

Context: ... that the default parameters of torchaudio's     `melscale_fbanks` implement the `"htk"` filters while librosa uses...

[View in documentation](audio_utils.py_docs.md)

### `min_frequency`

Occurrences: 6

Context: ...requency_bins: int,     num_mel_filters: int,     min_frequency: float,     max_frequency: float,     sampling_ra...

[View in documentation](audio_utils.py_docs.md)

### `min_log_hertz`

Occurrences: 8

Context: ...return 1127.0 * np.log(1.0 + (freq / 700.0))      min_log_hertz = 1000.0     min_log_mel = 15.0     logstep = 27....

[View in documentation](audio_utils.py_docs.md)

### `min_log_mel`

Occurrences: 8

Context: ...+ (freq / 700.0))      min_log_hertz = 1000.0     min_log_mel = 15.0     logstep = 27.0 / np.log(6.4)     mels ...

[View in documentation](audio_utils.py_docs.md)

### `min_value`

Occurrences: 32

Context: ...onal[str] = None,     reference: float = 1.0,     min_value: float = 1e-10,     db_range: Optional[float] = N...

[View in documentation](audio_utils.py_docs.md)

### `n_fft`

Occurrences: 2

Context: ... Number of frequency bins (should be the same as `n_fft // 2 + 1` where `n_fft` is the size of the Fourie...

[View in documentation](audio_utils.py_docs.md)

### `num_batches`

Occurrences: 3

Context: ...th)) for length in original_waveform_lengths]     num_batches = padded_waveform_batch.shape[0]      num_frequen...

[View in documentation](audio_utils.py_docs.md)

### `num_channels`

Occurrences: 2

Context: ...rchcodec.decoders import AudioDecoder      # Set `num_channels` to `1` which is what most models expects and the...

[View in documentation](audio_utils.py_docs.md)

### `num_chroma`

Occurrences: 17

Context: ...oma_filter_bank(     num_frequency_bins: int,     num_chroma: int,     sampling_rate: int,     tuning: float =...

[View in documentation](audio_utils.py_docs.md)

### `num_frames`

Occurrences: 6

Context: ...lit waveform into frames of frame_length size     num_frames = int(1 + np.floor((waveform.size - frame_length)...

[View in documentation](audio_utils.py_docs.md)

### `num_freq_bins`

Occurrences: 1

Context: ...DFT.         mel_filters (`np.ndarray` of shape `(num_freq_bins, num_mel_filters)`, *optional*):             The ...

[View in documentation](audio_utils.py_docs.md)

### `num_frequency_bins`

Occurrences: 23

Context: ... Args:         fft_freqs (`np.ndarray` of shape `(num_frequency_bins,)`):             Discrete frequencies of the FFT ...

[View in documentation](audio_utils.py_docs.md)

### `num_mel_filters`

Occurrences: 12

Context: ...Hz.         filter_freqs (`np.ndarray` of shape `(num_mel_filters,)`):             Center frequencies of the triang...

[View in documentation](audio_utils.py_docs.md)

### `numpy`

Occurrences: 10

Context: ... features from audio waveforms. This code is pure numpy to support all frameworks and remove unnecessary ...

[View in documentation](audio_utils.py_docs.md)

### `optimal_fft_length`

Occurrences: 1

Context: ...too low."         )      return mel_filters   def optimal_fft_length(window_length: int) -> int:     """     Finds the...

[View in documentation](audio_utils.py_docs.md)

### `original_sr`

Occurrences: 4

Context: ...o_array = f.read(dtype="float32")                 original_sr = f.samplerate                 audio_format = f.f...

[View in documentation](audio_utils.py_docs.md)

### `original_waveform_lengths`

Occurrences: 3

Context: ...      for waveform in waveform_list         ]     original_waveform_lengths = [         len(waveform) for waveform in wavefor...

[View in documentation](audio_utils.py_docs.md)

### `packaging`

Occurrences: 1

Context: ...onal, Union  import httpx import numpy as np from packaging import version  from .utils import (     is_libro...

[View in documentation](audio_utils.py_docs.md)

### `pad_mode`

Occurrences: 6

Context: ...tional[float] = 1.0,     center: bool = True,     pad_mode: str = "reflect",     onesided: bool = True,     ...

[View in documentation](audio_utils.py_docs.md)

### `padded_waveform_batch`

Occurrences: 6

Context: ...  max_length = max(original_waveform_lengths)     padded_waveform_batch = np.array(         [             np.pad(waveform...

[View in documentation](audio_utils.py_docs.md)

### `padded_window`

Occurrences: 3

Context: ...han frame_length ({frame_length})"         )      padded_window = np.zeros(frame_length)     offset = (frame_leng...

[View in documentation](audio_utils.py_docs.md)

### `power_to_db`

Occurrences: 3

Context: ... elif power == 2.0:                 spectrogram = power_to_db(spectrogram, reference, min_value, db_range)     ...

[View in documentation](audio_utils.py_docs.md)

### `power_to_db_batch`

Occurrences: 2

Context: ... elif power == 2.0:                 spectrogram = power_to_db_batch(spectrogram, reference, min_value, db_range)     ...

[View in documentation](audio_utils.py_docs.md)

### `raise_for_status`

Occurrences: 1

Context: ...rects=True, timeout=timeout)             response.raise_for_status()             audio_bytes = response.content     ...

[View in documentation](audio_utils.py_docs.md)

### `remove_dc_offset`

Occurrences: 6

Context: ... 1e-10,     db_range: Optional[float] = None,     remove_dc_offset: bool = False,     dtype: np.dtype = np.float32, ...

[View in documentation](audio_utils.py_docs.md)

### `requires_backends`

Occurrences: 4

Context: ...is_torch_tensor,     is_torchcodec_available,     requires_backends, )   if TYPE_CHECKING:     import torch  if is_so...

[View in documentation](audio_utils.py_docs.md)

### `return_format`

Occurrences: 11

Context: ...rn audio   def load_audio_as(     audio: str,     return_format: str,     timeout: Optional[int] = None,     forc...

[View in documentation](audio_utils.py_docs.md)

### `sample_rate`

Occurrences: 1

Context: ...ault in librosa     decoder = AudioDecoder(audio, sample_rate=sampling_rate, num_channels=1)     audio = decode...

[View in documentation](audio_utils.py_docs.md)

### `sampling_rate`

Occurrences: 28

Context: ...]   def load_audio(audio: Union[str, np.ndarray], sampling_rate=16000, timeout=None) -> np.ndarray:     """     L...

[View in documentation](audio_utils.py_docs.md)

### `soundfile`

Occurrences: 1

Context: ...rt torch  if is_soundfile_available():     import soundfile as sf  if is_librosa_available():     import libr...

[View in documentation](audio_utils.py_docs.md)

### `soxr`

Occurrences: 4

Context: ...TODO: @eustlb, we actually don't need librosa but soxr is installed with librosa     import soxr  if is_...

[View in documentation](audio_utils.py_docs.md)

### `spectrogram`

Occurrences: 154

Context: ...lter bank, i.e a linear transformation to project spectrogram bins onto chroma bins.      Adapted from *librosa...

[View in documentation](audio_utils.py_docs.md)

### `spectrogram_batch`

Occurrences: 1

Context: ...spectrogram, dtype)      return spectrogram   def spectrogram_batch(     waveform_list: list[np.ndarray],     window:...

[View in documentation](audio_utils.py_docs.md)

### `spectrogram_list`

Occurrences: 2

Context: ...spectrogram = np.asarray(spectrogram, dtype)      spectrogram_list = [spectrogram[i, : true_num_frames[i], :].T for ...

[View in documentation](audio_utils.py_docs.md)

### `spectrogram_shape`

Occurrences: 2

Context: ...el) spectrograms. Expected shape is (batch_size, *spectrogram_shape).             Note that a power spectrogram has t...

[View in documentation](audio_utils.py_docs.md)

### `start_at_c_chroma`

Occurrences: 3

Context: ...: Optional[tuple[float, float]] = (5.0, 2.0),     start_at_c_chroma: bool = True, ):     """     Creates a chroma fil...

[View in documentation](audio_utils.py_docs.md)

### `stuttgart_pitch`

Occurrences: 2

Context: ... The frequencies on the octave scale.     """     stuttgart_pitch = 440.0 * 2.0 ** (tuning / bins_per_octave)     o...

[View in documentation](audio_utils.py_docs.md)

### `torch`

Occurrences: 4

Context: ...quires_backends, )   if TYPE_CHECKING:     import torch  if is_soundfile_available():     import soundfil...

[View in documentation](audio_utils.py_docs.md)

### `torchcodec.decoders`

Occurrences: 1

Context: ...s(load_audio_torchcodec, ["torchcodec"])     from torchcodec.decoders import AudioDecoder      # Set `num_channels` to ...

[View in documentation](audio_utils.py_docs.md)

### `translate_to_chinese`

Occurrences: 1

Context: ...res.oss-cn-beijing.aliyuncs.com/Qwen2-Audio/audio/translate_to_chinese.wav)     if audio.startswith("http://") or audio....

[View in documentation](audio_utils.py_docs.md)

### `triangularize_in_mel_space`

Occurrences: 3

Context: ...onal[str] = None,     mel_scale: str = "htk",     triangularize_in_mel_space: bool = False, ) -> np.ndarray:     """     Creat...

[View in documentation](audio_utils.py_docs.md)

### `true_num_frames`

Occurrences: 3

Context: ... lengths will be used to remove padding later     true_num_frames = [int(1 + np.floor((length - frame_length) / hop...

[View in documentation](audio_utils.py_docs.md)

### `typing`

Occurrences: 1

Context: ...s.abc import Sequence from io import BytesIO from typing import TYPE_CHECKING, Any, Optional, Union  impor...

[View in documentation](audio_utils.py_docs.md)

### `up_slopes`

Occurrences: 2

Context: ...n_slopes = -slopes[:, :-2] / filter_diff[:-1]     up_slopes = slopes[:, 2:] / filter_diff[1:]     return np.m...

[View in documentation](audio_utils.py_docs.md)

### `version`

Occurrences: 5

Context: ...rt httpx import numpy as np from packaging import version  from .utils import (     is_librosa_available,  ...

[View in documentation](audio_utils.py_docs.md)

### `warnings`

Occurrences: 2

Context: ...ase64 import importlib import io import os import warnings from collections.abc import Sequence from io impo...

[View in documentation](audio_utils.py_docs.md)

### `waveform`

Occurrences: 45

Context: ...e (`float`):             Sample rate of the audio waveform.         tuning (`float`):             Tuning dev...

[View in documentation](audio_utils.py_docs.md)

### `waveform_list`

Occurrences: 7

Context: ...  return spectrogram   def spectrogram_batch(     waveform_list: list[np.ndarray],     window: np.ndarray,     fr...

[View in documentation](audio_utils.py_docs.md)

### `weighting_parameters`

Occurrences: 4

Context: ...loat = 0.0,     power: Optional[float] = 2.0,     weighting_parameters: Optional[tuple[float, float]] = (5.0, 2.0),     ...

[View in documentation](audio_utils.py_docs.md)

### `window_function`

Occurrences: 3

Context: ...n 2 ** int(np.ceil(np.log2(window_length)))   def window_function(     window_length: int,     name: str = "hann", ...

[View in documentation](audio_utils.py_docs.md)

### `window_length`

Occurrences: 18

Context: ...      return mel_filters   def optimal_fft_length(window_length: int) -> int:     """     Finds the best FFT inpu...

[View in documentation](audio_utils.py_docs.md)

